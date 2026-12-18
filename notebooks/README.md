# Jupyter-Notebooks

**Sprachauswahl:** [Deutsch](de/) · [English](en/). Die folgenden Kapitelverweise führen zu den deutschsprachigen Notebooks; die englischen Gegenstücke sind im Ordner `en/` verfügbar. Gemeinsame Versuchsdokumentationen bleiben unter `ergebnisse/`.

Hier entstehen ausführbare Beispiele passend zu den Kapiteln. Jedes Notebook nennt Lernziel, Voraussetzungen, benötigte Bibliotheken und erwartete Ergebnisse.

## Benötigte Bibliotheken

| Kapitel | Bibliotheken für die Rechnungen und Grafiken | Zusätzlich für interaktive Elemente |
|---|---|---|
| [2 – Tokenisierung und Embeddings](de/02-tokenisierung-und-embeddings.ipynb) | NumPy (`numpy`), Matplotlib (`matplotlib`), Transformers (`transformers`), PyTorch (`torch`) | `ipywidgets` und `IPython.display` aus dem Paket `ipython` |
| [3 – Attention](de/03-attention-qkv.ipynb) | NumPy (`numpy`), Matplotlib (`matplotlib`) | keine weiteren Pakete |
| [4 – Transformer-Architektur](de/04-transformer-architektur.ipynb) · [EN](en/04-transformer-architecture.ipynb) | NumPy (`numpy`): vollständiger Lehrblock, LayerNorm, Attention, Residualverbindungen, MLP, KV-Cache und Tokenwahl | keine weiteren Pakete; alle Experimente offline |
| [5 – Training und Backpropagation](de/05-training-und-backpropagation.ipynb) | Python-Standardbibliothek (`math`) | keine weiteren Pakete |
| [7 – Multimediale Eingabe und Ausgabe](de/07-multimediale-eingabe-und-ausgabe.ipynb) | NumPy (`numpy`), SciPy (`scipy`), Matplotlib (`matplotlib`) | Optional: `scikit-image`, `pillow` (Kanten/Pixeldaten), `opencv-python` (Videoframes); kein KI-Modell-Download |
| [9 – Retrieval-Augmented Generation](de/09-rag.ipynb) | Python-Standardbibliothek | `qdrant-client` für 9.8, optional Ollama für echte Embeddings und Modellantworten |
| [10 – Agentische KI, MCP, LangGraph, Gedächtnis und lokale Agenten](de/10-agenten.ipynb) | Python-Standardbibliothek (`json`, `math`, `time`, `re`, `types`, `copy`, `pathlib`, `collections`) | `ollama` (10.4/10.11), `mcp[cli]` (10.5), optional `langgraph`, `langchain-ollama`, `langchain-core` (10.7), `qdrant-client` (10.9); Python ≥ 3.11 |
| [11 – KI vs. Gehirn](de/11-neuronale-netze-im-vergleich.ipynb) | NumPy (`numpy`), Matplotlib (`matplotlib`); einschließlich Belohnungsvorhersagefehler (11.9) | optionales CLIP-Modell mit `torch`, `transformers`, `pillow`; optionale lokale NVIDIA-/Ollama-Messung deaktiviert |
| [12 – Mensch und KI](de/12-mensch-und-ki.ipynb) | NumPy (`numpy`), Matplotlib (`matplotlib`); Sampling-Temperatur, 10.000 Monte-Carlo-Ziehungen, Entropie (12.3), Taylor-Green-Wirbel und kinetische Energie (12.4) | keine weiteren Pakete; alle Experimente offline |

JupyterLab ist die Arbeitsoberfläche; der gewählte Python-Kernel führt die Zellen aus. IPython und `ipykernel` gehören gewöhnlich bereits zu dieser Notebook-Umgebung. Module aus der Python-Standardbibliothek, beispielsweise `math` oder `sys`, werden nicht zusätzlich installiert.

## Bibliotheken im geöffneten Notebook installieren

Fehlt eine Bibliothek, kannst Du sie direkt im geöffneten Notebook hinzufügen:

1. Wähle den Python-Kernel Deiner gewünschten Projektumgebung.
2. Füge eine neue **Codezelle** ein und kopiere den zum Kapitel passenden Befehl hinein.
3. Führe die Zelle mit **Umschalt + Enter** aus und warte, bis die Installation abgeschlossen ist.
4. Falls die Ausgabe dazu auffordert, starte den **Kernel neu** und führe die Notebook-Zellen anschließend wieder von oben nach unten aus.

