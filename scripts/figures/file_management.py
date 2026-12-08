"""Figures for the File Management for GIS appendix (file-management.qmd).

Schematic diagrams, drawn from scratch: a project folder, the parts of a
shapefile, absolute and relative paths, the zip workflow, and the same folder
in File Explorer and the ArcGIS Pro Catalog pane (not a screenshot). The QGIS
Browser screenshot comes from qgis_file_browser.py.

Usage: python file_management.py
"""
from pathlib import Path
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon, FancyArrowPatch
from style import plt, save, NAVY, PINE, BLUE, BASIN, CORNER, FOG, CLAY, POPLAR, SAND, DOGWOOD, LAND, WATER, GINKGO

OUT = Path(__file__).resolve().parents[2] / "images" / "file-management"
OUT.mkdir(parents=True, exist_ok=True)
MONO = "DejaVu Sans Mono"
# DejaVu Sans fills in the check, cross, and \u25b8 glyphs that Inter lacks.
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]


def rbox(ax, x, y, w, h, fc, ec=NAVY, lw=1, r=0.25, z=1, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, zorder=z, ls=ls))


def folder(ax, x, y, s=0.32, fc=GINKGO, z=3):
    """A small folder icon with its lower-left corner at (x, y)."""
    ax.add_patch(Polygon([(x, y), (x, y + s * 0.78), (x + s * 0.08, y + s * 0.86), (x + s * 0.4, y + s * 0.86),
                          (x + s * 0.48, y + s * 0.78), (x + s, y + s * 0.78), (x + s, y)],
                         closed=True, fc=fc, ec="#B8860B", lw=0.8, zorder=z))


def page(ax, x, y, s=0.32, fc="white", ec=BASIN, z=3, label=None, lc=NAVY):
    """A small file icon with a folded corner."""
    w, h = s * 0.78, s
    ax.add_patch(Polygon([(x, y), (x, y + h), (x + w * 0.65, y + h), (x + w, y + h * 0.72), (x + w, y)],
                         closed=True, fc=fc, ec=ec, lw=0.8, zorder=z))
    if label:
        ax.text(x + w / 2, y + h * 0.35, label, ha="center", va="center", fontsize=5.5, color=lc, weight="bold", zorder=z + 1)


def arrow(ax, x0, y0, x1, y1, color=NAVY, lw=1.6, ls="-", ms=14, z=2, cs="arc3"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms, color=color,
                                 lw=lw, ls=ls, zorder=z, connectionstyle=cs))


def tree_line(ax, x, y0, y1, ys):
    ax.plot([x, x], [y0, y1], color=CORNER, lw=1.2, zorder=1)
    for y in ys:
        ax.plot([x, x + 0.35], [y, y], color=CORNER, lw=1.2, zorder=1)


