"""All S0.1 figures. One palette (IIUC navy and amber), one font (Inter), redrawn schematics only."""
import sys, textwrap
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle, Polygon

plt.rcParams["font.family"] = "Inter"
MONO = "DejaVu Sans Mono"
NAVY, AMBER, TEAL = "#14213D", "#E9A23B", "#1F7A8C"
INK, QUIET, LINE = "#1F2328", "#5F6670", "#9AA3AD"
BG, RED, GREEN = "#F4F6F9", "#C8463D", "#2E7D4F"
AMBER_L, TEAL_L, NAVY_L, RED_L, GREEN_L = "#FDF1DD", "#E3F1F3", "#E6E9F0", "#FBE7E5", "#E3F2E9"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "figures")
OUT.mkdir(parents=True, exist_ok=True)


def canvas(w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=220)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(h, 0)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=220, facecolor="white")
    plt.close(fig)


def box(ax, x, y, w, h, fc="white", ec=LINE, lw=1.0, r=6, ls="-", z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))


def t(ax, x, y, s, size=9, color=INK, weight="normal", ha="left", va="center", style="normal", family=None, z=5, ls=1.3, rot=0):
    ax.text(x, y, s, fontsize=size, color=color, fontweight=weight, ha=ha, va=va, fontstyle=style,
            family=family or plt.rcParams["font.family"], zorder=z, linespacing=ls, rotation=rot)


def wrap(s, n):
    return textwrap.fill(s, n)


def arrow(ax, p1, p2, color=LINE, lw=1.3, style="-|>", rad=0.0, ls="-", z=3):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=11, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", linestyle=ls, zorder=z,
                                 shrinkA=2, shrinkB=2))


def badge(ax, x, y, n, r=8.5):
    ax.add_patch(Circle((x, y), r, fc=AMBER, ec="white", lw=1.2, zorder=10))
    t(ax, x, y + 0.4, str(n), size=8, color="white", weight="bold", ha="center", z=11)