Für **alle Abschnitte von Kapitel 2**, einschließlich der interaktiven Vektorgrafik:

```python
%pip install numpy matplotlib transformers torch ipywidgets ipython
```

Für **Kapitel 3**:

```python
%pip install numpy matplotlib
```

Für **Kapitel 4**:

```python
%pip install numpy
```

Für die **Offline-Experimente in Kapitel 11 und 11**:

```python
%pip install numpy matplotlib
```

Dieser Befehl dient nur zur Installation bei Bedarf und wird **nicht automatisch** ausgeführt. Der Versuch zu Kapitel 12 benötigt kein LLM und keinen Netzwerkzugriff.

Für **Kapitel 10** (nur für den optionalen Ollama-Praxistest):

```python
%pip install -U ollama
```

Für **Kapitel 11.5 (MCP, Python-SDK v2)**:

```python
%pip install -U "mcp[cli]"
```

Für **Kapitel 11.7 (LangGraph-Vergleich mit Ollama)**:

```python
%pip install -U ollama langgraph langchain-ollama langchain-core
```

Für **Kapitel 11.9 (optionale Qdrant-Suche und Ollama-Embeddings)**:

```python
%pip install -U qdrant-client ollama
```

Der optionale Versuch C ist ein Hands-on-Test mit einer bestehenden Bionic-Installation auf Windows 11; das Notebook enthält dafür eine Checkliste, keine automatisierte Installation.

Die ausführbare MCP-Serverdatei liegt unter [`10-mcp-messwerte.py`](de/10-mcp-messwerte.py).

`%pip` installiert in die Python-Umgebung des **aktuell gewählten Kernels**. Der Befehl ist für eine Notebook-Codezelle mit IPython gedacht. [Offizielle IPython-Dokumentation zu %pip](https://ipython.readthedocs.io/en/stable/interactive/magics.html#magic-pip)

Solange diese Umgebung erhalten bleibt, stehen die installierten Bibliotheken auch nach dem Schließen des Notebooks zur Verfügung. Die `.ipynb`-Datei speichert den Code und seine Ausgaben; die Bibliotheken liegen in der Python-Umgebung. Öffnest Du dieselbe Datei mit einem anderen Kernel oder auf einem anderen Rechner, prüfst Du dort die benötigten Pakete erneut. Bei einem entfernten Kernel, beispielsweise beim Zugriff vom iPad, erfolgt die Installation auf dem Rechner mit diesem Kernel.

Die Installationsbefehle sind eine **Hilfe bei Bedarf**. Die vorhandenen Lehrnotebooks führen beim normalen „Alle Zellen ausführen“ keine Paketinstallation aus. Bereits verfügbare Bibliotheken kannst Du direkt verwenden.

## Pakete und Modelldaten

Kapitel 2 lädt zusätzlich einen GPT-2-Tokenizer und Modellgewichte sowie eine Vokabulardatei. Das sind Daten für die Experimente, keine weiteren Python-Bibliotheken. Kapitel 3 rechnet mit kleinen vorgegebenen Matrizen und benötigt keinen Modelldownload.

## Aufbau und Prüfung

Jedes Notebook beginnt mit dem Abschnitt **„Benötigte Bibliotheken“**. Die erste Importzelle erhält zusätzlich einen Kommentar, zum Beispiel:

```python
# Benötigte Bibliotheken: numpy, matplotlib
import numpy as np
import matplotlib.pyplot as plt
```

Bei neuen Kapiteln werden die Paketliste und der passende `%pip`-Befehl zusammen mit den Beispielen ergänzt. Vor der Freigabe den Kernel neu starten und alle Zellen in Reihenfolge ausführen. Große Modellausgaben, Zugangsdaten und private Daten nicht einchecken.

Für **Kapitel 7 – Multimediale Eingabe und Ausgabe**:

```python
%pip install numpy scipy matplotlib
```

Für die **optionale** Kantenerkennung bzw. die OpenCV-Versuche im gleichen Notebook:

```python
%pip install scikit-image pillow opencv-python
```

Die Installation wird nicht automatisch gestartet; die Experimente verwenden synthetische Daten und keine Modelldownloads. **Klassische Bildverarbeitung benötigt keine trainierten Modellgewichte**; für die spätere Bildklassifikation mit TorchVision oder Transformers sind solche Gewichte hingegen erforderlich.
