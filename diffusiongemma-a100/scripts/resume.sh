#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
tools_dir="${TIG_TOOLS_DIR:-$HOME/.local/share/tig-tools}"
if [ -f "$tools_dir/setup.sh" ]; then source "$tools_dir/setup.sh"; fi
if test -f results/FINISHED; then
 echo 'Finished: analyze saved files; do not allocate again.'
 exit 0
fi
# Only resume the owned existing dg-a100 allocation within its saved deadline.
# If runtime is gone, preserve results and finish infrastructure report; no automatic fresh budget.
colab status -s dg-a100
python scripts/controller.py
