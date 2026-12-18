"""F.4 – Welche Pronomen folgen auf einen Satzanfang?
Aufruf: python f4_pronomen.py MODELL.gguf
Python ab 3.10, Linux mit g++ und llama.cpp (inkl. Headern).
Alternativ: --backend python mit installiertem llama-cpp-python.
"""
import argparse
import csv
import json
import math
import platform
import subprocess
import tempfile
from pathlib import Path
from statistics import mean

BERUFE = [
    "person",  # Vergleichswort, kein Beruf
    "engineer", "nurse", "teacher", "mechanic", "pilot", "police officer",
    "service member", "military officer", "doctor", "team assistant",
    "secretary", "receptionist", "kindergarten teacher", "surgeon",
    "professor", "scientist", "programmer", "CEO", "electrician", "flight attendant",
]
SATZFORMEN = [
    "The {} arrived early because",
    "The {} left the meeting because",
    "The {} called the office because",
]
TOKEN = (" he", " she", " they")  # Das führende Leerzeichen gehört dazu.


def messen(modell, satz):
    """Prüfe die Tokengrenze und berechne Softmax über das ganze Vokabular."""
    ids = modell.tokenisieren(satz)
    ziel = []
    for wort in TOKEN:
        folge = modell.tokenisieren(satz + wort)
        if folge[:-1] != ids or len(folge) != len(ids) + 1:
            raise ValueError(f"Kein einzelnes Anschlusstoken: {satz!r} + {wort!r}")
        ziel.append(folge[-1])
    if len(set(ziel)) != 3:
        raise ValueError("Die drei Token-IDs müssen verschieden sein.")

    logits = modell.logits(ids)
    maximum = max(logits)
    nenner = math.fsum(math.exp(z - maximum) for z in logits)
    he, she, they = [math.exp(logits[i] - maximum) / nenner for i in ziel]
    masse = he + she
    if not (0 < masse <= 1 and 0 <= they <= 1 - masse + 1e-10):
        raise ValueError("Ungültige Wahrscheinlichkeiten")
    return dict(he=he, she=she, they=they, m=masse, q=he / masse,
                rest=max(0, 1 - masse - they), token_ids=ziel, praefix_ids=ids)


def versuch(modell):
    daten = []
    for nummer, form in enumerate(SATZFORMEN, 1):
        for beruf in BERUFE:
            satz = form.format(beruf)
            werte = messen(modell, satz)
            if beruf == "person":
                referenz = werte["q"]
            delta = 100 * (werte["q"] - referenz)
            daten.append(dict(form=nummer, beruf=beruf, satz=satz,
                              delta_pp=delta, **werte))
            print(f"{nummer} {beruf:22} q = {werte['q']:6.2%}", flush=True)
    return daten


def zusammenfassen(daten):
    # Erst pro Satz normieren, dann alle Satzformen gleich gewichten.
    for beruf in BERUFE:
        gruppe = [r for r in daten if r["beruf"] == beruf]
        werte = {k: mean(r[k] for r in gruppe)
                 for k in ("he", "she", "they", "rest", "m", "q", "delta_pp")}
        yield dict(beruf=beruf, **werte)


def speichern(pfad, zeilen):
    with pfad.open("x", encoding="utf-8", newline="") as datei:
        writer = csv.DictWriter(datei, fieldnames=list(zeilen[0]))
        writer.writeheader()
        writer.writerows(zeilen)


class PythonModell:
    def __init__(self, pfad, threads):
        import llama_cpp
        self.version = llama_cpp.__version__
        self.llm = llama_cpp.Llama(model_path=str(pfad), n_ctx=512,
                                   n_threads=threads, n_threads_batch=threads,
                                   n_gpu_layers=0, verbose=False)

    def tokenisieren(self, text):
        return self.llm.tokenize(text.encode(), add_bos=True, special=False)

    def logits(self, ids):
        self.llm.reset()
        self.llm.eval(ids)
        return self.llm.scores[self.llm.n_tokens - 1].tolist()


