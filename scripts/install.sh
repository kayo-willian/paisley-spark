#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-only

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DATA_HOME="${XDG_DATA_HOME:-$HOME/.local/share}"
APP_DIR="$DATA_HOME/paisley-spark"
BIN_DIR="$HOME/.local/bin"
APP_ID="io.github.kayowillian.PaisleySpark"

install -d "$APP_DIR/paisley_spark"
install -d "$BIN_DIR"
install -d "$DATA_HOME/applications"
install -d "$DATA_HOME/icons/hicolor/512x512/apps"

install -m 644 "$ROOT"/paisley_spark/*.py \
    "$APP_DIR/paisley_spark/"

install -m 644 "$ROOT/requirements.txt" \
    "$APP_DIR/requirements.txt"

/usr/bin/python3 -m venv --system-site-packages \
    "$APP_DIR/.venv"

"$APP_DIR/.venv/bin/python" -m pip install \
    -r "$APP_DIR/requirements.txt"

cat > "$BIN_DIR/paisley-spark" <<'LAUNCHER'
#!/usr/bin/env bash

set -euo pipefail

APP_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/paisley-spark"

cd "$APP_DIR"
exec "$APP_DIR/.venv/bin/python" -m paisley_spark.app "$@"
LAUNCHER

chmod 755 "$BIN_DIR/paisley-spark"

install -m 644 "$ROOT/assets/$APP_ID.png" \
    "$DATA_HOME/icons/hicolor/512x512/apps/$APP_ID.png"

install -m 644 "$ROOT/assets/$APP_ID.png" "$APP_DIR/icon.png"

cat > "$DATA_HOME/applications/$APP_ID.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Paisley Spark
Comment=Samsung TV remote control for Linux
Comment[pt_BR]=Controle remoto de televisores Samsung para Linux
Exec="$BIN_DIR/paisley-spark"
Icon=$APP_DIR/icon.png
Terminal=false
Categories=Utility;
Keywords=Samsung;TV;Remote;Network;
StartupNotify=true
DESKTOP

printf '\nPaisley Spark installed successfully.\n'
printf 'Launch it from your application menu.\n'
