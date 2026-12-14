# Python and Jupyter for the LLM textbook

[Deutsch](README.md)

The installation runs without administrator privileges in a dedicated Python 3.12 environment. You need an Internet connection and several GB of free disk space; Linux also requires Bash and curl. The scripts download uv from Astral, Python and packages from their respective package sources. Review the source code before running the scripts.

## Download the complete textbook

Neither Git nor GitHub Desktop is required. Download the entire project so that the notebooks and installation files are available.

1. Open the [textbook's GitHub project page](https://github.com/ai-and-human/AI-From-Token-to-Insight). No GitHub account is required.
2. Select the green **Code** button and **Download ZIP**.
3. Extract the entire ZIP archive (on Windows, for example, select **Extract All…**).
4. Open the extracted folder, `AI-From-Token-to-Insight-main`. Keep the `installation` and `notebooks` directory structure intact.

Git users can alternatively clone the repository. The operating system is part of each script's file name so the scripts are distinguishable even when file extensions are hidden.

## Windows 11 and Windows 10

1. Open the `installation` subfolder.
2. Double-click [install-windows.cmd](install-windows.cmd). No administrator privileges are required.
3. Wait for the message “Installation complete.”
4. Start **LLM Textbook** from the desktop shortcut. JupyterLab opens locally in your browser.

If uv is not installed, the script runs its official installer using PowerShell's `-ExecutionPolicy Bypass` option. This applies only to that PowerShell process; it does not permanently change Windows security settings. See the [official uv installation instructions](https://docs.astral.sh/uv/getting-started/installation/).

## Linux (e.g. Ubuntu or CachyOS)

Open a terminal in the extracted project's `installation` subfolder and run:

```bash
bash install-linux.sh
```

Start **LLM Textbook** from the application menu. Depending on your desktop environment, a desktop shortcut may need to be marked as trusted.

## Installation location

- Windows: `%USERPROFILE%\Projects\LLM_Textbook`
- Linux: `$HOME/Projects/LLM_Textbook`

The Python environment is stored in `.venv`. Notebooks are copied into `notebooks/en/` and `notebooks/de/`; shared supporting files are also copied. The existing German installation and its shortcuts remain separate. On repeat installations, Windows copies newer source files and Linux skips existing files. Back up your own changes first.

**Disk space:** The earlier German-edition installations occupied approximately 1.3 GB on Windows 10 and 2.0 GiB on Ubuntu (November 26, 2026). These measurements are estimates for the English edition, not measurements of the new English scripts. Package caches, separate Python installations, downloads and AI models may require additional space.

## Working with JupyterLab

### Starting JupyterLab and opening a notebook

1. Launch **LLM Textbook** from the desktop shortcut or application menu. Alternatively, start the appropriate `jupyter-start-windows.cmd` or `jupyter-start-linux.sh` launcher in the installation location.
2. A terminal runs the JupyterLab server. Keep it open. JupyterLab usually opens automatically in your browser. Otherwise, open the local address displayed in the terminal. Token authentication remains enabled; do not share the address containing the login token.
3. Open the file browser in JupyterLab, then `notebooks/en/` for English or `notebooks/de/` for German.
4. Open the desired `.ipynb` file and choose the installed Python kernel if prompted.
5. Select a cell and press **Shift+Enter** to run it. Work through the cells in order and save with **Ctrl+S**.

<a id="installing-libraries-in-an-open-notebook"></a>

### Installing libraries in an open notebook

The basic libraries are included in the automatic installation. The package lists in individual chapters are for reference, individual installations and optional exercises.

To install a missing library, select your Python kernel, insert a code cell, enter the chapter's `%pip install ...` command, and run it with **Shift+Enter**. Restart the kernel if prompted. Optional model downloads and external services are not run automatically.

<a id="installing-pip"></a>

### Installing pip in an existing environment

**Correction, December 14, 2026:** The installation scripts now include `pip` through the shared `requirements.txt`. Older Python environments created with uv may lack pip, causing the notebook command `%pip` to report “No module named pip”.

If this happens, run a new code cell in the open notebook with the intended Python kernel:

```python
import sys
import subprocess

subprocess.run(
    ["uv", "pip", "install", "--python", sys.executable, "pip"],
    check=True
)
```

Run `%pip --version` in another cell to verify that pip is available. You do not need to reinstall the environment. If uv cannot be found, check its search path (PATH) and restart JupyterLab.

### Stopping JupyterLab

Save your notebook, return to the terminal and press **Ctrl+C**. Confirm server shutdown with **y** and Enter if prompted. On Windows, also confirm termination of the batch script if requested, or press a key if prompted. Close the terminal and browser tab. Closing the browser tab alone does not stop the server.

### Tutorials

- [Getting Started With Jupyter Lab](https://www.youtube.com/watch?v=VyBb717GqWU) (EàD_CTM, 2024); JupyterLab begins at 4:10.
- [Official JupyterLab documentation: Notebooks](https://jupyterlab.readthedocs.io/en/stable/user/notebook.html).

## GPU

The basic installation uses CPU PyTorch. NVIDIA GPU support can be installed separately following the hardware- and driver-specific instructions at [PyTorch](https://pytorch.org/get-started/locally/). Ollama, LM Studio and external services are not included.

## Test status

The original German-edition installation and JupyterLab launch were practically tested on Windows 10, Windows 11 and an Ubuntu virtual machine on November 26, 2026. uv was already installed on Ubuntu; the initial uv installation on Linux was therefore not tested. The German script names were subsequently changed.

The English installers use the same installation procedure, requirements and launchers, with English messages, shortcut and destination paths. They have been adapted from the original source files but have **not yet been run in fresh Windows or Linux environments**. Full execution of all English notebooks and separate CachyOS testing remain outstanding. The earlier test results must not be interpreted as new English-edition tests.