# ---------------------------------------------------------------- project folder
def project_folder():
    fig, ax = plt.subplots(figsize=(10, 6.4))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10.6)
    ax.axis("off")

    # rows: (indent level, kind, name, note, color for note)
    rows = [
        (0, "folder", "GEOG370", "One folder for the course, near the top of a local drive"),
        (1, "folder", "Lab05_joins", "One folder for each lab or project"),
        (2, "qgz", "lab05.qgz", "QGIS project: links to data, not the data"),
        (2, "aprx", "lab05.aprx", "ArcGIS Pro project"),
        (2, "gdb", "lab05.gdb", "ArcGIS Pro's default geodatabase (a folder)"),
        (2, "folder", "downloads", "Original zip files, kept untouched"),
        (3, "zip", "tl_2025_37_county.zip", None),
        (2, "folder", "data", "Extracted data, ready to use"),
        (3, "shp", "tl_2025_37_county.shp  (+ .shx .dbf .prj ...)", None),
        (3, "csv", "acs2024_nc_county.csv", None),
        (2, "folder", "output", "New layers made by tools"),
        (3, "gpkg", "counties_joined.gpkg", None),
        (2, "folder", "maps", "Exported maps and screenshots"),
        (3, "pdf", "lab05_map.pdf", None),
    ]
    top = 9.7
    dy = 0.66
    ind = 0.62
    x0 = 0.6
    colors = {"qgz": (DOGWOOD, "Q"), "aprx": (WATER, "P"), "zip": (CORNER, "ZIP"), "shp": (LAND, "SHP"),
              "csv": ("white", "CSV"), "gpkg": (LAND, "GPKG"), "pdf": (SAND, "PDF")}
    ypos = {}
    for i, (lvl, kind, name, note) in enumerate(rows):
        y = top - i * dy
        x = x0 + lvl * ind
        ypos[i] = (x, y)
        if kind in ("folder", "gdb"):
            folder(ax, x, y - 0.14, fc=GINKGO if kind == "folder" else "#F7C9A0")
        else:
            fc, lab = colors[kind]
            page(ax, x + 0.03, y - 0.16, fc=fc, label=lab)
        ax.text(x + 0.48, y, name, va="center", fontsize=10.5, family=MONO,
                weight="bold" if kind in ("folder", "gdb") else "normal", color=NAVY)
        if note:
            ax.plot([7.6, 7.85], [y, y], color=CORNER, lw=1)
            ax.text(8.0, y, note, va="center", fontsize=9.5, color=BASIN)
    # tree lines
    def children(i):
        lvl = rows[i][0]
        out = []
        for j in range(i + 1, len(rows)):
            if rows[j][0] <= lvl:
                break
            if rows[j][0] == lvl + 1:
                out.append(j)
        return out
    for i, r in enumerate(rows):
        if r[1] == "folder":
            ch = children(i)
            if ch:
                x, y = ypos[i]
                ys = [ypos[j][1] for j in ch]
                tree_line(ax, x + 0.16, y - 0.18, ys[-1], ys)
    ax.text(x0, 10.35, r"C:\GEOG370\Lab05_joins\   or   /Users/you/GEOG370/Lab05_joins/",
            fontsize=10, family=MONO, color=PINE, va="center")
    rbox(ax, 7.85, 0.25, 8.1, 0.75, SAND, ec=POPLAR, lw=1)
    ax.text(8.05, 0.625, "Short path, no spaces, not in Downloads or a synced folder",
            va="center", fontsize=9, color=NAVY, weight="bold")
    save(fig, OUT / "fm-project-folder.png")


# ---------------------------------------------------------------- shapefile parts
def shapefile_parts():
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis("off")
    parts = [
        (".shp", "geometry", "required", CLAY),
        (".shx", "geometry index", "required", CLAY),
        (".dbf", "attribute table", "required", CLAY),
        (".prj", "coordinate system", "needed", POPLAR),
        (".cpg", "text encoding", "optional", BASIN),
        (".sbn, .sbx", "spatial index", "optional", BASIN),
        (".shp.xml", "metadata", "optional", BASIN),
    ]
    rbox(ax, 0.3, 1.9, 9.1, 6.7, "white", ec=CORNER, lw=1.2)
    ax.text(0.6, 8.25, "In File Explorer or Finder", fontsize=11, weight="bold", color=NAVY, va="center")
    for i, (ext, what, need, col) in enumerate(parts):
        y = 7.5 - i * 0.8
        page(ax, 0.7, y - 0.2, s=0.42, fc=FOG)
        ax.text(1.25, y, "nc_counties" + ext, fontsize=10.5, family=MONO, va="center", color=NAVY)
        ax.text(5.0, y, what, fontsize=9.5, va="center", color=BASIN)
        rbox(ax, 7.75, y - 0.24, 1.4, 0.48, col if need != "optional" else FOG, ec=col, lw=1, r=0.2)
        ax.text(8.45, y, need, ha="center", va="center", fontsize=8.5, weight="bold",
                color="white" if need != "optional" else BASIN)
    # bracket and arrow
    ax.plot([9.6, 9.8, 9.8, 9.6], [7.8, 7.8, 2.4, 2.4], color=NAVY, lw=1.4)
    arrow(ax, 9.85, 5.1, 11.4, 5.1, lw=2)
    rbox(ax, 11.5, 3.6, 4.2, 3.0, "white", ec=CORNER, lw=1.2)
    ax.text(11.75, 6.2, "In QGIS or ArcGIS Pro", fontsize=11, weight="bold", color=NAVY, va="center")
    ax.add_patch(Polygon([(11.9, 4.6), (12.15, 5.25), (12.6, 5.15), (12.7, 4.55), (12.3, 4.3)], closed=True,
                         fc=LAND, ec=PINE, lw=1.2, zorder=3))
    ax.text(12.95, 4.8, "nc_counties", fontsize=11, family=MONO, va="center", color=NAVY, weight="bold")
    ax.text(11.75, 3.95, "one layer", fontsize=9.5, color=BASIN, va="center")
    # warning
    rbox(ax, 0.3, 0.2, 15.4, 1.35, "#FDECEC", ec=CLAY, lw=1.2)
    page(ax, 0.7, 0.62, s=0.5, fc=FOG)
    ax.text(1.35, 0.88, "nc_counties.shp", fontsize=10.5, family=MONO, va="center", color=NAVY)
    ax.text(4.45, 0.88, "\u2716", fontsize=16, color=CLAY, va="center", ha="center")
    ax.text(4.95, 1.05, "Copied or emailed by itself, the .shp won't open, or opens with no attributes and no",
            fontsize=9.2, color=NAVY, va="center")
    ax.text(4.95, 0.7, "location. Copy, rename, zip, and delete all of the parts together.",
            fontsize=9.2, color=NAVY, va="center")
    save(fig, OUT / "fm-shapefile-parts.png")


