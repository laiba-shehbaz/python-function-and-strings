"""Generate every README figure from real project data.

Usage:  python docs/generate_assets.py
Reads  docs/test_inventory.json  (test counts per module/category) and
       docs/test_results.json    (one record per executed test item).
Writes PNG files to docs/images/.   Requires: matplotlib
"""
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

DOCS = Path(__file__).resolve().parent
OUT = DOCS / "images"
OUT.mkdir(exist_ok=True)
INV = json.loads((DOCS / "test_inventory.json").read_text())
RES = json.loads((DOCS / "test_results.json").read_text())

NAVY, TEAL, GOLD, RED, GREY, LIGHT = "#0B1F3A", "#14B8A6", "#F59E0B", "#EF4444", "#64748B", "#F1F5F9"
GREEN = "#22C55E"
plt.rcParams["font.family"] = "DejaVu Sans"


def box(ax, x, y, w, h, text, fc=LIGHT, ec=NAVY, tc=NAVY, fs=10, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fc, ec=ec, lw=1.6))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", linespacing=1.35)


def arrow(ax, p, q, color=NAVY, text=None, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=14, color=color, lw=1.6,
                                 connectionstyle=f"arc3,rad={rad}"))
    if text:
        ax.text((p[0] + q[0]) / 2 + 0.05, (p[1] + q[1]) / 2 + 0.08, text, fontsize=9, color=color)


def blank(w, h, bg="white"):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.patch.set_facecolor(bg)
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    return fig, ax


# 1 ---------------------------------------------------------------- banner
def banner():
    fig, ax = blank(16, 4, NAVY)
    for i in range(24):  # subtle diagonal stripes
        ax.add_patch(Polygon([[i - 4, 0], [i - 3.6, 0], [i - 1.6, 4], [i - 2, 4]], fc="#12305A", alpha=0.55, lw=0))
    ax.text(0.7, 2.75, "Python Functions & Strings", fontsize=40, fontweight="bold", color="white")
    ax.text(0.7, 1.95, "Functions  •  Strings  •  Lists  •  Tuples  —  refactored, tested, documented",
            fontsize=17, color=TEAL)
    ax.text(0.7, 1.25, "PSEB DEPLOY: Python, Django & AI Bootcamp   |   Week 2 – Class 1", fontsize=13, color="#CBD5E1")
    t = INV["_totals"]
    for k, (label, val, col) in enumerate([("test cases", t["tests"], TEAL), ("test functions", t["functions"], GREEN),
                                           ("modules", 3, GOLD)]):
        x = 0.7 + k * 3.0
        box(ax, x, 0.25, 2.7, 0.7, f"{val}  {label}", fc="#0F2B50", ec=col, tc="white", fs=14, bold=True)
    ax.text(15.2, 2.2, "def\nf(x):\n  return", fontsize=22, color=GOLD, family="DejaVu Sans Mono",
            ha="right", va="center", alpha=0.9)
    fig.savefig(OUT / "banner.png", dpi=150, bbox_inches="tight", pad_inches=0, facecolor=NAVY)
    plt.close(fig)