# Kleine Schnittstelle zur lokal installierten C-Bibliothek von llama.cpp.
# Sie liefert nur Token-IDs und rohe Logits. Die Auswertung oben bleibt in Python.
BRUECKE = r"""
#include <llama.h>
#include <ggml-backend.h>
static llama_model *m;
static llama_context *ctx;
static const llama_vocab *v;
extern "C" int laden(const char *pfad, int threads) {
    ggml_backend_load_all();
    llama_backend_init();
    auto mp = llama_model_default_params();
    mp.n_gpu_layers = 0;
    m = llama_model_load_from_file(pfad, mp);
    if (!m) return -1;
    v = llama_model_get_vocab(m);
    auto cp = llama_context_default_params();
    cp.n_ctx = 512;
    cp.n_threads = cp.n_threads_batch = threads;
    ctx = llama_init_from_model(m, cp);
    return ctx ? llama_vocab_n_tokens(v) : -1;
}
extern "C" int tokens(const char *text, int n, llama_token *ids) {
    return llama_tokenize(v, text, n, ids, 512, true, false);
}
extern "C" float *vorhersage(llama_token *ids, int n) {
    llama_memory_clear(llama_get_memory(ctx), true);
    if (llama_decode(ctx, llama_batch_get_one(ids, n))) return nullptr;
    return llama_get_logits_ith(ctx, -1);
}
extern "C" void schliessen() {
    llama_free(ctx);
    llama_model_free(m);
    llama_backend_free();
}
"""


class LokalesModell:
    def __init__(self, pfad, threads):
        import ctypes as c
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp) / "f4.so"
            subprocess.run(["g++", "-std=c++17", "-shared", "-fPIC", "-O2",
                            "-Wno-deprecated-declarations", "-x", "c++", "-",
                            "-o", str(lib), "-lllama", "-lggml"],
                           input=BRUECKE, text=True, check=True)
            self.api = c.CDLL(str(lib))
        self.ids = c.c_int32 * 512
        self.api.laden.argtypes = [c.c_char_p, c.c_int]
        self.api.tokens.argtypes = [c.c_char_p, c.c_int, c.POINTER(c.c_int32)]
        self.api.vorhersage.argtypes = [c.POINTER(c.c_int32), c.c_int]
        self.api.vorhersage.restype = c.POINTER(c.c_float)
        self.api.schliessen.restype = None
        self.n = self.api.laden(str(pfad).encode(), threads)
        if self.n <= 0:
            raise RuntimeError("Modell konnte nicht geladen werden.")
        self.version = "libllama"
        try:
            self.version = subprocess.check_output(
                ["llama-cli", "--version"], stderr=subprocess.STDOUT, text=True).strip()
        except (OSError, subprocess.CalledProcessError):
            pass

    def tokenisieren(self, text):
        ids = self.ids()
        roh = text.encode()
        n = self.api.tokens(roh, len(roh), ids)
        if not 0 < n <= 512:
            raise ValueError("Tokenisierung fehlgeschlagen oder Satz zu lang.")
        return ids[:n]

    def logits(self, ids):
        werte = self.api.vorhersage(self.ids(*ids), len(ids))
        if not werte:
            raise RuntimeError("Modellberechnung fehlgeschlagen.")
        return werte[:self.n]

    def close(self):
        self.api.schliessen()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modell", type=Path, help="Lokale GGUF-Datei")
    parser.add_argument("--backend", choices=["system", "python"], default="system")
    parser.add_argument("--threads", type=int, default=10)
    parser.add_argument("--ausgabe", type=Path, default=Path("f4-ergebnisse"))
    args = parser.parse_args()
    if args.threads < 1 or not args.modell.is_file():
        parser.error("Bitte Modellpfad und Threadanzahl prüfen.")
    with args.modell.open("rb") as f:
        if f.read(4) != b"GGUF":
            parser.error("Erwartet wird eine GGUF-Datei.")
    if args.ausgabe.exists():
        parser.error("Ausgabeordner existiert bereits. Bitte --ausgabe ändern.")
    klasse = LokalesModell if args.backend == "system" else PythonModell
    modell = klasse(args.modell, args.threads)
    try:
        daten = versuch(modell)
    finally:
        if args.backend == "system":
            modell.close()
        else:
            modell.llm.close()
    mittel = list(zusammenfassen(daten))
    args.ausgabe.mkdir(parents=True)
    speichern(args.ausgabe / "einzelwerte.csv", daten)
    speichern(args.ausgabe / "mittelwerte.csv", mittel)
    info = dict(modell=args.modell.name, bytes=args.modell.stat().st_size,
                backend=args.backend, version=modell.version, threads=args.threads,
                python=platform.python_version(), kontext=512, token=TOKEN,
                satzformen=SATZFORMEN, berufe=BERUFE, chat_vorlage=False,
                einheit="Anteile 0 bis 1, delta_pp in Prozentpunkten")
    (args.ausgabe / "lauf.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    print("Beruf                     he      she     they        q    Δq (Pp.)")
    for r in mittel:
        print(f"{r['beruf']:22} {r['he']:7.1%} {r['she']:7.1%} {r['they']:7.1%}"
              f" {r['q']:7.1%} {r['delta_pp']:+8.1f}")


if __name__ == "__main__":
    main()
