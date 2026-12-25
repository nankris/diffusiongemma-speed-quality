#!/bin/bash
# retry helper: try to allocate dg-speed-recovery on L4 and launch the DG rerun; prints result
tools_dir="${TIG_TOOLS_DIR:-$HOME/.local/share/tig-tools}"
if [ -f "$tools_dir/setup.sh" ]; then source "$tools_dir/setup.sh" >/dev/null 2>&1; fi
export PATH="$tools_dir/bin:$PATH"
cd -- "$(dirname -- "${BASH_SOURCE[0]}")" || exit 1
out=$(timeout 100 colab new -s dg-speed-recovery --gpu L4 2>&1 | tail -1); echo "$out"
if echo "$out" | grep -q READY; then
  date -u +%s > ../results/session2_start_epoch
  for f in setup_l4_dgonly.sh bench_run2_dg.sh prompts_run2.json; do colab upload -s dg-speed-recovery $f /content/$f 2>&1|tail -1; done
  timeout 60 colab exec -s dg-speed-recovery -f launch_run2_dg.py 2>&1|tail -1
fi