def legend(ax, x, y, items, col_w=315, row_h=19, cols=2, wrapn=48):
    for i, item in enumerate(items):
        cx, cy = x + (i % cols) * col_w, y + (i // cols) * row_h
        badge(ax, cx + 8, cy, i + 1, r=7.5)
        t(ax, cx + 22, cy, item, size=8.2, color=INK)


# ---------------------------------------------------------------- 2.1 series map
def fig_series_map():
    fig, ax = canvas(650, 185)
    seasons = [("S0", "Lab starter kit", "10 modules"), ("S1", "Foundations", "Weeks 1 to 9"),
               ("S2", "Classification", "Weeks 10 to 17"), ("S3", "Detection", "Weeks 18 to 25"),
               ("S4", "Segmentation", "Weeks 26 to 31"), ("S5", "Research and\ncapstone", "Weeks 32 to 44")]
    w, g, x0, y0, h = 98, 10.4, 5, 42, 92
    for i, (code, name, weeks) in enumerate(seasons):
        x = x0 + i * (w + g)
        here = i == 0
        box(ax, x, y0, w, h, fc=AMBER_L if here else NAVY_L, ec=AMBER if here else LINE, lw=1.8 if here else 1.0)
        t(ax, x + w / 2, y0 + 22, code, size=15, weight="bold", color=NAVY, ha="center")
        t(ax, x + w / 2, y0 + 52, name, size=8.4, weight="bold" if here else "normal", color=INK, ha="center")
        t(ax, x + w / 2, y0 + 78, weeks, size=7.6, color=QUIET, ha="center")
        if i < len(seasons) - 1:
            arrow(ax, (x + w + 1, y0 + h / 2), (x + w + g - 1, y0 + h / 2), color=LINE, lw=1.1)
    t(ax, x0, 18, "You are here: Season 0, module S0.1", size=9, weight="bold", color=AMBER)
    arrow(ax, (x0 + 60, 26), (x0 + 60, y0 - 2), color=AMBER, lw=1.6)
    for k in range(10):
        cx = x0 + 9 + k * 9
        ax.add_patch(Circle((cx, 158), 3.2, fc=AMBER if k == 0 else "white", ec=AMBER, lw=1, zorder=4))
    t(ax, x0 + 102, 158, "S0.1 is the first of ten starter modules", size=7.8, color=QUIET)
    save(fig, "fig-2-1-series-map")


# ---------------------------------------------------------------- 3.1 toolkit map
def fig_toolkit():
    fig, ax = canvas(650, 372)
    cols = [("Write", "where you type code and notes", 12),
            ("Run", "where a computer does the work", 224),
            ("Save and share", "where every version is kept", 436)]
    for name, sub, x in cols:
        box(ax, x, 10, 202, 42, fc=NAVY, ec=NAVY)
        t(ax, x + 12, 25, name, size=10.5, weight="bold", color="white")
        t(ax, x + 12, 41, sub, size=7.8, color="#C9D1DE")
    tools = [
        (12, 64, "Jupyter notebook", "Code, text and results together on one page.", "Kitchen: the recipe notebook"),
        (12, 168, "VS Code", "An editor for longer projects on your own computer.", "Kitchen: your home kitchen"),
        (224, 64, "Google Colab", "A free computer in the cloud, with a GPU when you ask.", "Kitchen: a borrowed kitchen with a big oven"),
        (224, 168, "Your laptop", "Runs code offline. Fine for small jobs.", "Kitchen: your own small stove"),
        (436, 64, "Git", "Saves snapshots of your folder.", "Kitchen: a photo diary of every version"),
        (436, 168, "GitHub", "Keeps your snapshots online and shares them.", "Kitchen: the shared cookbook"),
    ]
    for x, y, name, role, kitchen in tools:
        box(ax, x, y, 202, 92, fc="white", ec=LINE)
        t(ax, x + 12, y + 17, name, size=10.2, weight="bold", color=NAVY)
        t(ax, x + 12, y + 43, wrap(role, 34), size=8.3, color=INK)
        t(ax, x + 12, y + 77, wrap(kitchen, 36), size=7.7, color=TEAL, style="italic")
    arrow(ax, (214, 110), (224, 110), color=AMBER, lw=1.6)
    arrow(ax, (214, 214), (224, 214), color=AMBER, lw=1.6)
    arrow(ax, (426, 110), (436, 110), color=AMBER, lw=1.6)
    arrow(ax, (426, 214), (436, 214), color=AMBER, lw=1.6)
    arrow(ax, (537, 156), (537, 168), color=AMBER, lw=1.6)
    box(ax, 12, 274, 626, 52, fc=AMBER_L, ec=AMBER, lw=1.4)
    t(ax, 26, 293, "Python", size=10.5, weight="bold", color=NAVY)
    t(ax, 26, 312, "The language every tool above speaks. Season 0 teaches it from zero.", size=8.3, color=INK)
    t(ax, 624, 302, "Kitchen: the recipes are written in Python", size=7.7, color=TEAL, style="italic", ha="right")
    t(ax, 12, 350, "Arrows show the usual path: write, run, then save and share.", size=7.8, color=QUIET)
    save(fig, "fig-3-1-toolkit-map")


# ---------------------------------------------------------------- 4.1 Colab schematic
def fig_colab():
    fig, ax = canvas(650, 468)
    box(ax, 8, 8, 634, 372, fc="white", ec=LINE, lw=1.2, r=8)
    ax.add_patch(Rectangle((9, 9), 632, 58, fc=BG, ec="none", zorder=1))
    box(ax, 20, 18, 26, 26, fc=AMBER_L, ec=AMBER, r=5, z=2)
    t(ax, 33, 31.5, "nb", size=8, weight="bold", color=NAVY, ha="center")
    t(ax, 56, 26, "S0-01-toolkit.ipynb", size=10.5, weight="bold", color=NAVY)
    badge(ax, 212, 26, 1)
    menus = ["File", "Edit", "View", "Insert", "Runtime", "Tools", "Help"]
    mx = 56
    for m in menus:
        t(ax, mx, 52, m, size=8.6, color=INK, weight="bold" if m == "Runtime" else "normal")
        if m == "Runtime":
            ax.plot([mx, mx + 44], [59, 59], color=AMBER, lw=2, zorder=6)
            rx = mx
            mx += 22
        mx += len(m) * 6.4 + 16
    badge(ax, rx + 60, 52, 2)
    box(ax, 520, 20, 92, 26, fc=NAVY, ec=NAVY, r=5, z=2)
    t(ax, 566, 33, "Connect", size=8.6, color="white", weight="bold", ha="center")
    badge(ax, 626, 33, 4)
    ax.add_patch(Rectangle((9, 67), 38, 312, fc=BG, ec="none", zorder=1))
    for k, lab in enumerate(["Contents", "Search", "Snippets", "Files"]):
        yy = 86 + k * 38
        box(ax, 17, yy - 11, 22, 22, fc="white", ec=AMBER if lab == "Files" else LINE, lw=1.6 if lab == "Files" else 1, r=4, z=2)
        if lab == "Files":
            ax.add_patch(Polygon([[22, yy - 3], [27, yy - 3], [29, yy - 6], [34, yy - 6], [34, yy + 5], [22, yy + 5]],
                                 closed=True, fc=AMBER, ec="none", zorder=3))
    badge(ax, 56, 200, 3)
    box(ax, 72, 78, 60, 22, fc="white", ec=LINE, r=4, z=2)
    t(ax, 102, 89, "+ Code", size=8.2, color=INK, ha="center")
    box(ax, 140, 78, 56, 22, fc="white", ec=LINE, r=4, z=2)
    t(ax, 168, 89, "+ Text", size=8.2, color=INK, ha="center")
    badge(ax, 210, 89, 6)
    box(ax, 72, 112, 548, 54, fc="white", ec="#D7DCE2", r=5, z=2)
    t(ax, 88, 129, "About me", size=11, weight="bold", color=INK)
    t(ax, 88, 151, "I am Nusrat, a third-semester CSE student.", size=8.6, color=INK)
    box(ax, 72, 178, 548, 74, fc="#F7F8FA", ec="#D7DCE2", r=5, z=2)
    ax.add_patch(Circle((92, 197), 11, fc=NAVY, ec="none", zorder=4))
    ax.add_patch(Polygon([[88.5, 191], [88.5, 203], [98, 197]], closed=True, fc="white", ec="none", zorder=5))
    badge(ax, 92, 225, 5)
    code = ["# Code 5.1  Check your setup", "import sys, platform", 'print("Running in Colab:", IN_COLAB)']
    for k, line in enumerate(code):
        t(ax, 116, 193 + k * 17, line, size=8.2, family=MONO, color=TEAL if k == 0 else INK)
    t(ax, 116, 270, "Running in Colab: True", size=8.2, family=MONO, color=QUIET)
    t(ax, 72, 300, "Output appears under the cell after it runs.", size=7.8, color=QUIET, style="italic")
    legend(ax, 12, 400, ["File name: click it to rename the notebook",
                         "Menus: Runtime is where you restart and pick a GPU",
                         "Files panel: files in this session (temporary)",
                         "Connect: attaches a cloud computer to the notebook",
                         "Run button, or press Shift + Enter",
                         "Add a new code cell or text cell"])
    save(fig, "fig-4-1-colab-layout")


# ---------------------------------------------------------------- 4.2 notebook anatomy
def fig_anatomy():
    fig, ax = canvas(650, 318)
    box(ax, 150, 14, 330, 60, fc="white", ec=LINE, ls=(0, (3, 3)))
    t(ax, 166, 33, "About me", size=11, weight="bold")
    t(ax, 166, 56, "I am Nusrat, a third-semester CSE student.", size=8.4)
    t(ax, 14, 44, "Text cell\n(Markdown)", size=8.6, weight="bold", color=NAVY)
    arrow(ax, (92, 44), (148, 44))
    t(ax, 104, 107, "[3]:", size=9, family=MONO, color=AMBER, weight="bold")
    box(ax, 150, 92, 330, 54, fc="#F7F8FA", ec=LINE)
    t(ax, 164, 109, "x = 5", size=8.8, family=MONO)
    t(ax, 164, 129, 'print("x is", x)', size=8.8, family=MONO)
    t(ax, 14, 104, "Execution\ncount", size=8.6, weight="bold", color=NAVY)
    t(ax, 14, 133, "the 3rd run", size=7.6, color=QUIET)
    arrow(ax, (72, 107), (100, 107))
    t(ax, 164, 166, "x is 5", size=8.8, family=MONO, color=QUIET)
    ax.plot([150, 480], [152, 152], color="#E1E5EA", lw=0.8)
    t(ax, 504, 119, "Code cell", size=8.6, weight="bold", color=NAVY)
    t(ax, 504, 135, "Python for the kernel", size=7.6, color=QUIET)
    arrow(ax, (500, 119), (482, 119))
    t(ax, 14, 166, "Output", size=8.6, weight="bold", color=NAVY)
    t(ax, 14, 182, "what the code printed", size=7.6, color=QUIET)
    arrow(ax, (64, 166), (156, 166))
    box(ax, 150, 222, 330, 74, fc=NAVY, ec=NAVY)
    t(ax, 166, 242, "Kernel", size=10, weight="bold", color="white")
    t(ax, 166, 268, wrap("The Python program behind the page. It runs code cells and remembers names such as x.", 55),
      size=8.2, color="#DDE3EC")
    arrow(ax, (315, 148), (315, 220), color=AMBER, lw=1.5, style="<|-|>")
    t(ax, 322, 196, "sends code, gets output", size=7.6, color=QUIET)
    save(fig, "fig-4-2-notebook-anatomy")


# ---------------------------------------------------------------- 4.3 kernel order
def fig_kernel_order():
    fig, ax = canvas(650, 300)
    t(ax, 14, 16, "On the page", size=9.5, weight="bold", color=NAVY)
    cells = [("5.3a", "x = 5"), ("5.3b", "x = x + 1"), ("5.3c", "print(x)")]
    for k, (cid, code) in enumerate(cells):
        y = 34 + k * 50
        box(ax, 14, y, 170, 40, fc="#F7F8FA", ec=LINE)
        t(ax, 24, y + 20, cid, size=7.6, color=QUIET)
        t(ax, 62, y + 20, code, size=8.8, family=MONO)
    t(ax, 230, 16, "In the kernel: the order you ran them", size=9.5, weight="bold", color=NAVY)
    steps = [("5.3a", "x = 5"), ("5.3b", "x = 6"), ("5.3b", "x = 7"), ("5.3c", "prints 7")]
    for k, (cid, mem) in enumerate(steps):
        x = 230 + k * 104
        box(ax, x, 34, 86, 40, fc="#F7F8FA", ec=LINE)
        t(ax, x + 43, 48, f"run {k + 1}", size=7.4, color=QUIET, ha="center")
        t(ax, x + 43, 63, cid, size=8.8, family=MONO, ha="center")
        last = k == 3
        box(ax, x, 90, 86, 40, fc=AMBER_L if last else TEAL_L, ec=AMBER if last else TEAL, lw=1.4 if last else 1.0)
        t(ax, x + 43, 110, mem, size=9, family=MONO, ha="center", weight="bold" if last else "normal")
        arrow(ax, (x + 43, 74), (x + 43, 90), color=LINE, lw=1)
        if k < 3:
            arrow(ax, (x + 86, 54), (x + 104, 54))
    t(ax, 230, 146, "memory after each run", size=7.6, color=QUIET)
    box(ax, 14, 190, 622, 92, fc=AMBER_L, ec=AMBER, lw=1.2)
    t(ax, 30, 212, "Same page, different answer", size=10, weight="bold", color=NAVY)
    t(ax, 30, 248, wrap("Running 5.3b twice changed x, but nothing on the page shows that. Before you share or trust a "
                        "notebook, use Runtime > Restart session and run all. Then the run order and the page order are the same.", 100),
      size=8.4, color=INK)
    save(fig, "fig-4-3-kernel-order")


# ---------------------------------------------------------------- 4.4 CPU vs GPU
def fig_cpu_gpu():
    fig, ax = canvas(650, 250)
    box(ax, 12, 12, 300, 226, fc="white", ec=LINE)
    box(ax, 338, 12, 300, 226, fc="white", ec=LINE)
    t(ax, 28, 32, "CPU", size=11, weight="bold", color=NAVY)
    t(ax, 354, 32, "GPU", size=11, weight="bold", color=NAVY)
    for i in range(2):
        for j in range(2):
            box(ax, 90 + i * 74, 50 + j * 64, 64, 54, fc=NAVY_L, ec=NAVY, lw=1.2, r=5)
            t(ax, 122 + i * 74, 77 + j * 64, "core", size=8, color=NAVY, ha="center")
    for i in range(16):
        for j in range(8):
            ax.add_patch(Rectangle((372 + i * 15, 50 + j * 15), 11, 11, fc=TEAL_L, ec=TEAL, lw=0.7, zorder=2))
    t(ax, 28, 200, wrap("A few strong workers. Good at long jobs with many different steps.", 46), size=8.4, color=INK)
    t(ax, 354, 200, wrap("Many simple workers. Good at doing the same small sum on lots of numbers at once, such as the pixels of an image.", 46),
      size=8.4, color=INK)
    save(fig, "fig-4-4-cpu-gpu")


# ---------------------------------------------------------------- 4.5 Colab storage
def fig_storage():
    fig, ax = canvas(650, 290)
    box(ax, 12, 104, 120, 70, fc=BG, ec=LINE)
    t(ax, 72, 130, "Your browser", size=9, weight="bold", color=NAVY, ha="center")
    t(ax, 72, 152, "you type here", size=7.8, color=QUIET, ha="center")
    box(ax, 186, 22, 214, 246, fc=NAVY_L, ec=NAVY, lw=1.2)
    t(ax, 200, 44, "Colab session", size=9.5, weight="bold", color=NAVY)
    t(ax, 200, 62, "a temporary computer in the cloud", size=7.8, color=QUIET)
    box(ax, 200, 82, 186, 96, fc="white", ec=LINE)
    t(ax, 213, 100, "/content", size=8.8, family=MONO, weight="bold")
    t(ax, 213, 122, "my-first-project/", size=8.2, family=MONO)
    t(ax, 213, 140, "sample_data/", size=8.2, family=MONO)
    t(ax, 213, 158, "(your files)", size=7.6, color=QUIET)
    box(ax, 200, 196, 186, 56, fc=RED_L, ec=RED, lw=1.2)
    t(ax, 293, 214, "Deleted when the", size=8.6, weight="bold", color=RED, ha="center")
    t(ax, 293, 232, "session ends", size=8.6, weight="bold", color=RED, ha="center")
    box(ax, 490, 22, 148, 104, fc=GREEN_L, ec=GREEN, lw=1.2)
    t(ax, 502, 42, "Google Drive", size=9.5, weight="bold", color=NAVY)
    t(ax, 502, 66, "/content/drive/\nMyDrive", size=7.8, family=MONO)
    t(ax, 502, 106, "Kept", size=8.6, weight="bold", color=GREEN)
    box(ax, 490, 164, 148, 104, fc=GREEN_L, ec=GREEN, lw=1.2)
    t(ax, 502, 184, "GitHub", size=9.5, weight="bold", color=NAVY)
    t(ax, 502, 210, wrap("Kept, with every version and a message", 22), size=7.8, color=INK)
    t(ax, 502, 248, "Kept", size=8.6, weight="bold", color=GREEN)
    arrow(ax, (132, 132), (186, 132), style="<|-|>")
    t(ax, 159, 120, "runs", size=7.4, color=QUIET, ha="center")
    arrow(ax, (400, 96), (490, 96), color=GREEN, lw=1.5)
    t(ax, 445, 76, "mount Drive\n(Code 5.7)", size=7.2, color=QUIET, ha="center")
    arrow(ax, (400, 216), (490, 216), color=GREEN, lw=1.5)
    t(ax, 445, 238, "File > Save a\ncopy in GitHub", size=7.2, color=QUIET, ha="center")
    save(fig, "fig-4-5-colab-storage")


# ---------------------------------------------------------------- 4.6 paths
def fig_paths():
    fig, ax = canvas(650, 334)
    box(ax, 12, 12, 270, 238, fc="#F7F8FA", ec=LINE)
    tree = ["content/", "└── my-first-project/", "    ├── data/", "    │   ├── raw/", "    │   └── processed/",
            "    ├── notebooks/", "    │   └── S0-01-toolkit.ipynb", "    ├── results/", "    └── notes.md"]
    for k, line in enumerate(tree):
        hl = "notes.md" in line or "raw/" in line or "notebooks/" in line
        t(ax, 26, 34 + k * 24, line, size=8.6, family=MONO, color=NAVY if hl else INK, weight="bold" if hl else "normal")
    box(ax, 304, 12, 334, 102, fc="white", ec=NAVY, lw=1.2)
    t(ax, 318, 32, "Absolute path: starts from the top", size=8.8, weight="bold", color=NAVY)
    t(ax, 318, 58, "/content/my-first-project/notes.md", size=8.4, family=MONO)
    t(ax, 318, 88, "Works from anywhere, but only on this computer.", size=7.8, color=QUIET)
    box(ax, 304, 126, 334, 124, fc="white", ec=TEAL, lw=1.2)
    t(ax, 318, 146, "Relative path: starts from where you are", size=8.8, weight="bold", color=TEAL)
    t(ax, 318, 170, "From notebooks/, the raw folder is:", size=8, color=INK)
    t(ax, 318, 194, "../data/raw", size=8.6, family=MONO, weight="bold")
    t(ax, 318, 222, wrap(".. means \"go up one folder\". Relative paths keep working after you move the whole project.", 54),
      size=7.8, color=QUIET)
    box(ax, 12, 262, 626, 62, fc=AMBER_L, ec=AMBER)
    t(ax, 26, 277, "Name files so paths never break:", size=8.6, weight="bold", color=NAVY)
    t(ax, 260, 277, "good:  s0-01-toolkit.ipynb   2026-11-23-notes.md", size=8.2, family=MONO, color=GREEN)
    t(ax, 260, 303, "avoid: My Notebook (final) 2.ipynb", size=8.2, family=MONO, color=RED)
    save(fig, "fig-4-6-paths")


# ---------------------------------------------------------------- 4.7 terminal
def fig_terminal():
    fig, ax = canvas(650, 312)
    box(ax, 12, 12, 360, 288, fc=NAVY, ec=NAVY, r=8)
    for k, c in enumerate([RED, AMBER, GREEN]):
        ax.add_patch(Circle((28 + k * 14, 26), 4, fc=c, ec="none", zorder=4))
    lines = [("$ pwd", True), ("/content", False), ("$ ls", True), ("my-first-project  sample_data", False),
             ("$ cd my-first-project", True), ("$ ls", True), ("data  notebooks  notes.md  results", False),
             ("$ mkdir figures", True), ("$ ls", True), ("data  figures  notebooks  notes.md  results", False)]
    ys = {}
    for k, (line, cmd) in enumerate(lines):
        y = 54 + k * 24
        t(ax, 26, y, line, size=8.6, family=MONO, color=AMBER if cmd else "#DDE3EC", weight="bold" if cmd else "normal")
        ys[k] = y
    cards = [(0, "pwd", "print working directory: where am I?"), (2, "ls", "list what is in this folder"),
             (4, "cd", "change directory: move into a folder. cd .. moves up one"), (7, "mkdir", "make a new folder")]
    for k, cmd, meaning in cards:
        y = ys[k]
        box(ax, 392, y - 15, 246, 32 if len(meaning) < 40 else 44, fc="white", ec=LINE)
        t(ax, 404, y + 1, cmd, size=8.8, family=MONO, weight="bold", color=NAVY)
        t(ax, 452, y + (1 if len(meaning) < 40 else 7), wrap(meaning, 30), size=7.8, color=INK)
        arrow(ax, (372, y), (392, y), color=AMBER, lw=1.2)
    save(fig, "fig-4-7-terminal")


# ---------------------------------------------------------------- 4.8 VS Code
def fig_vscode():
    fig, ax = canvas(650, 450)
    box(ax, 8, 8, 634, 360, fc="white", ec=LINE, lw=1.2, r=8)
    ax.add_patch(Rectangle((9, 9), 36, 336, fc=NAVY, ec="none", zorder=1))
    for k in range(4):
        box(ax, 17, 26 + k * 40, 20, 20, fc="none", ec="#AFC0D8", r=4, z=2)
    badge(ax, 27, 196, 1)
    ax.add_patch(Rectangle((45, 9), 150, 336, fc=BG, ec="none", zorder=1))
    t(ax, 56, 26, "EXPLORER", size=7.6, weight="bold", color=QUIET)
    for k, (item, ind) in enumerate([("my-first-project", 0), ("data", 1), ("notebooks", 1), ("S0-01-toolkit.ipynb", 2),
                                     ("results", 1), ("notes.md", 1)]):
        t(ax, 58 + ind * 12, 50 + k * 20, item, size=8, color=NAVY if ind == 2 else INK, weight="bold" if ind == 2 else "normal")
    badge(ax, 180, 26, 2)
    box(ax, 205, 16, 150, 22, fc="white", ec=AMBER, r=3, z=2)
    t(ax, 214, 27, "S0-01-toolkit.ipynb", size=7.8, color=INK)
    for k, line in enumerate(["# Code 5.5  Make a project folder", "from pathlib import Path", "",
                              'project = Path("my-first-project")', 'notes = project / "notes.md"']):
        t(ax, 214, 58 + k * 18, line, size=8.2, family=MONO, color=TEAL if k == 0 else INK)
    badge(ax, 620, 58, 3)
    ax.plot([195, 641], [222, 222], color=LINE, lw=1)
    t(ax, 210, 238, "TERMINAL", size=7.6, weight="bold", color=QUIET)
    for k, line in enumerate(["$ git status --short", "?? notes.md", "$ python --version"]):
        t(ax, 210, 260 + k * 18, line, size=8.2, family=MONO, color=INK if k != 1 else RED)
    badge(ax, 620, 238, 4)
    ax.add_patch(Rectangle((9, 345), 632, 22, fc=TEAL, ec="none", zorder=1))
    t(ax, 56, 356, "main", size=7.8, color="white", weight="bold")
    t(ax, 470, 356, "Python 3.12 (.venv)", size=7.8, color="white")
    badge(ax, 620, 356, 5)
    legend(ax, 12, 392, ["Activity bar: explorer, search, Git and extensions",
                         "Explorer: the files in the folder you opened",
                         "Editor: notebooks and .py files open as tabs",
                         "Terminal: type commands without leaving VS Code",
                         "Status bar: your Git branch and Python version"])
    save(fig, "fig-4-8-vscode-layout")


# ---------------------------------------------------------------- 4.9 snapshots
def fig_snapshots():
    fig, ax = canvas(650, 300)
    t(ax, 14, 18, "Without Git", size=9.5, weight="bold", color=RED)
    for k, name in enumerate(["notes_final.md", "notes_final2.md", "notes_REAL_final.md"]):
        x = 14 + k * 150
        box(ax, x, 34, 136, 46, fc=RED_L, ec=RED, lw=1)
        t(ax, x + 68, 57, name, size=8, family=MONO, ha="center")
    t(ax, 474, 50, "Which one is right?", size=8.6, weight="bold", color=RED)
    t(ax, 474, 68, "What changed, and why?", size=8.2, color=RED)
    ax.plot([14, 636], [104, 104], color="#E1E5EA", lw=1)
    t(ax, 14, 128, "With Git", size=9.5, weight="bold", color=GREEN)
    xs = [70, 280, 490]
    ax.plot([xs[0], xs[-1]], [170, 170], color=NAVY, lw=2, zorder=2)
    msgs = ["Add project notes", "Add a line about Git", "Keep the empty data folder"]
    for k, (x, m) in enumerate(zip(xs, msgs)):
        ax.add_patch(Circle((x, 170), 12, fc=AMBER if k == 2 else "white", ec=NAVY, lw=2, zorder=4))
        t(ax, x, 170.5, str(k + 1), size=8, weight="bold", color=NAVY, ha="center", z=6)
        t(ax, x, 200, f"commit {k + 1}", size=8.2, weight="bold", color=NAVY, ha="center")
        t(ax, x, 218, m, size=8, color=INK, ha="center")
    box(ax, 512, 140, 50, 18, fc=NAVY, ec=NAVY, r=4)
    t(ax, 537, 149, "HEAD", size=7.4, color="white", weight="bold", ha="center")
    t(ax, 568, 149, "you are here", size=7.4, color=QUIET)
    box(ax, 14, 244, 622, 44, fc=GREEN_L, ec=GREEN)
    t(ax, 28, 266, "One file, notes.md. Every version is kept, each with a message, and you can go back to any of them.",
      size=8.4, color=INK)
    save(fig, "fig-4-9-git-snapshots")


# ---------------------------------------------------------------- 4.10 three areas
def fig_three_areas():
    fig, ax = canvas(650, 250)
    areas = [(14, "Working folder", "the files you edit", AMBER_L, AMBER, "notes.md (changed)"),
             (246, "Staging area", "what goes into the\nnext snapshot", TEAL_L, TEAL, "notes.md (ready)"),
             (478, "Repository", "every snapshot so far", NAVY_L, NAVY, "commit 1, commit 2")]
    for x, name, sub, fc, ec, eg in areas:
        box(ax, x, 26, 158, 124, fc=fc, ec=ec, lw=1.4)
        t(ax, x + 12, 46, name, size=10, weight="bold", color=NAVY)
        t(ax, x + 12, 72, sub, size=7.9, color=QUIET)
        box(ax, x + 10, 98, 138, 34, fc="white", ec=LINE, r=4)
        t(ax, x + 79, 115, eg, size=7.6, family=MONO, ha="center")
    for x1, label in [(172, "git add"), (404, "git commit")]:
        arrow(ax, (x1 + 2, 104), (x1 + 72, 104), color=NAVY, lw=1.8)
        t(ax, x1 + 37, 88, label, size=8.2, family=MONO, weight="bold", ha="center", color=NAVY)
    box(ax, 14, 170, 622, 66, fc="white", ec=LINE)
    t(ax, 28, 190, "git status", size=8.6, family=MONO, weight="bold", color=NAVY)
    t(ax, 118, 190, "shows what is in the working folder and the staging area.", size=8.3)
    t(ax, 28, 216, "git log", size=8.6, family=MONO, weight="bold", color=NAVY)
    t(ax, 118, 216, "shows the history inside the repository: one line per commit.", size=8.3)
    save(fig, "fig-4-10-git-three-areas")


# ---------------------------------------------------------------- 4.11 local and remote
def fig_remote():
    fig, ax = canvas(650, 300)
    box(ax, 14, 20, 210, 150, fc=NAVY_L, ec=NAVY, lw=1.3)
    t(ax, 28, 42, "Your computer", size=10, weight="bold", color=NAVY)
    t(ax, 28, 62, "local repository", size=8, color=QUIET)
    t(ax, 28, 92, "my-first-project/", size=8.4, family=MONO)
    t(ax, 28, 112, "    .git/  (the history)", size=8.2, family=MONO, color=QUIET)
    t(ax, 28, 140, "You work here.", size=8, color=INK)
    box(ax, 426, 20, 210, 150, fc=GREEN_L, ec=GREEN, lw=1.3)
    t(ax, 440, 42, "GitHub", size=10, weight="bold", color=NAVY)
    t(ax, 440, 62, "remote repository", size=8, color=QUIET)
    t(ax, 440, 92, "github.com/<you>/", size=8.2, family=MONO)
    t(ax, 440, 110, "cv-from-zero-notebooks", size=8.2, family=MONO)
    t(ax, 440, 140, "Kept safe, shareable.", size=8, color=INK)
    arrow(ax, (226, 50), (424, 50), color=NAVY, lw=1.8)
    t(ax, 325, 38, "git push: send your new commits", size=8.2, ha="center", weight="bold", color=NAVY)
    arrow(ax, (424, 96), (226, 96), color=TEAL, lw=1.8)
    t(ax, 325, 84, "git pull: get new commits", size=8.2, ha="center", weight="bold", color=TEAL)
    arrow(ax, (424, 142), (226, 142), color=QUIET, lw=1.5, ls=(0, (4, 3)))
    t(ax, 325, 130, "git clone: copy it all, the first time", size=8.2, ha="center", color=QUIET)
    box(ax, 236, 214, 180, 62, fc=AMBER_L, ec=AMBER, lw=1.2)
    t(ax, 250, 234, "Colab notebook", size=9.5, weight="bold", color=NAVY)
    t(ax, 250, 256, "no terminal needed", size=7.8, color=QUIET)
    arrow(ax, (416, 238), (530, 172), color=AMBER, lw=1.6, rad=0.2)
    t(ax, 470, 230, "File > Save a copy\nin GitHub", size=7.8, color=INK)
    save(fig, "fig-4-11-local-remote")


# ---------------------------------------------------------------- 4.12 GitHub page
def fig_github():
    fig, ax = canvas(650, 470)
    box(ax, 8, 8, 634, 370, fc="white", ec=LINE, lw=1.2, r=8)
    t(ax, 26, 34, "nusrat / cv-from-zero-notebooks", size=11, weight="bold", color=NAVY)
    box(ax, 290, 24, 48, 18, fc="white", ec=LINE, r=9, z=2)
    t(ax, 314, 33, "Public", size=7.4, color=QUIET, ha="center")
    badge(ax, 354, 33, 1)
    for k, tab in enumerate(["Code", "Issues", "Pull requests", "Actions"]):
        t(ax, 26 + [0, 52, 112, 208][k], 62, tab, size=8.4, color=INK, weight="bold" if k == 0 else "normal")
    ax.plot([26, 54], [72, 72], color=AMBER, lw=2.2)
    ax.plot([9, 641], [78, 78], color="#E1E5EA", lw=1)
    box(ax, 26, 92, 58, 22, fc=BG, ec=LINE, r=4, z=2)
    t(ax, 55, 103, "main", size=8, ha="center")
    t(ax, 100, 103, "3 commits", size=8.2, color=NAVY, weight="bold")
    badge(ax, 184, 103, 3)
    box(ax, 548, 92, 74, 22, fc=NAVY, ec=NAVY, r=4, z=2)
    t(ax, 578, 103, "Code", size=8.2, color="white", weight="bold", ha="center")
    ax.add_patch(Polygon([[603, 100], [611, 100], [607, 106]], closed=True, fc="white", ec="none", zorder=4))
    badge(ax, 534, 103, 2)
    rows = [("data/", "Keep the empty data folder"), ("notebooks/", "Add S0.1 notebook"),
            ("README.md", "Add README"), ("notes.md", "Add a line about Git")]
    box(ax, 26, 124, 596, 4 * 28, fc="white", ec="#D7DCE2", r=4)
    for k, (f, m) in enumerate(rows):
        y = 138 + k * 28
        t(ax, 40, y, f, size=8.4, color=NAVY if f.endswith("/") else INK, weight="bold" if f.endswith("/") else "normal")
        t(ax, 200, y, m, size=8.2, color=QUIET)
        if k < 3:
            ax.plot([26, 622], [y + 14, y + 14], color="#E9ECEF", lw=0.8)
    badge(ax, 608, 138, 4)
    box(ax, 26, 250, 596, 112, fc="white", ec="#D7DCE2", r=4)
    t(ax, 40, 266, "README.md", size=8, color=QUIET)
    ax.plot([26, 622], [278, 278], color="#E9ECEF", lw=0.8)
    t(ax, 40, 300, "cv-from-zero-notebooks", size=11, weight="bold")
    t(ax, 40, 326, "My notebooks for Computer Vision from Zero, one folder per module.", size=8.4)
    badge(ax, 608, 266, 5)
    legend(ax, 12, 396, ["Owner, repository name and visibility",
                         "Code button: the address you use to clone",
                         "Commits: the full history of snapshots",
                         "Files, each with its latest commit message",
                         "README.md: shown as the front page"])
    save(fig, "fig-4-12-github-page")


# ---------------------------------------------------------------- 4.13 traceback
def fig_traceback():
    fig, ax = canvas(650, 270)
    box(ax, 46, 12, 420, 230, fc="#F7F8FA", ec=LINE)
    lines = ["Traceback (most recent call last):",
             '  File "...", line 8, in <module>',
             '    print(average([78, 85, "90"]))',
             "          ~~~~~~~^^^^^^^^^^^^^^^^",
             '  File "...", line 5, in average',
             "    return sum(marks) / len(marks)",
             "           ~~~^^^^^^^",
             "TypeError: unsupported operand type(s)",
             "           for +: 'int' and 'str'"]
    for k, line in enumerate(lines):
        y = 34 + k * 23
        if k >= 7:
            ax.add_patch(Rectangle((50, y - 11), 412, 23, fc=RED_L, ec="none", zorder=2))
        t(ax, 58, y, line, size=8.2, family=MONO, color=RED if k >= 7 else (QUIET if k in (3, 6) else INK),
          weight="bold" if k == 7 else "normal")
    arrow(ax, (30, 226), (30, 30), color=AMBER, lw=2.2)
    t(ax, 16, 128, "read upwards", size=7.8, color=AMBER, weight="bold", ha="center", rot=90)
    notes = [(195, "Start here: the error type and the message"), (126, "Where it broke: line 5, inside average()"),
             (57, "How it got there: your cell called average() on line 8")]
    for k, (y, msg) in enumerate(notes):
        badge(ax, 486, y, k + 1)
        t(ax, 500, y, wrap(msg, 24), size=8, color=INK)
    save(fig, "fig-4-13-traceback")


# ---------------------------------------------------------------- 4.14 good question
def fig_question():
    fig, ax = canvas(650, 330)
    items = [("What I am trying to do", "One sentence about the goal, not the code."),
             ("What I ran", "The shortest code that still shows the problem, as text."),
             ("What I expected", "The result you hoped to see."),
             ("What happened", "The last line of the error, copied exactly."),
             ("What I already tried", "Searches, fixes and what each one changed."),
             ("My environment", "Paste the output of Code 5.10.")]
    for k, (head, tip) in enumerate(items):
        x, y = 14 + (k % 2) * 316, 14 + (k // 2) * 76
        box(ax, x, y, 306, 66, fc="white", ec=LINE)
        badge(ax, x + 18, y + 20, k + 1)
        t(ax, x + 34, y + 20, head, size=9.2, weight="bold", color=NAVY)
        t(ax, x + 34, y + 44, wrap(tip, 44), size=8, color=INK)
    box(ax, 14, 246, 622, 72, fc=AMBER_L, ec=AMBER)
    t(ax, 28, 264, "Before you post", size=9, weight="bold", color=NAVY)
    t(ax, 28, 292, wrap("Search the exact error message first. Paste code as text, not a photo of the screen. "
                        "Remove passwords, tokens and private data.", 110), size=8.2, color=INK)
    save(fig, "fig-4-14-good-question")


# ---------------------------------------------------------------- 4.15 workflow loop
def fig_loop():
    import math
    fig, ax = canvas(650, 330)
    cx, cy, R = 325, 165, 118
    steps = ["Open the notebook\n(Colab or VS Code)", "Run it and\nchange it", "Restart session\nand run all",
             "Commit with a\nclear message", "Push or save\nto GitHub"]
    pts = []
    for k in range(5):
        a = math.radians(-90 + k * 72)
        pts.append((cx + R * 1.55 * math.cos(a), cy + R * math.sin(a)))
    for k in range(5):
        p1, p2 = pts[k], pts[(k + 1) % 5]
        arrow(ax, (p1[0] + (p2[0] - p1[0]) * 0.33, p1[1] + (p2[1] - p1[1]) * 0.33),
              (p1[0] + (p2[0] - p1[0]) * 0.67, p1[1] + (p2[1] - p1[1]) * 0.67), color=AMBER, lw=1.8, rad=-0.15)
    for k, ((x, y), s) in enumerate(zip(pts, steps)):
        box(ax, x - 72, y - 24, 144, 48, fc=NAVY_L if k != 2 else AMBER_L, ec=NAVY if k != 2 else AMBER, lw=1.2)
        badge(ax, x - 72, y - 24, k + 1)
        t(ax, x, y, s, size=8.3, ha="center", color=INK)
    t(ax, cx, cy - 6, "Every module,", size=9.5, weight="bold", color=NAVY, ha="center")
    t(ax, cx, cy + 12, "every week", size=9.5, weight="bold", color=NAVY, ha="center")
    save(fig, "fig-4-15-workflow-loop")


# ---------------------------------------------------------------- 6.1 notebook study
def fig_pimentel():
    fig, ax = canvas(650, 200)
    rows = [("Notebook runs attempted", 100, "863,878 runs", NAVY_L, NAVY),
            ("Ran without errors", 24.11, "about 24%", TEAL_L, TEAL),
            ("Gave the same results", 4.03, "about 4%", AMBER_L, AMBER)]
    x0, wmax = 190, 330
    for k, (lab, pct, txt, fc, ec) in enumerate(rows):
        y = 26 + k * 48
        t(ax, 14, y + 15, lab, size=8.8, weight="bold", color=NAVY)
        ax.add_patch(Rectangle((x0, y), wmax * pct / 100, 30, fc=fc, ec=ec, lw=1.2, zorder=2))
        t(ax, x0 + wmax * pct / 100 + 10, y + 15, txt, size=8.6, color=INK, weight="bold")
    t(ax, 14, 182, "Data: Pimentel et al., MSR 2019, GitHub notebooks they tried to rerun. Bars drawn to scale.",
      size=7.6, color=QUIET)
    save(fig, "fig-6-1-notebook-study")


if __name__ == "__main__":
    for f in [fig_series_map, fig_toolkit, fig_colab, fig_anatomy, fig_kernel_order, fig_cpu_gpu, fig_storage,
              fig_paths, fig_terminal, fig_vscode, fig_snapshots, fig_three_areas, fig_remote, fig_github,
              fig_traceback, fig_question, fig_loop, fig_pimentel]:
        f()
    print("figures:", len(list(OUT.glob("*.png"))))
