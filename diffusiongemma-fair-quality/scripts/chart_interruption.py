"""Render the interruption chart from saved accounting; never modify results."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
d=json.loads((root/"results/final_compute.json").read_text())
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(9,4.5));ax.axis('off')
ax.text(.5,.84,'DiffusionGemma: STILL INCONCLUSIVE',ha='center',fontsize=20,weight='bold')
ax.text(.5,.61,'0 recovered validated pairs / 150 planned\nAccuracy, 95% CIs, McNemar p and tokens/s unavailable',ha='center',va='center',fontsize=13)
ax.text(.5,.31,'Prior scored artifacts lost; additional setup stopped before inference\nNo second scored round completed',ha='center',va='center',fontsize=12)
ax.text(.5,.12,f"L4 allocation-lifetime estimate: {d['total_cu_upper_estimate']:.3f} CU (budget: 5 CU)\nExact billed CU unavailable; budget compliance cannot be certified",ha='center',fontsize=11,color='#a33030')
fig.tight_layout();fig.savefig(root/'chart.png',dpi=180)
