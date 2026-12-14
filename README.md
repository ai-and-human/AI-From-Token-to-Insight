# AI – From Token to Insight / KI – vom Token zur Erkenntnis

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24648693.svg)](https://doi.org/10.5281/zenodo.24648693)

![Cover image: AI – From Token to Insight](cover.png)

**Markus Vollmann · ChatGPT (GPT-6)**

[English](#english) · [Deutsch](#deutsch)

## Installation update / Installationshinweis (14.12.2026)

**EN:** New installations now include `pip`. If you installed the textbook environment earlier and `%pip` reports `No module named pip`, run the following in a new code cell in your existing Jupyter notebook.

**DE:** Bei Neuinstallationen wird `pip` jetzt automatisch mitinstalliert. Falls bei einer früheren Installation der Notebook-Befehl `%pip` den Fehler `No module named pip` meldet, führe folgende neue Codezelle im geöffneten Jupyter-Notebook aus.

```python
import sys
import subprocess

subprocess.run(
    ["uv", "pip", "install", "--python", sys.executable, "pip"],
    check=True
)
```

**Verify in a second code cell / In einer zweiten Codezelle prüfen:**

```python
%pip --version
```

No reinstallation is required. / Eine Neuinstallation ist nicht erforderlich.

[English instructions](installation/README-en.md#installing-pip) · [Deutsche Anleitung](installation/README.md#pip-nachinstallieren)

## English

*A Practical Textbook on Artificial Intelligence – with Python Experiments, Jupyter Notebooks, Local Models and AI Agents*

Twelve chapters combine accessible explanations, mathematical foundations and practical experiments: from tokenization and embeddings to transformers, training, inference, multimodal AI, local models, RAG, agents and the relationship between human and artificial intelligence.

**[Download the English textbook (PDF v1.1 – reading and print edition)](https://github.com/ai-and-human/AI-From-Token-to-Insight/raw/refs/heads/main/AI-From-Token-to-Insight-EN.pdf)**

### Python experiments and installation

- [English Jupyter notebooks](notebooks/en/)
- [English installation guide – Windows and Linux](installation/README-en.md)
- [Download the complete project (ZIP)](https://github.com/ai-and-human/AI-From-Token-to-Insight/archive/refs/heads/main.zip)

## Deutsch

*Ein praxisorientiertes Lehrbuch über künstliche Intelligenz – mit Python-Experimenten, Jupyter-Notebooks, lokalen Modellen und KI-Agenten.*

Zwölf Kapitel verbinden verständliche Erklärungen, mathematische Grundlagen und praktische Experimente: von Tokenisierung und Embeddings über Transformer, Training, Inferenz, multimodale KI, lokale Modelle, RAG und Agenten bis zum Verhältnis zwischen menschlicher und künstlicher Intelligenz.

**[Deutsche Ausgabe herunterladen (PDF v1.1 – Lese- und Druckausgabe)](https://github.com/ai-and-human/AI-From-Token-to-Insight/raw/refs/heads/main/KI-vom-Token-zur-Erkenntnis-DE.pdf)**

### Python-Experimente und Installation

- [Deutsche Jupyter-Notebooks](notebooks/de/)
- [Deutsche Installationsanleitung – Windows und Linux](installation/README.md)
- [Vollständiges Projekt herunterladen (ZIP)](https://github.com/ai-and-human/AI-From-Token-to-Insight/archive/refs/heads/main.zip)

## Guiding principle / Leitgedanke

> Humans question AI.  
> AI questions human assumptions.  
> And both must stand the test of reality.  
> Respectfully, constructively, and without false consideration.

> Der Mensch hinterfragt die KI.  
> Die KI hinterfragt die Annahmen des Menschen.  
> Und beide müssen sich an der Wirklichkeit messen lassen.  
> Respektvoll, konstruktiv und ohne falsche Rücksichtnahme.

## License / Lizenz

[Creative Commons CC BY-NC-SA 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

[License / Lizenz](LICENSE.md)

Separate license terms may apply to program code and third-party materials. / Für Programmcode und fremde Materialien können gesonderte Lizenzbedingungen gelten.
