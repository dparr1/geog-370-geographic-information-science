"""Figure for Chapter 1 (What Is GIS?): the GIS process as a cycle, for the PDF.

The web book draws this diagram with Mermaid. Mermaid can only lay the cycle
out as one long row, which is unreadable once it is shrunk to the width of a
PDF page, so the PDF uses this two-row version instead (the chapter picks it
with a content-visible block). Same steps, same arrows: thick arrows are the
links to the physical world.

Usage: python what_is_gis.py
"""
from pathlib import Path
from matplotlib.patches import FancyBboxPatch
from style import plt, save, NAVY, PINE, WATER, DOGWOOD

OUT = Path(__file__).resolve().parents[2] / "images" / "what-is-gis"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 25, 10  # step box size


def box(ax, x, y, text, fc=WATER, round_=0.8):
    ax.add_patch(FancyBboxPatch((x - W / 2, y - H / 2), W, H,
                                boxstyle=f"round,pad=0,rounding_size={round_}",
                                fc=fc, ec=NAVY, lw=1.1, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=10, zorder=3,
            linespacing=1.15)


def arrow(ax, a, b, lw=1.2, rad=0.0, color=NAVY):
    ax.annotate("", xy=b, xytext=a, zorder=1,
                arrowprops=dict(arrowstyle="-|>,head_length=0.6,head_width=0.3"
                                if lw < 2 else "-|>,head_length=0.8,head_width=0.45",
                                color=color, lw=lw, shrinkA=0, shrinkB=0,
                                connectionstyle=f"arc3,rad={rad}"))


def gis_process():
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 49)
    ax.axis("off")

    top, bottom = 39, 10
    xs = [42, 74, 106]
    mid = (top + bottom) / 2
    # The physical world sits outside the loop, on the left.
    ax.add_patch(FancyBboxPatch((0.5, mid - 6.5), 22, 13,
                                boxstyle="round,pad=0,rounding_size=5",
                                fc=DOGWOOD, ec=PINE, lw=1.4, zorder=2))
    ax.text(11.5, mid, "The physical\nworld", ha="center", va="center",
            fontsize=10, weight="bold", color=PINE, zorder=3, linespacing=1.15)

    box(ax, xs[0], top, "Define protocols")
    box(ax, xs[1], top, "Collect and edit\nspatial data")
    box(ax, xs[2], top, "Analyze")
    box(ax, xs[2], bottom, "Report results")
    box(ax, xs[1], bottom, "Decide and act")

    # Steps inside the loop.
    arrow(ax, (xs[0] + W / 2, top), (xs[1] - W / 2, top))
    arrow(ax, (xs[1] + W / 2, top), (xs[2] - W / 2, top))
    arrow(ax, (xs[2], top - H / 2), (xs[2], bottom + H / 2))
    arrow(ax, (xs[2] - W / 2, bottom), (xs[1] + W / 2, bottom))
    # Thick arrows: data come in from the world, decisions go back out.
    arrow(ax, (11.5, mid + 6.5), (xs[0] - W / 2, top), lw=2.6, rad=-0.35, color=PINE)
    arrow(ax, (xs[1] - W / 2, bottom), (11.5, mid - 6.5), lw=2.6, rad=-0.35, color=PINE)
    save(fig, OUT / "gis-process.png")


if __name__ == "__main__":
    gis_process()