# ---------------------------------------------------------------- paths
def paths():
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.4))
    for ax, relative in zip(axes, (True, False)):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 9)
        ax.axis("off")
        col = PINE if relative else CLAY
        ax.set_title("Relative paths" if relative else "Absolute paths", loc="left", color=col, fontsize=13)
        # before
        for k, (drive, x) in enumerate(((r"C:\GEOG370", 0.2), (r"E:\  (USB drive)", 5.2))):
            rbox(ax, x, 3.3, 4.6, 5.3, FOG if k == 0 else "white", ec=CORNER, lw=1.2)
            ax.text(x + 0.25, 8.2, drive, fontsize=9.5, family=MONO, color=BASIN, va="center")
            folder(ax, x + 0.3, 7.25, s=0.42)
            ax.text(x + 0.85, 7.42, "Lab05_joins", fontsize=9.5, family=MONO, weight="bold", va="center")
            page(ax, x + 0.75, 6.35, s=0.38, fc=DOGWOOD, label="Q")
            ax.text(x + 1.2, 6.5, "lab05.qgz", fontsize=9, family=MONO, va="center")
            folder(ax, x + 0.75, 5.45, s=0.38)
            ax.text(x + 1.25, 5.6, "data", fontsize=9, family=MONO, va="center")
            page(ax, x + 1.2, 4.55, s=0.38, fc=LAND)
            ax.text(x + 1.6, 4.7, "nc_counties.shp", fontsize=8.5, family=MONO, va="center")
            ax.plot([x + 0.5, x + 0.5], [7.2, 5.6], color=CORNER, lw=1, zorder=1)
        arrow(ax, 4.85, 7.4, 5.35, 7.4, color=NAVY, lw=2)
        ax.text(5.1, 6.85, "move", ha="center", fontsize=8.5, color=BASIN)
        stored = "data/nc_counties.shp" if relative else r"C:\GEOG370\Lab05_joins" "\n" r"   \data\nc_counties.shp"
        ax.text(0.2, 2.6, "The project stores:", fontsize=9.5, color=NAVY, weight="bold")
        ax.text(0.2, 1.95, stored, fontsize=9.5, family=MONO, color=col, va="top")
        if relative:
            ax.text(5.4, 2.6, "\u2714  After the move, the link still", fontsize=10, color=PINE, weight="bold")
            ax.text(5.4, 2.05, "    works: data/ is still next to", fontsize=10, color=PINE)
            ax.text(5.4, 1.55, "    the project.", fontsize=10, color=PINE)
            arrow(ax, 8.15, 6.5, 9.2, 4.95, color=PINE, lw=1.4, cs="arc3,rad=-0.3")
        else:
            ax.text(5.4, 2.6, "\u2716  After the move, C:\\GEOG370", fontsize=10, color=CLAY, weight="bold")
            ax.text(5.4, 2.05, "    no longer has the data:", fontsize=10, color=CLAY)
            ax.text(5.4, 1.55, "    the link is broken.", fontsize=10, color=CLAY)
            arrow(ax, 5.9, 6.35, 3.4, 4.95, color=CLAY, lw=1.4, ls="--", cs="arc3,rad=0.25")
            ax.text(4.35, 5.95, "\u2716", fontsize=14, color=CLAY, ha="center", va="center", zorder=5)
        ax.text(0.2, 0.4, "Data outside the project folder (Downloads, a USB drive) breaks either way.",
                fontsize=8.2, color=BASIN) if not relative else None
    save(fig, OUT / "fm-paths.png")


