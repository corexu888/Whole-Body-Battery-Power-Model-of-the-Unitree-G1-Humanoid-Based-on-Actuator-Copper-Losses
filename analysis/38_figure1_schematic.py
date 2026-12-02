"""Draw Figure 1 (platform and method): (a) joints and actuators, coloured by the eight copper-loss
coefficient groups of Table 1; (b) power path with the two onboard power sensors; (c) identification and tests.
The figure is a schematic and reads no data. All labels follow Table 1 and Sections 2.1, 2.3 and 2.7-2.9.
Writes figures/fig1_platform_and_method.png and .pdf."""
import sys, os
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
from matplotlib.lines import Line2D

ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "figures")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 7.5,
    "mathtext.fontset": "dejavusans",
})

# Okabe-Ito palette
C = {
    "N7520-14.3": "#0072B2",
    "N7520-22.5": "#56B4E9",
    "arm": "#009E73",
    "W4010": "#CC79A7",
    "ankle pitch": "#D55E00",
    "ankle roll": "#E69F00",
    "waist roll": "#F0E442",
    "waist pitch": "#8C564B",
}
INK = "#222222"
GREY = "#9a9a9a"
BODY = "#dcdcdc"
LAB = 7.3   # joint labels
LEG = 6.9   # legend
BOX = 7.0   # box text

fig = plt.figure(figsize=(6.9, 3.75), dpi=400)
axa = fig.add_axes([0.0, 0.0, 0.47, 0.955])
axb = fig.add_axes([0.478, 0.0, 0.25, 0.935])
axc = fig.add_axes([0.738, 0.0, 0.259, 0.935])
for ax in (axa, axb, axc):
    ax.set_axis_off()
for x_, t_ in ((0.005, "(a) joints and actuators"), (0.48, "(b) power path"), (0.74, "(c) identification and tests")):
    fig.text(x_, 0.985, t_, fontsize=9, fontweight="bold", va="top", ha="left", color=INK)

# ------------------------------------------------------------------ (a)
ax = axa
ax.set_xlim(-3.45, 3.65)
ax.set_ylim(-3.5, 2.9)
ax.set_aspect("equal")


def link(p, q, lw=5.0):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=BODY, lw=lw, solid_capstyle="round", zorder=1)


def joint(xy, group, parallel=False):
    if parallel:
        s = 0.21
        ax.add_patch(Rectangle((xy[0] - s / 2, xy[1] - s / 2), s, s, fc=C[group], ec=INK, lw=0.6, zorder=3))
    else:
        ax.add_patch(Circle(xy, 0.115, fc=C[group], ec=INK, lw=0.6, zorder=3))


# torso / head
link((0, -0.05), (0, 1.45), lw=14)
link((-0.78, 1.45), (0.78, 1.45), lw=9)
link((-0.42, -0.05), (0.42, -0.05), lw=9)
ax.add_patch(Circle((0, 1.98), 0.27, fc=BODY, ec="none", zorder=1))

# waist joints (yaw, roll, pitch)
waist = [((0, 0.14), "N7520-14.3", False, "waist yaw"),
         ((0, 0.42), "waist roll", True, "waist roll"),
         ((0, 0.70), "waist pitch", True, "waist pitch")]
for xy, g, par, name in waist:
    joint(xy, g, par)

# legs
leg = [(-0.30, "hip pitch", "N7520-14.3", False),
       (-0.60, "hip roll", "N7520-22.5", False),
       (-0.90, "hip yaw", "N7520-14.3", False),
       (-1.74, "knee", "N7520-22.5", False),
       (-2.58, "ankle pitch", "ankle pitch", True),
       (-2.88, "ankle roll", "ankle roll", True)]
for sx in (-1, 1):
    x = 0.42 * sx
    link((x, -0.05), (x, -2.97), lw=7)
    link((x - 0.08 * sx, -3.12), (x + 0.42 * sx, -3.12), lw=6)
    for y, name, g, par in leg:
        joint((x, y), g, par)

