# Python und Jupyter für das LLM-Lehrbuch

Die Installation erfolgt ohne Administratorrechte in einer separaten Python-3.12-Umgebung. Voraussetzung: Internetzugang, mehrere GB freier Speicher; unter Linux zusätzlich Bash und curl. Die Skripte laden uv von Astral sowie Python und Pakete aus den jeweiligen Paketquellen. Vor dem Start den Quelltext prüfen.

## Lehrbuch vollständig herunterladen

Für die Installation sind weder Git noch GitHub Desktop erforderlich. Das gesamte Repository muss heruntergeladen werden, damit auch die Notebooks und die zugehörigen Installationsdateien verfügbar sind.

1. Die [GitHub-Projektseite des LLM-Lehrbuchs](https://github.com/ai-and-human/AI-From-Token-to-Insight) öffnen.
2. Auf die grüne Schaltfläche **Code** klicken und **Download ZIP** auswählen.
3. Die ZIP-Datei vollständig entpacken, unter Windows beispielsweise im Explorer über **Alle extrahieren…**. Als Speicherort eignet sich der Ordner Downloads oder ein beliebiger eigener Ordner.
4. Den entpackten Ordner `AI-From-Token-to-Insight-main` öffnen. Darin befinden sich unter anderem die Ordner `installation` und `notebooks`. Die Ordnerstruktur muss erhalten bleiben.

Alternativ können Git-Nutzer das Repository klonen.

Die Dateinamen enthalten ausdrücklich `windows` oder `linux`, damit die Skripte auch bei ausgeblendeten Dateiendungen eindeutig unterscheidbar sind. Die Skripte `installieren-windows.cmd` und `installieren-linux.sh` richten die Arbeitsumgebung ein; die Skripte `jupyter-start-windows.cmd` und `jupyter-start-linux.sh` dienen anschließend zum Start von JupyterLab. Bereits erstellte Desktop-Verknüpfungen aus früheren Installationen bleiben nutzbar.

## Windows 11 und Windows 10

1. Im entpackten Lehrbuchordner den Unterordner `installation` öffnen.
2. Die Datei `installieren-windows.cmd` per Doppelklick starten. Ein Start aus dem Stammverzeichnis der Festplatte oder mit Administratorrechten ist nicht erforderlich. Die Datei ermittelt ihren eigenen Speicherort automatisch.
3. Die Installation bis zur Meldung „Installation abgeschlossen.“ laufen lassen.
4. Danach über die Desktop-Verknüpfung **LLM Lehrbuch** starten. JupyterLab öffnet sich lokal im Browser.

Der entpackte Download-Ordner ist nur der Ausgangspunkt der Installation. Die Python-Umgebung und die kopierten Notebooks werden im unten genannten Zielordner eingerichtet.

**Hinweis zu PowerShell:** Falls uv noch nicht installiert ist, verwendet `installieren-windows.cmd` für dessen offiziellen Installer die Option `-ExecutionPolicy Bypass`. Diese gilt nur für den gestarteten PowerShell-Prozess; die dauerhaften Windows-Sicherheitseinstellungen bleiben unverändert. Siehe [offizielle uv-Installationsanleitung](https://docs.astral.sh/uv/getting-started/installation/).

## Linux (z. B. CachyOS und Ubuntu)

Den entpackten oder geklonten Lehrbuchordner öffnen und im Unterordner `installation` einmal im Terminal ausführen:

```bash
bash installieren-linux.sh
```

Den Befehl einschließlich `bash` und der Kleinschreibung genau so eingeben.

Danach im Anwendungsmenü **LLM Lehrbuch** auswählen. Je nach Desktop muss die Desktop-Verknüpfung zusätzlich als vertrauenswürdig markiert werden.

## Speicherort
Windows: %USERPROFILE%\\Projekte\\LLM_Lehrbuch. Linux: $HOME/Projekte/LLM_Lehrbuch.
Die Bibliotheken befinden sich in .venv; die Notebooks werden aus dem Repository kopiert. Windows kopiert neuere Quelldateien bei erneuter Installation, Linux überspringt vorhandene Dateien. Eigene Änderungen vorher sichern. Bei einer bestehenden Installation werden alte Notebook-Dateien im Wurzelordner `notebooks/` nicht automatisch gelöscht. Die aktuellen Fassungen liegen in den Unterordnern `de/` und `en/`.

**Speicherbedarf:** Nach der Basisinstallation belegt der Zielordner `LLM_Lehrbuch` einschließlich virtueller Python-Umgebung, Bibliotheken und Notebooks rund **1,3 GB unter Windows 10** bzw. **2,0 GiB unter Ubuntu** (Ausgabe von `du -sh`: `2,0G`; beide Messungen vom 26. November 2026). Messverfahren, Betriebssystem und Paketversionen können zu unterschiedlichen Größenangaben führen. Download-Dateien, separat gespeicherte Python-Installationen, Paket-Caches und später heruntergeladene KI-Modelle können zusätzlichen Speicher benötigen.

## Mit JupyterLab arbeiten

### Starten und ein Notebook öffnen

1. Unter Windows die Desktop-Verknüpfung **LLM Lehrbuch** doppelt anklicken (alternativ die Datei `jupyter-start-windows.cmd` im Zielordner starten). Unter Linux den Starter im Anwendungsmenü wählen.
2. Zunächst öffnet sich ein Terminalfenster. Darin läuft der JupyterLab-Server. Kurz darauf öffnet sich JupyterLab normalerweise automatisch im Standardbrowser. **Das Terminalfenster während der Arbeit geöffnet lassen.** Falls der Browser nicht automatisch startet, die im Terminal angezeigte lokale Jupyter-Adresse im Browser öffnen. Die Token-Authentifizierung bleibt aktiv; die Adresse mit Anmelde-Token nicht weitergeben.
3. In der linken Seitenleiste den Dateibrowser (Ordnersymbol) öffnen, den Ordner `notebooks` doppelt anklicken und anschließend `de` (Deutsch) oder `en` (English) öffnen.
4. Das gewünschte Kapitel-Notebook (Dateiendung `.ipynb`) doppelt anklicken. Falls nach einem Kernel gefragt wird, den zur installierten Python-Umgebung gehörenden Python-Kernel auswählen.
5. Eine Zelle auswählen und mit **Umschalt + Enter** (Shift + Enter) ausführen. Die Ergebnisse erscheinen unter der Zelle. Zellen in der vorgesehenen Reihenfolge ausführen; mit **Strg + S** speichern. Bei Bedarf siehe [Notebook-Anleitung und Bibliotheken](../notebooks/README.md).

### pip bei einer bestehenden Installation nachinstallieren

Die Installationsskripte installieren inzwischen auch das Paket `pip` über die gemeinsame Datei `requirements.txt`. Bei älteren, mit uv erstellten Python-Umgebungen kann `pip` fehlen; dann meldet der Notebook-Befehl `%pip` den Fehler „No module named pip“.

In diesem Fall im geöffneten Notebook mit dem gewünschten Python-Kernel eine neue Codezelle ausführen:

```python
import sys
import subprocess

subprocess.run(
    ["uv", "pip", "install", "--python", sys.executable, "pip"],
    check=True
)
```

Danach in einer weiteren Codezelle mit `%pip --version` prüfen, ob pip verfügbar ist. Die Installationsbefehle der Kapitel können anschließend wie gewohnt verwendet werden. Die bestehende Python-Umgebung muss nicht neu erstellt werden. Falls uv nicht gefunden wird, JupyterLab nach Überprüfung des uv-Suchpfads (PATH) neu starten.

### JupyterLab beenden

1. Änderungen am Notebook speichern.
2. Zum Terminalfenster wechseln und **Strg + C** (Ctrl + C) drücken.
3. Erscheint die Frage zur Beendigung des Servers, mit **y** und **Enter** bestätigen. Unter Windows kann anschließend eine weitere Abfrage zum Beenden der Batchdatei erscheinen; diese ebenfalls bestätigen (je nach Systemsprache mit Y oder J). Erscheint stattdessen die Aufforderung, eine beliebige Taste zu drücken, diese ausführen.
4. Das Terminalfenster und den Browser-Tab schließen. Das bloße Schließen des Browser-Tabs beendet den JupyterLab-Server nicht.

### Kurztutorials zum Einstieg

- **Englisch:** [Getting Started With Jupyter Lab – Video](https://www.youtube.com/watch?v=VyBb717GqWU) (EàD_CTM, 2024). Einführung in Code- und Markdown-Zellen, Bedienung der Oberfläche und Neustart des Kernels. Ab Minute 4:10 geht es direkt um JupyterLab.
- **Deutsch (optional):** [Einführung in Jupyter Notebook – Video](https://hubbs.schule/mediathek/woche-1-programmierung-einfuehrung-jupyter-notebook-mp4) von Ludmila Himmelspach, Heinrich-Heine-Universität Düsseldorf / KI-Campus. Erste Schritte mit Python-Code im Notebook.
- [Offizielle JupyterLab-Dokumentation zu Notebooks (Englisch)](https://jupyterlab.readthedocs.io/en/stable/user/notebook.html).

Die Videos dienen zur Orientierung; die Oberfläche kann je nach JupyterLab-Version etwas abweichen. Für Modell-Downloads und externe APIs ist weiterhin ein Internetzugang erforderlich.

## GPU
Die Basisinstallation verwendet CPU-PyTorch. NVIDIA-GPU-Unterstützung kann separat nach der zur Hardware und zum Treiber passenden Anleitung unter https://pytorch.org/get-started/locally/ installiert werden. Ollama, LM Studio und externe Dienste sind nicht Bestandteil dieser Installation.

## Status
**Windows 10:** Der Installations- und Startablauf wurde am 26. November 2026 vom menschlichen Autor praktisch getestet. Die dabei benötigte Korrektur der PowerShell-Ausführungsrichtlinie wurde in das Skript übernommen.

**Ubuntu (virtuelle Maschine unter CachyOS):** Installation und Start von JupyterLab am 26. November 2026 erfolgreich praktisch getestet. uv (Version 0.12.17) war bereits vorhanden, Jupyter dagegen noch nicht. Die Warnung zur Option `cp -n` hat die Installation nicht verhindert. Der Test umfasst daher nicht die erstmalige Installation von uv unter Linux.

**Windows 11:** Installation und Start von JupyterLab am 26. November 2026 erfolgreich praktisch getestet. Dazu wurde ein separates lokales Standardbenutzerkonto verwendet. Python, uv und Jupyter waren vor dem Test über die Eingabeaufforderung nicht verfügbar. Der Speicherbedarf wurde noch nicht erfasst.

**Hinweis zum Teststand:** Nach diesen Praxistests wurden die Dateinamen der Installations- und Startskripte zur besseren Unterscheidbarkeit umbenannt und ihre internen Verweise angepasst. Diese Namensänderungen wurden anhand der Dateien geprüft, aber noch nicht erneut praktisch ausgeführt. Eine separate Installation unter CachyOS und die vollständige Ausführung aller Kapitel-Notebooks sind durch die bisherigen Tests nicht nachgewiesen. Paketversionen werden nach den Tests festgeschrieben.