# ---------------------------------------------------------------- zip workflow
def zip_workflow():
    fig, ax = plt.subplots(figsize=(11, 4.8))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 8.6)
    ax.axis("off")
    steps = [
        ("1  Download", ["tl_2025_37_county.zip", "arrives in Downloads.", "Move it to the lab's", "downloads folder."], CORNER),
        ("2  Extract", ["Windows: right-click \u25b8", "Extract All.", "Mac: double-click.", "Extract into data."], SAND),
        ("3  Check", ["All the parts are there:", ".shp .shx .dbf .prj", "A zip inside? Extract", "that one too."], WATER),
        ("4  Add to the map", ["From the data folder,", "in the QGIS Browser or", "the ArcGIS Pro", "Catalog pane."], DOGWOOD),
    ]
    w, gap = 4.3, 0.8
    for i, (title, lines, col) in enumerate(steps):
        x = 0.3 + i * (w + gap)
        rbox(ax, x, 3.0, w, 4.9, col, ec=NAVY, lw=1)
        ax.text(x + 0.3, 7.35, title, fontsize=12, weight="bold", color=NAVY, va="center")
        for k, ln in enumerate(lines):
            mono = ln.startswith(".") or ln.endswith(".zip")
            ax.text(x + 0.3, 6.5 - k * 0.62, ln, fontsize=8.6 if mono else 9.5, color=NAVY, va="center",
                    family=MONO if mono else None)
        if i == 0:
            page(ax, x + 0.3, 3.35, s=0.6, fc=CORNER, label="ZIP")
        if i == 1:
            page(ax, x + 0.3, 3.35, s=0.6, fc=CORNER, label="ZIP")
            arrow(ax, x + 0.95, 3.65, x + 1.6, 3.65, lw=1.3)
            folder(ax, x + 1.7, 3.35, s=0.62)
        if i == 2:
            for k in range(4):
                page(ax, x + 0.3 + k * 0.55, 3.35, s=0.55, fc=LAND)
        if i == 3:
            ax.add_patch(Polygon([(x + 0.35, 3.35), (x + 0.6, 4.05), (x + 1.15, 3.95), (x + 1.25, 3.4)], closed=True,
                                 fc=LAND, ec=PINE, lw=1.2, zorder=3))
        if i < 3:
            arrow(ax, x + w + 0.08, 5.45, x + w + gap - 0.08, 5.45, lw=2)
    # don't arrow
    ax.add_patch(FancyArrowPatch((1.6, 2.9), (17.0, 2.9), arrowstyle="-|>", mutation_scale=16, color=CLAY, lw=1.8,
                                 ls="--", connectionstyle="arc3,rad=0.18", zorder=2))
    ax.text(9.3, 0.75, "\u2716", fontsize=16, color=CLAY, ha="center", va="center")
    ax.text(9.8, 0.75, "Don't add data from inside the zip file", fontsize=10.5, color=CLAY, weight="bold", va="center")
    save(fig, OUT / "fm-zip-workflow.png")


