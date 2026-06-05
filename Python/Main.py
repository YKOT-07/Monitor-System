import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import deque

from cpu import calcul_cpu
from ram import lire_memoire
from stockage import lire_stockage
from processus import lister_processus

# ── Couleurs ──────────────────────────────────────────
BG        = "#0d1117"
ACCENT    = "#58a6ff"
GREEN     = "#3fb950"
ORANGE    = "#d29922"
RED       = "#f85149"
GRAY      = "#8b949e"
TEXT      = "#e6edf3"
SUBTEXT   = "#8b949e"

HISTORY   = 60
cpu_hist  = deque([0.0] * HISTORY, maxlen=HISTORY)
ram_hist  = deque([0.0] * HISTORY, maxlen=HISTORY)

def couleur_valeur(pct):
    if pct < 60:
        return GREEN
    elif pct < 85:
        return ORANGE
    return RED

def dessiner_jauge(ax, valeur, label, couleur):
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-0.3, 1.2)
    ax.set_aspect("equal")
    ax.axis("off")

    # fond
    xs_bg = [math.cos(math.pi - t * math.pi / 180) for t in range(181)]
    ys_bg = [math.sin(math.pi - t * math.pi / 180) for t in range(181)]
    ax.plot(xs_bg, ys_bg, color="#21262d", linewidth=14, solid_capstyle="round")

    # arc rempli
    fill_deg = int(valeur * 1.80)
    xs_fg = [math.cos(math.pi - t * math.pi / 180) for t in range(fill_deg + 1)]
    ys_fg = [math.sin(math.pi - t * math.pi / 180) for t in range(fill_deg + 1)]
    ax.plot(xs_fg, ys_fg, color=couleur, linewidth=14, solid_capstyle="round")

    # texte
    ax.text(0, 0.30, f"{valeur:.1f}%", ha="center", va="center", fontsize=18, fontweight="bold", color=TEXT, fontfamily="monospace")
    ax.text(0, -0.05, label, ha="center", va="center", fontsize=9, color=SUBTEXT, fontfamily="monospace")

def maj(frame):
    cpu = calcul_cpu()
    mem_total, mem_utilisee = lire_memoire()
    total_disk, utilise_disk = lire_stockage()
    processus = lister_processus()

    ram_pct   = mem_utilisee / mem_total * 100 if mem_total else 0
    disk_pct  = utilise_disk / total_disk * 100 if total_disk else 0

    # Mise à jour des jauges
    for ax in [ax_cpu, ax_ram, ax_disk]:
        ax.clear()
        ax.set_facecolor(BG)
    dessiner_jauge(ax_cpu, cpu, "CPU", couleur_valeur(cpu))
    dessiner_jauge(ax_ram, ram_pct, "RAM", couleur_valeur(ram_pct))
    dessiner_jauge(ax_disk, disk_pct, "DISK", couleur_valeur(disk_pct))

    # Tableau des processus (top 15)
    ax_proc.clear()
    ax_proc.set_facecolor(BG)
    ax_proc.axis("off")

    top = sorted([p for p in processus if isinstance(p[3], int)], key=lambda x: x[3], reverse=True)[:15]

    cols = ["PID", "Nom", "État", "Mém (kB)"]
    rows = [[p[0], p[1], p[2], f"{p[3]:,}"] for p in top]

    if rows:
        table = ax_proc.table(
            cellText=rows,
            colLabels=cols,
            loc="center",
            cellLoc="left",
            colWidths=[0.1, 0.4, 0.1, 0.2]
        )
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1, 1.6)

        for (r, c), cell in table.get_celld().items():
            cell.set_facecolor("#161b22" if r % 2 == 0 else "#0d1117")
            cell.set_edgecolor("#21262d")
            cell.set_text_props(color=TEXT if r > 0 else ACCENT, fontfamily="monospace")

    fig.canvas.draw_idle()

# ── Construction de la figure ──────────────────────────
fig = plt.figure(figsize=(14, 9), facecolor=BG)
fig.canvas.manager.set_window_title("Moniteur Système")

fig.text(0.02, 0.96, "SYSTEM - MONITOR", color=TEXT, fontsize=13,
         fontweight="bold", fontfamily="monospace", va="top")

gs = fig.add_gridspec(
    2, 3,
    top=0.88, bottom=0.04,
    left=0.03, right=0.97,
    hspace=0.3, wspace=0.35,
    height_ratios=[1, 1.8]
)

ax_cpu  = fig.add_subplot(gs[0, 0])
ax_ram  = fig.add_subplot(gs[0, 1])
ax_disk = fig.add_subplot(gs[0, 2])
ax_proc = fig.add_subplot(gs[1, :])

for ax in [ax_cpu, ax_ram, ax_disk, ax_proc]:
    ax.set_facecolor(BG)
    for spine in ax.spines.values():
        spine.set_edgecolor("#21262d")

ani = FuncAnimation(fig, maj, interval=2000, cache_frame_data=False)

plt.show()