# arms: held outward
arm = [(0.00, "shoulder pitch", "arm"),
       (0.30, "shoulder roll", "arm"),
       (0.60, "shoulder yaw", "arm"),
       (1.30, "elbow", "arm"),
       (2.00, "wrist roll", "arm"),
       (2.30, "wrist pitch", "W4010"),
       (2.60, "wrist yaw", "W4010")]
ang = math.radians(-40)
arm_xy = {}
for sx in (-1, 1):
    x0, y0 = 0.78 * sx, 1.45
    x1 = x0 + sx * 2.8 * math.cos(ang)
    y1 = y0 + 2.8 * math.sin(ang)
    link((x0, y0), (x1, y1), lw=6)
    for d, name, g in arm:
        xy = (x0 + sx * d * math.cos(ang), y0 + d * math.sin(ang))
        joint(xy, g)
        arm_xy[(sx, name)] = xy

# arm labels: perpendicular to the arm, on the upper side of one arm
rot = 50
for d, name, g in arm:
    xy = arm_xy[(1, name)]
    ax.text(xy[0] + 0.16 * math.cos(math.radians(rot)), xy[1] + 0.16 * math.sin(math.radians(rot)), name, fontsize=LAB,
            rotation=rot, rotation_mode="anchor", va="center", ha="left", color=INK)
# leg labels on the left
for y, name, g, par in leg:
    ax.annotate(name, xy=(-0.42 - 0.13, y), xytext=(-0.86, y), fontsize=LAB, va="center", ha="right",
                color=INK, arrowprops=dict(arrowstyle="-", lw=0.4, color=GREY, shrinkA=0, shrinkB=0))
# waist labels on the left of the trunk, clear of both arms
for xy, g, par, name in waist:
    ax.annotate(name, xy=(xy[0] - 0.14, xy[1]), xytext=(-0.42, xy[1]), fontsize=LAB, va="center", ha="right",
                color=INK, arrowprops=dict(arrowstyle="-", lw=0.4, color=GREY, shrinkA=0, shrinkB=0))

# legend
handles = [
    Line2D([], [], marker="o", ls="", mfc=C["N7520-14.3"], mec=INK, mew=0.5, ms=6, label="N7520-14.3 (5 joints)"),
    Line2D([], [], marker="o", ls="", mfc=C["N7520-22.5"], mec=INK, mew=0.5, ms=6, label="N7520-22.5 (4)"),
    Line2D([], [], marker="o", ls="", mfc=C["arm"], mec=INK, mew=0.5, ms=6, label="N5020-16, arm (10)"),
    Line2D([], [], marker="o", ls="", mfc=C["W4010"], mec=INK, mew=0.5, ms=6, label="W4010-25 (4)"),
    Line2D([], [], marker="s", ls="", mfc=C["ankle pitch"], mec=INK, mew=0.5, ms=6, label="ankle pitch (2)"),
    Line2D([], [], marker="s", ls="", mfc=C["ankle roll"], mec=INK, mew=0.5, ms=6, label="ankle roll (2)"),
    Line2D([], [], marker="s", ls="", mfc=C["waist roll"], mec=INK, mew=0.5, ms=6, label="waist roll (1)"),
    Line2D([], [], marker="s", ls="", mfc=C["waist pitch"], mec=INK, mew=0.5, ms=6, label="waist pitch (1)"),
]
ax.text(1.18, -0.70, "one motor per joint:", fontsize=LEG, va="top", ha="left", color=INK)
leg1 = ax.legend(handles=handles[:4], loc="upper left", bbox_to_anchor=(1.12, -0.93), bbox_transform=ax.transData,
                 fontsize=LEG, frameon=False, handletextpad=0.2, labelspacing=0.3, borderpad=0, borderaxespad=0)
ax.add_artist(leg1)
ax.text(1.18, -2.02, "two N5020-16 motors per\njoint pair, parallel linkage:", fontsize=LEG, va="top", ha="left", color=INK,
        linespacing=1.15)
ax.legend(handles=handles[4:], loc="upper left", bbox_to_anchor=(1.12, -2.50), bbox_transform=ax.transData,
          fontsize=LEG, frameon=False, handletextpad=0.2, labelspacing=0.3, borderpad=0, borderaxespad=0)

