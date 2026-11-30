"""Generate analytical rate envelopes; these are not empirical regret curves."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "serif", "font.size": 10,
    "axes.labelsize": 11, "legend.fontsize": 9,
    "pdf.fonttype": 42, "ps.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False,
})
d = 1024
m = np.geomspace(1, d, 400)
fig, ax = plt.subplots(figsize=(6.8, 3.25), constrained_layout=True)
colors = ["#1e5a87", "#bb5630", "#5f7844"]
for s, color in zip([4, 16, 64], colors):
    validation = np.sqrt(d / s)
    lower = np.maximum(np.sqrt(m), validation)
    upper = np.minimum(np.sqrt(s * d), np.sqrt(m) + validation)
    ax.plot(m, upper, color=color, lw=1.9, label=fr"$s={s}$")
    ax.plot(m, lower, color=color, lw=1.4, linestyle=(0, (4, 2)))
    ax.fill_between(m, lower, upper, color=color, alpha=.055)
ax.set_xscale("log", base=2)
ax.set_yscale("log", base=2)
ax.set_xticks([1, 4, 16, 64, 256, 1024], labels=["1", "4", "16", "64", "256", "1024"])
ax.set_yticks([4, 8, 16, 32, 64], labels=["4", "8", "16", "32", "64"])
ax.set_xlim(1, d)
ax.set_ylim(3.6, 68)
ax.set_xlabel("Number of initial hints $M$")
ax.set_ylabel(r"Perfect-hint regret scale / $\sqrt{T}$")
ax.grid(True, which="major", alpha=.15, linewidth=.6)
legend1 = ax.legend(loc="upper left", frameon=False, ncol=3)
ax.add_artist(legend1)
ax.legend(handles=[
    Line2D([0], [0], color="#333333", lw=1.9, label="Upper rate envelope"),
    Line2D([0], [0], color="#333333", lw=1.4, linestyle=(0, (4, 2)), label="Necessary rate scale"),
], loc="lower right", frameon=False)
fig.savefig(OUT / "rate_comparison.pdf", metadata={"Title": "Analytical regret rate envelopes", "Author": "Richard Zhang"})
fig.savefig(OUT / "rate_comparison.png", dpi=180)
plt.close(fig)
