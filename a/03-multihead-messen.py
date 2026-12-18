#!/usr/bin/env python3
"""Erzeuge die reale GPT-2-Attention-Visualisierung zu Kapitel 3.7.

Voraussetzungen: PyTorch, Transformers; beim ersten Aufruf GPT-2-Download.
Run from an existing PyTorch environment: python 03-multihead-messen.py
"""
import argparse
import json
from pathlib import Path

MODEL = "openai-community/gpt2"
SENTENCES = ("The river overflowed its bank.", "She deposited money at the bank.")
ROOT = Path(__file__).resolve().parent
MARKER = '<script type="application/json" id="embedded-data">null</script>'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    p.add_argument("--offline", action="store_true", help="Nur bereits lokal gespeicherte Modelldateien verwenden")
    p.add_argument("--revision", default="main", help="Optional eine bestimmte Modellrevision (Commit-SHA) festlegen")
    args = p.parse_args()

    import torch
    import transformers
    from transformers import AutoModel, AutoTokenizer

    if args.device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA ist in dieser Python-Umgebung nicht verfügbar.")
    device = ("cuda" if torch.cuda.is_available() else "cpu") if args.device == "auto" else args.device
    template = (ROOT / "03-multihead-vorlage.html").read_text(encoding="utf-8")
    if template.count(MARKER) != 1:
        raise RuntimeError("HTML-Datenplatzhalter fehlt oder ist nicht eindeutig.")
    kwargs = dict(revision=args.revision, local_files_only=args.offline)
    print(f"Lade {MODEL} auf {device} (erster Start: Modelldownload).")
    tokenizer = AutoTokenizer.from_pretrained(MODEL, use_fast=True, **kwargs)
    model = AutoModel.from_pretrained(MODEL, attn_implementation="eager", use_safetensors=True, **kwargs)
    model = model.float().to(device).eval()
    layers, heads = model.config.n_layer, model.config.n_head
    if (layers, heads) != (12, 12):
        raise RuntimeError(f"Unerwartete Architektur: {layers} × {heads}")

    result = dict(model=MODEL, revision=getattr(model.config, "_commit_hash", None) or args.revision,
                  torch=str(torch.__version__), transformers=transformers.__version__,
                  device=device, layers=layers, heads=heads, sentences=[])
    for sentence in SENTENCES:
        enc = tokenizer(sentence, return_tensors="pt", return_offsets_mapping=True, add_special_tokens=False)
        offsets = enc.pop("offset_mapping")[0].tolist()
        ids = enc["input_ids"][0].tolist()
        tokens = [tokenizer.decode([i], clean_up_tokenization_spaces=False) for i in ids]
        start = sentence.index("bank")
        matching = [i for i, (a, b) in enumerate(offsets) if a <= start and b >= start + len("bank")]
        if len(matching) != 1 or tokens[matching[0]].strip() != "bank":
            raise RuntimeError(f"bank ist nicht genau ein Token: {tokens}")
        with torch.inference_mode():
            out = model(**{k: v.to(device) for k, v in enc.items()}, output_attentions=True, use_cache=False, return_dict=True)
        if out.attentions is None or any(a is None for a in out.attentions):
            raise RuntimeError("Das Modell liefert keine Attention-Gewichte; eager-Modus prüfen.")
        # [layer, head, query position, key position]
        a = torch.stack([x[0].detach().cpu().float() for x in out.attentions])
        n = len(ids)
        if tuple(a.shape) != (layers, heads, n, n):
            raise RuntimeError(f"Falsche Form: {tuple(a.shape)}")
        if not torch.isfinite(a).all() or a.min().item() < 0 or a.max().item() > 1.00001:
            raise RuntimeError("Ungültige Attention-Gewichte.")
        row_error = (a.sum(dim=-1) - 1).abs().max().item()
        mask_error = a.triu(diagonal=1).abs().max().item()
        if row_error > 1e-4 or mask_error > 1e-6:
            raise RuntimeError(f"Prüfung fehlgeschlagen: Zeilensumme {row_error}, kausale Maske {mask_error}")
        result["sentences"].append(dict(text=sentence, tokens=tokens, token_ids=ids,
                                     target=matching[0], attention=a.tolist()))
        print(f"{sentence}\n  Tokens: {tokens}\n  bank: Position {matching[0]+1}, A: {tuple(a.shape)}; Zeilensummen-Fehler {row_error:.2g}; Masken-Fehler {mask_error:.2g}")
    # The visualization contains actual measurements only. Both files are offline usable.
    raw = json.dumps(result, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    safe = raw.replace("<", "\\u003c").replace("&", "\\u0026")
    html = template.replace(MARKER, f'<script type="application/json" id="embedded-data">{safe}</script>')
    (ROOT / "03-multihead-messwerte.json").write_text(raw, encoding="utf-8")
    (ROOT / "03-multihead.html").write_text(html, encoding="utf-8")
    print(f"Fertig / done: {ROOT / '03-multihead.html'}")


if __name__ == "__main__":
    main()