# ------------------------------------------------------------------ helpers for (b), (c)


def box(ax, x, y, w, h, text, fc="#f3f3f3", ec=INK, fs=BOX, lw=0.8, ls=1.3):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.025", fc=fc, ec=ec, lw=lw, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=INK, zorder=3, linespacing=ls)


def arrow(ax, p, q, color=INK, lw=0.9):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", lw=lw, color=color, shrinkA=0, shrinkB=0,
                                                    mutation_scale=7), zorder=1)


# ------------------------------------------------------------------ (b)
ax = axb
ax.set_xlim(0, 1)
ax.set_ylim(-0.005, 0.915)
BLUE = "#dbe9f6"
box(ax, 0.08, 0.80, 0.84, 0.095, "battery pack", fc="#f3f3f3")
box(ax, 0.08, 0.60, 0.84, 0.14, "sensor 1: BMS\npack voltage × current,\nnew value about every 0.5 s", fc=BLUE, fs=6.6)
box(ax, 0.38, 0.36, 0.61, 0.15, "sensor 2: main board\nvoltage × current, close\nto the logging rate", fc=BLUE, fs=6.6)
box(ax, 0.38, 0.14, 0.61, 0.16, "motor drivers and\n29 actuators:\ncopper loss and\nmechanical power", fc="#f3f3f3", fs=6.6)
box(ax, 0.01, 0.36, 0.32, 0.15, "onboard\ncomputer", fc="#f3f3f3", fs=6.6)
arrow(ax, (0.50, 0.80), (0.50, 0.74))
ax.plot([0.17, 0.685], [0.555, 0.555], color=INK, lw=0.9, zorder=1)
ax.plot([0.50, 0.50], [0.60, 0.555], color=INK, lw=0.9, zorder=1)
arrow(ax, (0.685, 0.555), (0.685, 0.51))
arrow(ax, (0.17, 0.555), (0.17, 0.51))
arrow(ax, (0.685, 0.36), (0.685, 0.30))
ax.text(0.50, 0.066, "model target: sensor 1; sensor 2\ndoes not see the computer load", ha="center", va="center", fontsize=6.6,
        color=INK, linespacing=1.3)
ax.text(0.50, 0.0, "connections inferred from the readings", ha="center", va="bottom", fontsize=6.2, color="#555555",
        style="italic")

# ------------------------------------------------------------------ (c)
ax = axc
ax.set_xlim(0, 1)
ax.set_ylim(-0.005, 0.915)
H = 0.108
steps = [
    (0.787, "telemetry at 9.7 Hz, 29 joints:\n" + r"$\tau_j$,  $\dot{q}_j$,  $T_j$", "#f3f3f3"),
    (0.642, "regressors:  " + r"$\tau_j^2 k_j$" + "  per actuator\ngroup;  " + r"$\tau_j\,\dot{q}_j$" + "  split by sign", "#f3f3f3"),
    (0.497, "filter with the BMS response\n(lags 1 to 8, Eq. (1))", BLUE),
    (0.352, "rows at new BMS values;\nbounded least squares", "#f3f3f3"),
    (0.207, "ten parameters:\n" + r"$P_0$,  $b_1 \ldots b_8$,  $\eta$", "#e3f1e6"),
]
for y, text, fc in steps:
    box(ax, 0.03, y, 0.94, H, text, fc=fc, fs=6.8, ls=1.55)
for (y, _, _), (y2, _, _) in zip(steps[:-1], steps[1:]):
    arrow(ax, (0.50, y), (0.50, y2 + H))
arrow(ax, (0.50, 0.207), (0.50, 0.17))
box(ax, 0.03, 0.0, 0.94, 0.17, "tests on withheld data:\nsession (9 folds),\naction class (12 folds),\nno gestures → gestures,\nno locomotion → locomotion", fc="#fbf3df", fs=6.4, ls=1.25)

for ext in ("png", "pdf"):
    fig.savefig(os.path.join(OUT, "fig1_platform_and_method." + ext), dpi=400, facecolor="white")
print("saved fig1_platform_and_method")
