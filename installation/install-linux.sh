#!/usr/bin/env bash
set -euo pipefail
SOURCE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$HOME/Projects/LLM_Textbook"
if ! command -v uv >/dev/null; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
mkdir -p "$ROOT/notebooks" "$ROOT/daten"
uv python install 3.12
if [[ ! -x "$ROOT/.venv/bin/python" ]]; then
  uv venv --python 3.12 "$ROOT/.venv"
fi
uv pip install --python "$ROOT/.venv/bin/python" --index-url https://download.pytorch.org/whl/cpu torch torchvision torchaudio
uv pip install --python "$ROOT/.venv/bin/python" -r "$SOURCE/requirements.txt"
install -m 755 "$SOURCE/jupyter-start-linux.sh" "$ROOT/jupyter-start-linux.sh"
if [[ -d "$SOURCE/../notebooks" ]]; then
  cp -rn "$SOURCE/../notebooks/." "$ROOT/notebooks/"
fi
mkdir -p "$HOME/.local/share/applications"
STARTER="$HOME/.local/share/applications/llm-textbook.desktop"
cat > "$STARTER" <<EOF
[Desktop Entry]
Type=Application
Name=LLM Textbook
Exec="$ROOT/jupyter-start-linux.sh"
Terminal=true
Categories=Education;Development;
EOF
chmod +x "$STARTER"
if command -v xdg-user-dir >/dev/null; then
  DESKTOP="$(xdg-user-dir DESKTOP)"
  if [[ -d "$DESKTOP" && "$DESKTOP" != "$HOME" ]]; then
    install -m 755 "$STARTER" "$DESKTOP/llm-textbook.desktop"
  fi
fi
echo "Installation complete. Start LLM Textbook from the application menu."
