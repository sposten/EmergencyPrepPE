#!/usr/bin/env python3
"""Generate the SVG figures for The "Pro Enough" Guide to Emergency Preparedness.

Run from the repository root (sandbox off):
    uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch, Circle, Polygon

OUT = Path(__file__).resolve().parent

BLUE = "#2563eb"
RED = "#dc2626"
GREEN = "#16a34a"
INK = "#0f172a"
MUTED = "#475569"
AMBER = "#d97706"
SOFT_BLUE = "#eff6ff"
SOFT_RED = "#fef2f2"
SOFT_GREEN = "#f0fdf4"
SOFT_AMBER = "#fffbeb"
GRAY = "#e2e8f0"

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 11,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.edgecolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
})


def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor="white")
    import os
    if os.environ.get("PREVIEW_DIR"):
        fig.savefig(Path(os.environ["PREVIEW_DIR"]) / name.replace(".svg", ".png"), dpi=70, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name)


def blank(w=6.5, h=3.6):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100 * h / w)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, fc, ec, lw=1.5, r=1.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw))


# ---------------------------------------------------------------- 1. kit tiers
def fig_kit_tiers():
    fig, ax = blank(6.8, 5.2)
    tiers = [
        ("Tier 1: On you (every day)", "phone + small battery, keys, ID, a little cash,\nsmall light, any meds you can't skip", BLUE, SOFT_BLUE),
        ("Tier 2: In the car or at work/school", "water, snacks, warm layer, first aid basics,\njumper cables or jump pack, charger", GREEN, SOFT_GREEN),
        ("Tier 3: Go-bag (grab in 5 minutes)", "about 3 days: water, food, meds list + meds,\ndocument copies, cash, clothes, light, radio", AMBER, SOFT_AMBER),
        ("Tier 4: Home supply (shelter in place)", "about 2 weeks: water, no-cook food, lights,\nbatteries, power bank, sanitation, warm bedding", RED, SOFT_RED),
    ]
    H = 100 * 5.2 / 6.8
    n = len(tiers)
    for i, (title, body, ec, fc) in enumerate(tiers):
        y = H - 4 - (i + 1) * (H - 6) / n
        indent = i * 4
        box(ax, 2 + indent, y + 1, 96 - 2 * indent, (H - 6) / n - 2, fc, ec, lw=2)
        top = y + (H - 6) / n - 1
        ax.text(5 + indent, top - 3.2, title, fontsize=11.5, fontweight="bold", color=ec, va="center")
        ax.text(5 + indent, top - 6.2, body, fontsize=10, color=INK, va="top", linespacing=1.3)
    save(fig, "fig01_kit_tiers.svg")


# ---------------------------------------------------------------- 2. water math
def fig_water_math():
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    labels = ["1 person\n3 days", "1 person\n14 days", "3 people\n3 days", "3 people\n14 days"]
    gallons = [3, 14, 9, 42]
    colors = [BLUE, BLUE, GREEN, GREEN]
    bars = ax.bar(labels, gallons, color=colors, width=0.6)
    for b, g in zip(bars, gallons):
        ax.text(b.get_x() + b.get_width() / 2, g + 0.8, f"{g} gal", ha="center", fontsize=11, fontweight="bold")
    ax.set_ylabel("Gallons (1 gal per person per day)")
    ax.set_ylim(0, 50)
    ax.spines[["top", "right"]].set_visible(False)
    ax.axhline(42, color=RED, lw=1, ls="--")
    ax.text(-0.35, 44.5, "42 gal is about eight or nine 5-gal jugs",
            fontsize=9.5, color=RED)
    save(fig, "fig02_water_math.svg")


# ---------------------------------------------------------------- 3. fridge timeline
def fig_fridge_timeline():
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    rows = [("Refrigerator (door closed)", 4, BLUE), ("Half-full freezer", 24, GREEN), ("Full freezer", 48, GREEN)]
    for i, (label, hrs, c) in enumerate(rows):
        y = 2 - i
        ax.barh(y, hrs, color=c, height=0.5)
        ax.text(hrs + 0.8, y, f"about {hrs} h", va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks([2, 1, 0])
    ax.set_yticklabels([r[0] for r in rows])
    ax.set_xlim(0, 60)
    ax.set_ylim(-0.5, 2.8)
    ax.set_xticks([0, 4, 12, 24, 36, 48])
    ax.set_xlabel("Hours after the power goes out (keep the doors shut)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.text(60, 2.55, "Perishables above 40 °F for 2+ hours: throw out.", ha="right", fontsize=10, color=RED, fontweight="bold")
    save(fig, "fig03_fridge_timeline.svg")


# ---------------------------------------------------------------- 4. generator placement
def fig_generator():
    fig, ax = blank(6.6, 4.0)
    H = 100 * 4.0 / 6.6
    # house
    ax.add_patch(Rectangle((4, 14), 30, 36, fc=SOFT_BLUE, ec=INK, lw=2))
    ax.text(19, 40, "HOME", ha="center", fontsize=12, fontweight="bold")
    ax.text(19, 34, "CO alarms on\nevery level", ha="center", fontsize=9.5, color=BLUE)
    # garage
    ax.add_patch(Rectangle((4, 4), 20, 10, fc=SOFT_RED, ec=RED, lw=1.5))
    ax.text(14, 9, "garage: NO", ha="center", va="center", fontsize=9.5, color=RED, fontweight="bold")
    # porch
    ax.add_patch(Rectangle((34, 14), 7, 10, fc=SOFT_RED, ec=RED, lw=1.5))
    ax.text(37.5, 19, "porch\nNO", ha="center", va="center", fontsize=8.5, color=RED, fontweight="bold")
    # windows
    for yy in (27, 41):
        ax.add_patch(Rectangle((33.2, yy), 1.6, 4, fc="white", ec=BLUE, lw=1.5))
    ax.text(32, 28, "window", fontsize=8.5, color=BLUE, ha="right")
    # distance arrow
    ax.annotate("", xy=(78, 32), xytext=(35, 32), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.5))
    ax.text(57, 34.5, "at least 20 ft from windows,\ndoors and vents", ha="center", fontsize=10, fontweight="bold")
    # generator
    box(ax, 78, 27, 12, 10, SOFT_GREEN, GREEN, lw=2)
    ax.text(84, 32, "GEN", ha="center", va="center", fontsize=10, fontweight="bold", color=GREEN)
    # exhaust
    ax.add_patch(FancyArrowPatch((90, 32), (98, 32), arrowstyle="-|>", mutation_scale=14, color=MUTED, lw=1.5))
    ax.text(95, 22, "exhaust\npoints AWAY", ha="center", fontsize=9, color=MUTED)
    # cord
    ax.plot([84, 84, 34], [37, 47.5, 47.5], color=AMBER, lw=2.5)
    ax.add_patch(Circle((34, 47.5), 0.9, fc=AMBER, ec=AMBER))
    ax.text(62, 50, "heavy-duty outdoor cord (never into a wall outlet)", ha="center", fontsize=9, color=AMBER)
    ax.text(80, 18, "dry, level,\nopen air", ha="center", fontsize=9, color=GREEN)
    ax.set_ylim(0, H)
    save(fig, "fig04_generator_placement.svg")


# ---------------------------------------------------------------- 5. fire escape plan
def fig_escape():
    fig, ax = blank(6.6, 4.0)
    ax.add_patch(Rectangle((5, 5), 66, 50, fc="white", ec=INK, lw=2.5))
    ax.plot([38, 38], [5, 55], color=INK, lw=1.5)
    ax.plot([5, 38], [30, 30], color=INK, lw=1.5)
    ax.plot([38, 71], [32, 32], color=INK, lw=1.5)
    ax.text(21.5, 44, "Bedroom 1", ha="center", fontsize=10.5, fontweight="bold")
    ax.text(21.5, 18, "Bedroom 2", ha="center", fontsize=10.5, fontweight="bold")
    ax.text(54.5, 46, "Kitchen / living", ha="center", fontsize=10.5, fontweight="bold")
    ax.text(54.5, 18, "Hall + front door", ha="center", fontsize=10.5, fontweight="bold")
    # smoke alarms
    for (x, y) in [(15, 51), (15, 26), (44, 28), (60, 51)]:
        ax.add_patch(Circle((x, y), 1.6, fc=RED, ec=RED))
    ax.text(76, 52, "smoke alarm", fontsize=9, color=RED)
    ax.add_patch(Circle((74, 52.8), 1.6, fc=RED, ec=RED))
    # door gaps (primary routes)
    ax.add_patch(FancyArrowPatch((21, 38), (45, 38), arrowstyle="-|>", mutation_scale=14, color=GREEN, lw=2))
    ax.add_patch(FancyArrowPatch((21, 22), (52, 22), arrowstyle="-|>", mutation_scale=14, color=GREEN, lw=2))
    ax.add_patch(FancyArrowPatch((50, 40), (60, 12), arrowstyle="-|>", mutation_scale=14, color=GREEN, lw=2))
    ax.add_patch(FancyArrowPatch((60, 12), (80, 12), arrowstyle="-|>", mutation_scale=14, color=GREEN, lw=2))
    # windows as second way out
    ax.add_patch(FancyArrowPatch((8, 44), (-2, 44), arrowstyle="-|>", mutation_scale=14, color=BLUE, lw=2, ls="--"))
    ax.add_patch(FancyArrowPatch((8, 16), (-2, 16), arrowstyle="-|>", mutation_scale=14, color=BLUE, lw=2, ls="--"))
    # meeting spot
    ax.add_patch(Circle((88, 12), 4, fc=SOFT_GREEN, ec=GREEN, lw=2))
    ax.text(88, 12, "MEET", ha="center", va="center", fontsize=9, fontweight="bold", color=GREEN)
    ax.text(88, 3.5, "mailbox across\nthe street", ha="center", fontsize=9, color=GREEN)
    ax.text(73, 42, "green = way out #1\nblue dashed = way out #2\n(window; check it opens)", fontsize=9.5, color=INK)
    ax.set_xlim(-4, 100)
    save(fig, "fig05_fire_escape_plan.svg")


# ---------------------------------------------------------------- 6. flood depths
def fig_flood():
    fig, ax = blank(6.6, 3.6)
    H = 100 * 3.6 / 6.6
    ax.plot([0, 100], [8, 8], color=INK, lw=2)
    cols = [(15, "6 in", 4, "can knock an adult\noff their feet\n(fast-moving water)"),
            (48, "12 in", 8, "can float and carry\naway a small car"),
            (81, "about 2 ft", 16, "can carry away most\nvehicles, incl. SUVs\nand pickups")]
    for x, lab, d, txt in cols:
        ax.add_patch(Rectangle((x - 14, 8), 28, d, fc=BLUE, ec=BLUE, alpha=0.35))
        ax.annotate("", xy=(x + 15.5, 8 + d), xytext=(x + 15.5, 8), arrowprops=dict(arrowstyle="<->", color=BLUE))
        ax.text(x, 8 + d + 2, lab, ha="center", fontsize=12, fontweight="bold", color=BLUE)
        ax.text(x, 8 + d + 7, txt, ha="center", va="bottom", fontsize=9.5)
    ax.text(50, 2, "Moving water is stronger than it looks, and you can't see the road under it. Turn around.",
            ha="center", fontsize=10, color=RED, fontweight="bold")
    ax.set_ylim(0, H)
    save(fig, "fig06_flood_depths.svg")


# ---------------------------------------------------------------- 7. warm room
def fig_warm_room():
    fig, ax = blank(6.6, 4.0)
    ax.add_patch(Rectangle((4, 4), 92, 52, fc="white", ec=INK, lw=2.5))
    ax.plot([40, 40], [4, 56], color=INK, lw=1.5)
    ax.plot([68, 68], [4, 56], color=INK, lw=1.5)
    ax.plot([40, 68], [30, 30], color=INK, lw=1.5)
    ax.add_patch(Rectangle((40.8, 4.8), 26.4, 24.4, fc=SOFT_AMBER, ec=AMBER, lw=2))
    ax.text(54, 25, "WARM ROOM", ha="center", fontsize=11, fontweight="bold", color=AMBER)
    ax.text(54, 9, "interior, few windows,\neveryone + pets,\nmattresses on floor,\nhats + sleeping bags", ha="center", fontsize=9)
    ax.text(22, 46, "Closed-off rooms\n(doors shut)", ha="center", fontsize=10, color=MUTED)
    ax.text(82, 46, "Closed-off\nroom", ha="center", fontsize=10, color=MUTED)
    ax.text(54, 44, "Kitchen\n(no oven or\nstove for heat)", ha="center", fontsize=9.5, color=RED)
    # towel at door
    ax.plot([45, 58], [29.4, 29.4], color=BLUE, lw=5)
    ax.text(30, 33, "towel along\nthe door gap", ha="center", fontsize=9, color=BLUE)
    ax.add_patch(FancyArrowPatch((36, 32), (45, 29.6), arrowstyle="-|>", mutation_scale=10, color=BLUE))
    # CO alarm
    ax.add_patch(Circle((64.5, 21.5), 1.6, fc=RED, ec=RED))
    ax.text(72, 12, "battery CO alarm\nin the warm room", ha="left", fontsize=9, color=RED)
    ax.add_patch(FancyArrowPatch((71.5, 14.5), (65.8, 20.3), arrowstyle="-|>", mutation_scale=10, color=RED))
    ax.text(22, 12, "Curtains: open on\nsunny windows by day,\nclosed everywhere at dusk", ha="center", fontsize=9, color=GREEN)
    save(fig, "fig07_warm_room.svg")


# ---------------------------------------------------------------- 8. budget month
def fig_budget():
    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    weeks = ["Week 1\nplan", "Week 2\nwater + light", "Week 3\nfood + power", "Week 4\nsafety + gaps"]
    cats = [
        ("Water", [0, 22, 0, 0], BLUE),
        ("Light + power", [0, 28, 30, 0], AMBER),
        ("Food", [0, 0, 30, 0], GREEN),
        ("Safety gear", [0, 0, 0, 40], RED),
    ]
    bottom = [0, 0, 0, 0]
    for name, vals, c in cats:
        ax.bar(weeks, vals, bottom=bottom, color=c, label=name, width=0.6)
        bottom = [b + v for b, v in zip(bottom, vals)]
    for i, b in enumerate(bottom):
        ax.text(i, b + 1.5, r"\$" + str(b), ha="center", fontweight="bold")
    ax.text(0, 6, "free:\n(apps, alerts,\nplan, contacts)", ha="center", fontsize=9, color=MUTED)
    ax.set_ylabel("Spent that week (US dollars)")
    ax.set_ylim(0, 75)
    ax.legend(frameon=False, fontsize=9, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    ax.spines[["top", "right"]].set_visible(False)
    ax.text(-0.3, 70, r"Total \$150, split three ways", ha="left", fontsize=10, color=INK, fontweight="bold")
    save(fig, "fig08_budget_month.svg")


if __name__ == "__main__":
    fig_kit_tiers()
    fig_water_math()
    fig_fridge_timeline()
    fig_generator()
    fig_escape()
    fig_flood()
    fig_warm_room()
    fig_budget()
