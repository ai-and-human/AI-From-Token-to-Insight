@echo off
setlocal
set "ROOT=%USERPROFILE%\Projekte\LLM_Lehrbuch"
where uv >nul 2>&1
if errorlevel 1 (
  powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/install.ps1 | iex"
  if errorlevel 1 goto fail
)
set "PATH=%USERPROFILE%\.local\bin;%USERPROFILE%\.cargo\bin;%PATH%"
where uv >nul 2>&1
if errorlevel 1 goto fail
if not exist "%ROOT%" mkdir "%ROOT%"
if not exist "%ROOT%\notebooks" mkdir "%ROOT%\notebooks"
if not exist "%ROOT%\daten" mkdir "%ROOT%\daten"
uv python install 3.12 || goto fail
if not exist "%ROOT%\.venv\Scripts\python.exe" uv venv --python 3.12 "%ROOT%\.venv" || goto fail
uv pip install --python "%ROOT%\.venv\Scripts\python.exe" --index-url https://download.pytorch.org/whl/cpu torch torchvision torchaudio || goto fail
uv pip install --python "%ROOT%\.venv\Scripts\python.exe" -r "%~dp0requirements.txt" || goto fail
copy /Y "%~dp0jupyter-start-windows.cmd" "%ROOT%\jupyter-start-windows.cmd" >nul || goto fail
if exist "%~dp0..\notebooks" xcopy "%~dp0..\notebooks\*" "%ROOT%\notebooks\" /E /I /D /Y >nul
powershell -NoProfile -Command "$w=New-Object -ComObject WScript.Shell; $s=$w.CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'LLM Lehrbuch.lnk')); $s.TargetPath=Join-Path $env:ROOT 'jupyter-start-windows.cmd'; $s.WorkingDirectory=$env:ROOT; $s.Save()" || goto fail
echo Installation abgeschlossen.
pause
exit /b 0
:fail
echo Installation fehlgeschlagen. Bitte Fehlermeldung pruefen.
pause
exit /b 1