# 2 ---------------------------------------------------------- architecture
def architecture():
    fig, ax = blank(12, 6.6)
    ax.text(6, 6.25, "Project architecture: source ➜ tests ➜ evidence", ha="center", fontsize=15,
            fontweight="bold", color=NAVY)
    src = [("01_functions_fundamentals.py", "functions, scope,\n*args, **kwargs"),
           ("02_strings_lists_tuples.py", "cleaning, split/join,\ncomprehensions"),
           ("03_practice_challenges.py", "19 README challenges\n(F1-F5, S1-S5, L1-L4, T1-T5)")]
    tst = ["test_functions_fundamentals.py", "test_strings_lists_tuples.py", "test_practice_challenges.py"]
    for i, ((name, sub), t) in enumerate(zip(src, tst)):
        y = 4.4 - i * 1.7
        box(ax, 0.3, y, 4.2, 1.15, f"{name}\n{sub}", fc="#E0F2FE", fs=9.5)
        box(ax, 5.5, y, 3.0, 1.15, f"tests/\n{t}", fc="#DCFCE7", ec="#166534", tc="#14532D", fs=8.5)
        arrow(ax, (4.5, y + 0.57), (5.5, y + 0.57), text="import")
        arrow(ax, (8.5, y + 0.57), (9.4, 2.9), color="#166534", rad=-0.1 * (1 - i))
    box(ax, 9.4, 2.3, 2.3, 1.2, "pytest -v\n297 test items", fc=NAVY, tc="white", fs=11, bold=True)
    box(ax, 9.4, 0.5, 2.3, 1.1, "tests/helpers.py\nload_module()", fc="#FEF3C7", ec="#92400E", tc="#78350F", fs=9)
    arrow(ax, (10.55, 1.6), (10.55, 2.3), color="#92400E")
    fig.savefig(OUT / "architecture.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 3 ------------------------------------------------------ print vs return
def print_vs_return():
    fig, ax = blank(12, 5.2)
    ax.text(6, 4.85, "print()  vs  return", ha="center", fontsize=16, fontweight="bold", color=NAVY)
    box(ax, 0.4, 3.0, 3.0, 1.2, "caller code", fc=LIGHT, bold=True)
    box(ax, 4.5, 3.0, 3.0, 1.2, "calculate_percentage\n(950)", fc="#E0F2FE")
    box(ax, 8.6, 3.0, 3.0, 1.2, "86.36\n(a value)", fc="#DCFCE7", ec="#166534", tc="#14532D", bold=True)
    arrow(ax, (3.4, 3.6), (4.5, 3.6)); arrow(ax, (7.5, 3.6), (8.6, 3.6), color="#166534", text="return")
    arrow(ax, (10.1, 2.95), (3.0, 2.45), color="#166534")
    ax.text(6.4, 2.82, "value is stored in result", fontsize=9, color="#166534", rotation=-4)
    box(ax, 0.4, 1.2, 5.2, 1.2, "result = calculate_percentage(950)\nget_grade(result)  ➜ 'A-1'   ✔ reusable, testable",
        fc="#F0FDF4", ec="#166534", tc="#14532D", fs=9.5)
    box(ax, 6.4, 1.2, 5.2, 1.2, "print(86.36)\nscreen shows 86.36  — value is gone\nfunction returns None ✘ not testable by assert",
        fc="#FEF2F2", ec=RED, tc="#7F1D1D", fs=9.5)
    ax.text(3.0, 0.7, "return → use in logic & tests", ha="center", fontsize=10, color="#166534", fontweight="bold")
    ax.text(9.0, 0.7, "print → display for humans", ha="center", fontsize=10, color=RED, fontweight="bold")
    fig.savefig(OUT / "print_vs_return.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 4 ------------------------------------------------ phone-validation flow
def phone_flow():
    fig, ax = blank(12, 8.4)
    ax.text(6, 8.05, "Flowchart: clean_phone_number / format_pk_phone", ha="center", fontsize=15,
            fontweight="bold", color=NAVY)

    def diamond(x, y, text):
        ax.add_patch(Polygon([[x, y + 0.55], [x + 1.55, y], [x, y - 0.55], [x - 1.55, y]], fc="#FEF3C7", ec="#92400E", lw=1.6))
        ax.text(x, y, text, ha="center", va="center", fontsize=8.5, color="#78350F")

    box(ax, 4.2, 7.0, 3.6, 0.65, "raw text (e.g. '0300-1234567')", fc="#E0F2FE", fs=9.5)
    box(ax, 4.2, 6.0, 3.6, 0.65, "keep digits only", fs=9.5)
    arrow(ax, (6, 7.0), (6, 6.65))
    diamond(6, 5.1, "starts with '0092'?")
    arrow(ax, (6, 6.0), (6, 5.65))
    box(ax, 8.6, 4.85, 2.6, 0.5, "drop first 2 digits", fs=9)
    arrow(ax, (7.55, 5.1), (8.6, 5.1), text="yes")
    arrow(ax, (9.9, 4.85), (6.75, 3.95), rad=-0.2)
    diamond(6, 3.55, "'92' + 12 digits?")
    arrow(ax, (6, 4.55), (6, 4.1), text="no")
    box(ax, 8.6, 3.3, 2.6, 0.5, "local = digits[2:]", fs=9)
    arrow(ax, (7.55, 3.55), (8.6, 3.55), text="yes")
    diamond(2.6, 3.55, "'03' + 11 digits?")
    arrow(ax, (4.45, 3.55), (4.15, 3.55), text="")
    ax.annotate("", xy=(4.15, 3.55), xytext=(4.45, 3.55))
    box(ax, 1.0, 2.1, 3.2, 0.5, "local = digits[1:]", fs=9)
    arrow(ax, (2.6, 3.0), (2.6, 2.6), text="yes")
    box(ax, 0.2, 5.0, 2.7, 0.8, "ValueError\n'valid Pakistani number'", fc="#FEF2F2", ec=RED, tc="#7F1D1D", fs=8.5)
    arrow(ax, (1.05, 3.55), (0.9, 5.0), color=RED, text="no", rad=-0.05)
    diamond(6, 1.5, "len(local)==10 and\nstarts with '3'?")
    arrow(ax, (9.9, 3.3), (7.0, 1.9), rad=0.15)
    arrow(ax, (4.2, 2.1), (4.8, 1.7))
    box(ax, 8.9, 0.7, 2.8, 0.9, "ValueError", fc="#FEF2F2", ec=RED, tc="#7F1D1D", fs=9.5)
    arrow(ax, (7.55, 1.5), (8.9, 1.15), color=RED, text="no")
    box(ax, 3.7, -0.3, 4.6, 0.7, "return '+92 300 1234567'", fc="#DCFCE7", ec="#166534", tc="#14532D", fs=10, bold=True)
    arrow(ax, (6, 0.95), (6, 0.4), color="#166534", text="yes")
    fig.savefig(OUT / "phone_flowchart.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 5 ------------------------------------------------------ test distribution
def test_distribution():
    mods = ["test_functions_fundamentals.py", "test_strings_lists_tuples.py", "test_practice_challenges.py"]
    cats = [("normal", GREEN), ("boundary", GOLD), ("invalid", RED), ("behaviour", GREY)]
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.6, 1]})
    ax = axes[0]
    bottoms = [0] * 3
    for cat, col in cats:
        vals = [INV[m].get(cat, 0) for m in mods]
        bars = ax.bar([m.replace("test_", "").replace(".py", "").replace("_", "\n") for m in mods], vals,
                      bottom=bottoms, color=col, label=cat, edgecolor="white")
        for b, v, bt in zip(bars, vals, bottoms):
            if v >= 6:
                ax.text(b.get_x() + b.get_width() / 2, bt + v / 2, str(v), ha="center", va="center",
                        color="white", fontweight="bold", fontsize=10)
        bottoms = [a + b for a, b in zip(bottoms, vals)]
    for i, t in enumerate(bottoms):
        ax.text(i, t + 3, f"{t} tests", ha="center", fontweight="bold", color=NAVY)
    ax.set_title("Test items per module and category", fontweight="bold", color=NAVY)
    ax.set_ylabel("pytest items (parametrized cases counted)")
    ax.legend(title="category", frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    totals = {c: sum(INV[m].get(c, 0) for m in mods) for c, _ in cats}
    axes[1].pie(totals.values(), labels=[f"{k}\n{v}" for k, v in totals.items()], colors=[c for _, c in cats],
                startangle=90, wedgeprops=dict(width=0.42, edgecolor="white"), textprops=dict(fontsize=10))
    axes[1].set_title(f"Overall: {INV['_totals']['tests']} items", fontweight="bold", color=NAVY)
    fig.tight_layout()
    fig.savefig(OUT / "test_distribution.png", dpi=150, facecolor="white")
    plt.close(fig)


# 6 ------------------------------------------------ challenge coverage matrix
CHALLENGES = [  # (label, regex on test function names for each category)
    ("F1 rectangle_area", "rectangle_area"), ("F2 percentage_out_of_1100", "percentage_out_of_1100"),
    ("F3 shopping_bill_with_discount", "shopping_bill_with_discount"), ("F4 summarize_expenses (*args)", "summarize_expenses"),
    ("F5 build_student_profile (**kwargs)", "build_student_profile"), ("S1 clean_full_name", "clean_full_name"),
    ("S2 to_lowercase_email", "to_lowercase_email"), ("S3 first_n_characters", "first_n_characters"),
    ("S4 reverse_text", "reverse_text"), ("S5 format_pk_phone", "format_pk_phone"),
    ("L1 create_student_list", "create_student_list"),
    ("L2 add / update / remove", "(add_update_remove|list_operations)"),
    ("L3 calculate_average", r"practice.*calculate_average"), ("L4 marks_at_least", "marks_at_least"),
    ("T1 create_student_tuple", "create_student_tuple"), ("T2 get_tuple_value", "get_tuple_value"),
    ("T3 unpack_student", "unpack_student"), ("T4 try_modify_tuple", "try_modify_tuple"),
    ("T5 add_student_record", "add_student_record"),
]


def coverage():
    names = sorted({(r["file"], r["test"]) for r in RES if r["file"] == "test_practice_challenges.py"})  # unique functions
    cats = ["normal", "boundary", "invalid"]
    grid = []
    for label, pat in CHALLENGES:
        pat = pat.replace("practice.*", "")
        row = []
        for c in cats:
            row.append(sum(bool(re.search(pat, t)) and bool(re.search(rf"_{c}(_|$)", t)) for _, t in names))
        grid.append(row)
    fig, ax = plt.subplots(figsize=(9, 8))
    ax.imshow([[1 if v else 0 for v in row] for row in grid], cmap=matplotlib.colors.ListedColormap(["#FEE2E2", "#BBF7D0"]), vmin=0, vmax=1, aspect="auto")
    for i, row in enumerate(grid):
        for j, v in enumerate(row):
            ax.text(j, i, f"✔ {v}" if v else "✘", ha="center", va="center", fontsize=10,
                    color="#14532D" if v else "#7F1D1D", fontweight="bold")
    ax.set_xticks(range(3)); ax.set_xticklabels(["normal", "boundary", "invalid"], fontsize=11, fontweight="bold")
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(CHALLENGES))); ax.set_yticklabels([c[0] for c in CHALLENGES], fontsize=9.5)
    ax.set_title("Challenge × test-category coverage (number of test functions)", fontweight="bold", color=NAVY, pad=30)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([x - .5 for x in range(1, 3)], minor=True); ax.set_yticks([y - .5 for y in range(1, len(CHALLENGES))], minor=True)
    ax.grid(which="minor", color="white", lw=2); ax.tick_params(which="both", length=0)
    fig.tight_layout()
    fig.savefig(OUT / "challenge_coverage.png", dpi=150, facecolor="white")
    plt.close(fig)
    return grid


# 7 ----------------------------------------------------------- workflow
def workflow():
    fig, ax = blank(13, 3.2)
    steps = [("1  Move logic\ninto functions", "#E0F2FE"), ("2  Create\ntest_*.py", "#EDE9FE"),
             ("3  Normal +\nboundary +\ninvalid", "#FEF3C7"), ("4  pytest -v\nall green", "#DCFCE7"),
             ("5  Push to\nGitHub", "#FCE7F3")]
    for i, (t, c) in enumerate(steps):
        x = 0.3 + i * 2.55
        box(ax, x, 0.8, 2.05, 1.6, t, fc=c, fs=11, bold=True)
        if i < len(steps) - 1:
            arrow(ax, (x + 2.05, 1.6), (x + 2.55, 1.6))
    ax.text(6.5, 2.85, "Lab checklist workflow", ha="center", fontsize=14, fontweight="bold", color=NAVY)
    fig.savefig(OUT / "workflow.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    banner(); architecture(); print_vs_return(); phone_flow()
    test_distribution(); grid = coverage(); workflow()
    missing = [CHALLENGES[i][0] for i, r in enumerate(grid) if not all(r)]
    print("Figures written to", OUT)
    print("Challenges missing a category:", missing or "none")
