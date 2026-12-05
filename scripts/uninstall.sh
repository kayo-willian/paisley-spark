#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-only

set -euo pipefail

DATA_HOME="${XDG_DATA_HOME:-$HOME/.local/share}"
APP_ID="io.github.kayowillian.PaisleySpark"

rm -rf -- "$DATA_HOME/paisley-spark"
rm -f -- "$HOME/.local/bin/paisley-spark"
rm -f -- "$DATA_HOME/applications/$APP_ID.desktop"
rm -f -- "$DATA_HOME/icons/hicolor/512x512/apps/$APP_ID.png"

printf 'Paisley Spark uninstalled.\n'
printf 'Local configuration and credentials were preserved.\n'
