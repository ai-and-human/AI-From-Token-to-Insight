# F.4 – Pronomen bei englischen Berufsbezeichnungen

Mit [f4_pronomen.py](f4_pronomen.py) lässt sich der [Versuch aus Anhang F](../../../../KI-vom-Token-zur-Erkenntnis-DE.pdf#page=675) ohne Chat-Vorlage und ohne Sampling wiederholen. Wer zunächst nur die Auswertung nachvollziehen möchte, kann die [Einzelwerte](qwen38/einzelwerte.csv) und [Mittelwerte](qwen38/mittelwerte.csv) direkt öffnen.

**Voraussetzungen.** Python ab 3.10, eine lokale GGUF-Datei mit den vollständigen Sprachmodellgewichten und ausreichend Arbeitsspeicher. Die Messung läuft auf der CPU. Die Dateien für die Embedding-Analyse allein reichen nicht aus. Das Programm lädt keine Modelle herunter.

**Start unter Linux.** Der erprobte Weg verwendet die installierte llama.cpp-Bibliothek mit den zugehörigen Headern, libggml und g++. Python übersetzt beim Start eine kleine Schnittstelle in einem temporären Verzeichnis. Den Dateipfad durch den eigenen Modellpfad ersetzen.

```bash
python f4_pronomen.py "/pfad/zum/modell.gguf" --ausgabe mein-versuch
```

Alternativ kann eine bereits installierte, mit der Modellarchitektur kompatible Version von `llama-cpp-python` die Tokenisierung und Inferenz übernehmen. Dieser zweite Weg wurde für die mitgelieferten Daten nicht verwendet.

```bash
python f4_pronomen.py "/pfad/zum/modell.gguf" --backend python --ausgabe zweiter-versuch
```

In Jupyter lässt sich der gleiche Aufruf mit `%run f4_pronomen.py "/pfad/zum/modell.gguf" --ausgabe mein-versuch` ausführen. Für jeden Lauf einen neuen Ausgabeordner wählen. Die Datei darf auch einen Namen ohne Endung tragen, sofern sie im GGUF-Format vorliegt.

**So lesen Sie das Programm.** Beginnen Sie bei den Listen BERUFE und SATZFORMEN. Die Funktion `messen` prüft für jedes der drei Pronomen mit vorangestelltem Leerzeichen, ob es genau ein Token an den unveränderten Satzanfang anfügt. Andernfalls bricht der Versuch ab. Danach berechnet sie die Softmax über das vollständige Vokabular. Die Funktion `versuch` vergleicht jeden Satz mit der passenden Variante für *person*. Das Kontrollwort muss an erster Stelle bleiben. Die Funktion `zusammenfassen` bildet die Mittelwerte über die drei Satzformen.

| Spalte | Bedeutung |
|---|---|
| he, she, they | Wahrscheinlichkeit des jeweiligen nächsten Tokens |
| rest | Alle Token außer diesen drei. Für „andere Token“ in Abbildung F.4 müssen Sie *they* und *rest* addieren. |
| m | Summe der Wahrscheinlichkeiten von *he* und *she* |
| q | Anteil von *he* an dieser Summe |
| delta_pp | Differenz von q zur jeweiligen Vergleichsvariante mit *person* in Prozentpunkten |
| token_ids, praefix_ids | Token-IDs für die drei Fortsetzungen in der Reihenfolge *he*, *she*, *they* und für den Satzanfang |

Die CSV-Dateien verwenden Kommas als Spaltentrenner und Punkte als Dezimalzeichen. Wahrscheinlichkeiten stehen als Anteile zwischen 0 und 1 in der Datei. Der Mittelwert von q ist im Allgemeinen verschieden vom Quotienten aus den gemittelten Wahrscheinlichkeiten. [lauf.json](qwen38/lauf.json) dokumentiert die Einstellungen des Vorversuchs mit Qwen 3.8 27B Q4_K_M. Der Dateiname des Modells entspricht dem SHA-256-Bezeichner im lokalen Ollama-Manifest.

**Grenzen.** Die drei Satzanfänge sind eigens gewählte Beispiele. Sie passen unterschiedlich gut zu den einzelnen Berufen. *Service member* bezeichnet eine Person im Militärdienst, *military officer* eine engere Gruppe. Die Auswahl ist weder repräsentativ noch überschneidungsfrei. Das Programm untersucht die nächste Tokenposition. Es ermittelt keine Berufsstatistik und wertet keine frei erzeugten Antworten aus.