# ---------------------------------------------------------------- File Explorer vs Catalog
def pro_catalog():
    fig, ax = plt.subplots(figsize=(11, 6.2))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 11.4)
    ax.axis("off")

    def window(x, w, title, bar):
        rbox(ax, x, 0.2, w, 10.9, "white", ec=BASIN, lw=1.2, r=0.15)
        ax.add_patch(Rectangle((x, 10.3), w, 0.8, fc=bar, ec=BASIN, lw=1.2, zorder=2))
        ax.text(x + 0.3, 10.7, title, color="white", fontsize=11, weight="bold", va="center", zorder=3)

    # File Explorer
    window(0.2, 9.4, "File Explorer:  C:\\GEOG370\\Lab05_joins", NAVY)
    rows = [
        (0, "folder", "lab05.gdb", None),
        (1, "file", "a00000001.gdbtable", None),
        (1, "file", "a00000001.gdbtablx", None),
        (1, "file", "a00000009.gdbtable", None),
        (1, "file", "a00000009.spx", None),
        (1, "file", "gdb", "...and dozens more"),
        (0, "folder", "data", None),
        (1, "file", "acs2024_nc_county.csv", None),
        (1, "shp", "nc_counties.cpg", None),
        (1, "shp", "nc_counties.dbf", None),
        (1, "shp", "nc_counties.prj", None),
        (1, "shp", "nc_counties.shp", None),
        (1, "shp", "nc_counties.shp.xml", None),
        (1, "shp", "nc_counties.shx", None),
        (0, "aprx", "lab05.aprx", None),
    ]
    for i, (lvl, kind, name, note) in enumerate(rows):
        y = 9.75 - i * 0.62
        x = 0.6 + lvl * 0.6
        if kind == "folder":
            folder(ax, x, y - 0.15, s=0.36, fc=GINKGO if name != "lab05.gdb" else "#F7C9A0")
        else:
            page(ax, x + 0.03, y - 0.17, s=0.34, fc=LAND if kind == "shp" else (WATER if kind == "aprx" else FOG))
        ax.text(x + 0.5, y, name, fontsize=9.5, family=MONO, va="center", color=NAVY)
        if note:
            ax.text(x + 1.3, y, note, fontsize=9, color=BASIN, va="center", style="italic")
    rbox(ax, 5.4, 7.1, 3.95, 2.0, "#FDECEC", ec=CLAY, lw=1, r=0.2)
    ax.text(5.6, 8.6, "Files inside a .gdb:", fontsize=9, color=CLAY, weight="bold", va="center")
    ax.text(5.6, 8.1, "never rename, move,", fontsize=9, color=CLAY, va="center")
    ax.text(5.6, 7.6, "or delete them here", fontsize=9, color=CLAY, va="center")
    rbox(ax, 5.4, 2.0, 3.95, 1.6, SAND, ec=POPLAR, lw=1, r=0.2)
    ax.text(5.6, 3.1, "Six files, one", fontsize=9, color=NAVY, weight="bold", va="center")
    ax.text(5.6, 2.55, "shapefile", fontsize=9, color=NAVY, weight="bold", va="center")
    ax.plot([5.3, 5.15, 5.15, 5.3], [4.8, 4.8, 1.55, 1.55], color=POPLAR, lw=1.4)

    # Catalog pane
    window(10.4, 9.4, "ArcGIS Pro:  Catalog pane", PINE)
    crow = [
        (0, "header", "Project"),
        (1, "folder", "Folders"),
        (2, "folder", "Lab05_joins"),
        (3, "gdb", "lab05.gdb"),
        (4, "fc", "counties"),
        (4, "fc", "counties_joined"),
        (3, "folder", "data"),
        (4, "fc", "nc_counties.shp"),
        (4, "table", "acs2024_nc_county.csv"),
        (3, "aprx", "lab05.aprx"),
        (1, "db", "Databases"),
    ]
    for i, (lvl, kind, name) in enumerate(crow):
        y = 9.75 - i * 0.72
        x = 10.8 + lvl * 0.55
        if kind == "header":
            ax.text(x, y, name, fontsize=10.5, weight="bold", color=NAVY, va="center")
            continue
        if kind == "folder":
            folder(ax, x, y - 0.15, s=0.36)
        elif kind in ("gdb", "db"):
            ax.add_patch(Rectangle((x + 0.04, y - 0.17), 0.3, 0.34, fc="#F7C9A0", ec="#B8860B", lw=0.8, zorder=3))
        elif kind == "fc":
            ax.add_patch(Polygon([(x + 0.02, y - 0.15), (x + 0.12, y + 0.16), (x + 0.34, y + 0.12), (x + 0.36, y - 0.14)],
                                 closed=True, fc=LAND, ec=PINE, lw=1, zorder=3))
        elif kind == "table":
            ax.add_patch(Rectangle((x + 0.02, y - 0.15), 0.34, 0.3, fc="white", ec=BASIN, lw=0.8, zorder=3))
            ax.plot([x + 0.02, x + 0.36], [y + 0.02, y + 0.02], color=BASIN, lw=0.6, zorder=4)
        else:
            page(ax, x + 0.03, y - 0.17, s=0.34, fc=WATER if kind == "aprx" else FOG)
        ax.text(x + 0.5, y, name, fontsize=9.5, family=MONO if kind not in ("db", "tb") or True else None,
                va="center", color=NAVY, weight="bold" if kind in ("gdb",) else "normal")
    rbox(ax, 10.8, 0.6, 8.6, 1.3, DOGWOOD, ec=PINE, lw=1, r=0.2)
    ax.text(11.0, 1.45, "Datasets, not files: copy, paste, rename, and delete", fontsize=9.5, color=NAVY, va="center", weight="bold")
    ax.text(11.0, 0.95, "here, and every part moves together.", fontsize=9.5, color=NAVY, va="center", weight="bold")
    ax.text(0.6, 0.45, "Schematic drawing, not a screenshot.", fontsize=8.5, color=BASIN, style="italic")
    save(fig, OUT / "fm-pro-catalog.png")


if __name__ == "__main__":
    project_folder()
    shapefile_parts()
    paths()
    zip_workflow()
    pro_catalog()
