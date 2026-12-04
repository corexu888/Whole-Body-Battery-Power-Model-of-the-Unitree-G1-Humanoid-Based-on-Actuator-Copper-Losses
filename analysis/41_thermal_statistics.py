"""Thermal statistics of Section 3.5 (motor temperature and loss sharing in the parallel mechanisms), recomputed from the released telemetry.

This script was written after the analysis, to recompute from the released data the values of the article listed below: those that no
script of the package computed (among them the three intervals from resampling segments, the ratio of the two N7520 coefficients from the
heating rates and the four waist points) and those that the existing scripts only print. Numbering of the revised article.
  Items of the article:   Section 3.5 with Eq. (5) and Figure 6b and 6c (parts A to D below); the ratio of the N7520 coefficients from the
                          heating rates also where it is quoted in Sections 3.4 and 4.2 and in Supplementary Note S2 (it names a row of
                          Supplementary Table S4). No value of Tables 1 to 9 is computed here.
  Result files written:   analysis/heating_rate_fits.csv, analysis/n7520_heating_ratio.csv, analysis/temperature_level_terms.csv,
                          analysis/mid_hold_reference.csv, analysis/mid_hold_reference_holds.csv
  Scripts to run before:  analysis/01_load.py, then analysis/03_sessions_offsets.py (they write the caches analysis/frames.pkl and
                          analysis/boot.pkl). The script also reads g1_power_model_v2.json, which is part of the package; if that file
                          is to be rebuilt, analysis/17_finalize_v2.py has to run before this script as well.
  Usage:                  python analysis/41_thermal_statistics.py .          (the argument is the package folder)
Every value is computed from the two caches and the model file; no result table of another script is read. The values of the article
appear in this text only, and no constant, filter or seed of the code was chosen to reach them.

Numbers of the article recomputed here (Section 3.5, Eq. (5), Figure 6b and 6c), with the values printed in the article:
  A  heating_rate_fits.csv
     paragraph "Consistency between modelled copper loss and measured heating rate": the 109 segments with at least 120 frames, on
     which parts A and B are computed (1,090 joint-segments of the arm, 218 motor-segments of the waist).
     paragraph "Loss of the single motors of a parallel mechanism" and the paragraph on the ankle motors that follows it:
     - waist, product term added to Eq. (5) with a free coefficient: size relative to the prediction (1.07, interval 0.74-1.29),
       R2 (0.78 -> 0.91), heating coefficient (0.067 K/J, interval 0.063-0.071) and its excess over that of the arm joints (15%);
     - difference of the heating rates of the two waist motors against the product term, "which is half the predicted difference of
       their losses": slope (0.136 K/J), r (0.89), and twice the heating coefficient (0.134 K/J); the slope against the predicted
       loss difference itself, half as large, is written as well (0.068 K/J, against the heating coefficient of 0.067 K/J);
     - the four waist points named in the text (0.19 to 1.13 K/s at about 11 W under the equal split, single-motor losses 6 to 16 W);
     - ankle motors, robot B without locomotion: 81 segments among the 109 (the two aborted fragments of robot B, Section 2.2, are
       shorter), correlations 0.97 (left) and 0.91 (right), slope of about 2 K/W; over the four ankle motors 0.70 (equal split) and
       0.90 (single motor); 27 segments with a motor of the left ankle above 80 degC on average, the same motor every time, 19.0 W
       against 2.2 W for its partner and 10.6 W each under an equal split.
     paragraph "What the regression shows": heat capacity of the arm joints (17 J/K) and the mass of copper with this capacity (45 g).
     last paragraph before Figure 6: reject posture, most loaded arm joint (10.6 W, 18 K in 29 s).
  B  n7520_heating_ratio.csv
     paragraph "Ratio of the two N7520 coefficients from the heating rates": Eq. (5) with the mean squared torque in place of the modelled
     loss; ratio of the slopes of the N7520-14.3 and the N7520-22.5 joints (1.55, interval 1.37-1.82; 1.5 for hip pitch and 2.3 for hip
     yaw taken alone); the ratio of the power fit (0.82) is written next to it. The ratio is quoted as 1.55 in Section 3.4 and in
     Supplementary Note S2 and as 1.6 in Section 4.2.
  C  temperature_level_terms.csv
     paragraph "Absolute temperature level": free coefficients of the temperature level at the start of the segment for the arm, ankle
     and other motors (-0.006, +0.001, +0.003 per K) with session-resampled intervals (-0.020 to +0.005, -0.003 to +0.007,
     -0.022 to +0.012); start temperatures (36-53 degC for the arm motors, 41-102 degC for the ankle motors).
     paragraph "Drift inside a short hold": remaining drift for reject in the cooler and the warmer half of the holds (+1.2 and -1.3 W
     per 10 s; 43 degC, 7 holds; 47 degC, 6 holds). The rows "all holds" repeat the drift without and with the factor (5.5 and 1.4;
     0.0 and 0.3 W per 10 s; 13 and 62 holds) of f4_temperature_coefficient.csv as a check.
  D  mid_hold_reference.csv (one row per set of holds) and mid_hold_reference_holds.csv (one row per hold)
     paragraph "Dependence on the reference": reference taken in the middle of the hold; rise of the hottest arm motor (14 K for
     reject), prediction in the second half of the hold lower by 3.2 W on average for reject (largest 8.0 W; mean measured power
     about 240 W) and by 0.7 W for the other gestures. The mean measured power is that of the second half of the 13 reject holds
     (column measured_power_second_half_W_mean); the hold with the largest shift and its own power in the second half (279 W,
     column measured_power_second_half_of_that_hold_W) are written as well.

Values that differ from the print. The computation is not adjusted to any of them.
  1 to 3. The three intervals from resampling segments, for which no code was kept (Section 3.5):
       product term relative to the predicted size:   article 0.74-1.29,    script 0.71-1.27
       heating coefficient of the waist motors:       article 0.063-0.071,  script 0.062-0.071 K/J (lower end 0.0625)
       ratio of the two N7520 slopes:                 article 1.37-1.82,    script 1.39-1.82
     Why: the seed and the number of resamples behind the printed ends are not known. The script uses the convention of the other
     intervals of Eq. (5) (see "Choices" below); with it the ends move from seed to seed by as much as these differences. The point
     values (1.07, 0.067 K/J, 1.55) are reproduced.
  4. "15% above that of the arm joints" and "within 15% of each other": the script gives 1.159 for the heating coefficient of the
     waist motors (with the product term) relative to that of the arm joints, that is 16%. The two coefficients as printed give
     0.067 / 0.058 = 1.155; 15% is one unit of the last digit below the rounded value in either case.
  5. Slope of the difference between the heating rates of the two waist motors against the product term: article 0.136 K/J, script
     0.1355 K/J, which is 0.135 K/J when rounded once.
  6. Section 4.2, "the heating rates indicate 1.6": the script gives 1.549, printed as 1.55 in Sections 3.4 and 3.5 and in
     Supplementary Note S2. At one decimal this is 1.5.
  Stated in the article as computed here, and therefore no differences:
  - Section 3.5 gives the slope of 0.136 K/J against the product term, half the predicted difference of the losses of the two motors.
  - Section 3.5 gives about 240 W as the mean measured power; over the second half of the 13 reject holds the script gives 237.6 W.
  - Section 3.5 gives the 109 segments with at least 120 frames of Eq. (5), with the 81 segments of robot B without locomotion among them.

Relation to the existing scripts. The methods are theirs; what they only print is stored here, what was missing is added:
  - Rows and heating rate as in 18_innovation_checks.py (F2): segments with at least 120 frames; rate = difference of the means over
    the last and the first 20 frames divided by the time between the two windows; loss = coefficient of g1_power_model_v2.json times
    the mean squared torque. The fits of Eq. (5) per group with their intervals (arm joints, waist with equal split, W4010,
    N7520-22.5) are in f2_thermal_fit.csv; only the arm fit and the equal-split waist fit are repeated here, without intervals, as
    the references of part A.
  - Waist and ankle statistics as in 36_figure6_temperature.py (report_fits prints the point values). Added here: the intervals of
    the product term and of the heating coefficient, the four waist points, and the ratio of part B, which no script computed.
  - Level terms and mid-hold reference as in 26_review2_checks.py (end of part E and part B, both printed only), with the same
    generator for the interval (seed 11, 200 resamples of whole sessions; script 26 draws nothing from it before that block, so the
    intervals are the ones it prints). Drift by start temperature as in 24_revision_analyses.py (part 5, printed only).
  - Not repeated because existing scripts store them: drift for several temperature coefficients and held-out error with a fixed
    reference of 45 degC (18_innovation_checks.py F4, f4_temperature_coefficient.csv).

Choices where the text leaves one open:
  - Intervals "from resampling segments" (parts A and B): convention of 18_innovation_checks.py (F2): generator seeded with 0, 200
    resamples of whole segments, 2.5% and 97.5% quantiles (columns ci_low, ci_high). The code that produced the three intervals of
    the article was not kept, so their ends cannot be reproduced to the last digit: at 200 resamples the ends move from seed to seed
    by several hundredths for the product term and for the ratio (up to 0.1 at the upper end of the ratio) and by about 0.001 K/J
    for the heating coefficient. This was checked with other seeds outside this script; the seed of the script is that of F2 and was
    not selected. The columns ci_low_5000 and ci_high_5000 give the interval from 5000 resamples of the same generator (its first
    200 resamples are those of ci_low and ci_high). They show how stable the interval is and are not a reproduction of the printed
    one: at 5000 resamples the ends still move between seeds by about 0.01 (a few 0.0001 K/J for the heating coefficient).
  - Sign of the product term: the article takes it from the data, one sign per mechanism. Here it is the sign of the slope of the
    difference (channel under the pitch index minus channel under the roll index) against the product term: of the heating rates
    for the waist, of the mean temperatures for each ankle. 36_figure6_temperature.py has the same three signs entered as constants.
  - Four waist points: the two motors of the two segments with the largest equal-split waist loss. The equal-split loss of the next
    segment is written as well, so that the gap is visible.
  - Ratio of part B: the regression keeps the mean temperature and the constant of Eq. (5); a single joint type is compared with the
    pooled N7520-22.5 slope. For the interval the same resampled segments are used for both groups. The column
    ratio_without_temperature_term gives the other reading (rate on squared torque and a constant only). The row "waist yaw alone"
    completes the group; the reported temperature of this joint changes in very few segments (column n_with_temperature_change),
    so its slope carries no information.
  - Start temperatures: over all segments, as 26_review2_checks.py prints them; the range over the segments with rows in the fit is
    written next to it.
  - Mass of copper: heat capacity divided by the specific heat of copper, 0.385 J/(g K).

Run after 01_load.py and 03_sessions_offsets.py:  python analysis/41_thermal_statistics.py ."""
import sys, os, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g1power as g
ROOT = sys.argv[1]; A = os.path.join(ROOT, "analysis")
df = g.load(ROOT)
M = json.load(open(os.path.join(ROOT, "g1_power_model_v2.json"), encoding="utf-8"))
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})
tau, dq, T = g.arrays(df)
TYPE = [n.replace("left_", "").replace("right_", "") for n in g.JN]
bj = np.array([M["b"][t] for t in TYPE]); ALPHA = g.ALPHA_CU
JOINTS_OF = {gn: [j for j, t in enumerate(TYPE) if t in types] for gn, types in M["groups"].items()}
segv = df.segid.values; segi = df.groupby("segid", sort=False).cumcount().values
T0 = pd.DataFrame(np.where((segi < 15)[:, None], T, np.nan)).groupby(segv).transform("mean").values       # reference of the temperature factor (Section 2.6)
N_REP, N_MANY, SEED, Q = 200, 5000, 0, [.025, .975]          # resampling of segments as in 18_innovation_checks.py (F2); N_MANY only for the columns *_5000
N_REP_SESSIONS, SEED_SESSIONS = 200, 11                      # resampling of whole sessions as in 26_review2_checks.py (end of part E)
C_CU = 0.385                                                 # specific heat of copper, J/(g K)
T_HOT = 80.0                                                 # degC; the text counts the segments in which an ankle motor is above this on average
T_LEVEL = 45.0                                               # degC; fixed reference of the level terms, as in the text
PAIRS = {m: (g.JN.index(m + "_pitch"), g.JN.index(m + "_roll")) for m in ["waist", "left_ankle", "right_ankle"]}     # parallel mechanisms: (pitch index, roll index)

def put(rows, analysis, subset, statistic, value, unit, n=np.nan, ci=(np.nan, np.nan), ci_many=(np.nan, np.nan)):
    rows.append(dict(analysis=analysis, subset=subset, statistic=statistic, value=value, ci_low=ci[0], ci_high=ci[1], ci_low_5000=ci_many[0], ci_high_5000=ci_many[1], n=n, unit=unit))
def save(rows, name):
    out = pd.DataFrame(rows).dropna(axis=1, how="all"); out.to_csv(os.path.join(A, name), index=False, encoding="utf-8-sig", float_format="%.6g"); return out
def show(tab):
    for an, x in tab.groupby("analysis", sort=False):
        print("  " + an)
        for r in x.to_dict("records"):
            ci = "" if pd.isna(r["ci_low"]) else "  (%.4g to %.4g)" % (r["ci_low"], r["ci_high"])
            if not pd.isna(r.get("ci_low_5000", np.nan)): ci += "  [5000 resamples: %.4g to %.4g]" % (r["ci_low_5000"], r["ci_high_5000"])
            print("     %s | %s: %s%s%s" % (r["subset"], r["statistic"], ("%.5g %s" % (r["value"], r["unit"])).strip(), "" if pd.isna(r["n"]) else ", n = %d" % r["n"], ci))
def eq5(loss, rate, Tm):
    """Eq. (5): rate = a * loss - c * Tm + d by least squares; loss may hold several columns. Returns the coefficients and R2."""
    Xd = np.column_stack([loss, Tm, np.ones(len(rate))]); c = np.linalg.lstsq(Xd, rate, rcond=None)[0]
    ss = ((rate - rate.mean()) ** 2).sum()                   # zero when no temperature changed (occurs in resamples of the waist yaw joint)
    return c, 1 - ((rate - Xd @ c) ** 2).sum() / ss if ss > 0 else np.nan
def resample_segments(stat, n_seg):
    """Percentile intervals of stat(segments) with whole segments resampled: from the first N_REP resamples and from all N_MANY."""
    rng = np.random.default_rng(SEED); bs = np.array([stat(rng.choice(n_seg, n_seg)) for _ in range(N_MANY)])
    return np.quantile(bs[:N_REP], Q, axis=0).T, np.quantile(bs, Q, axis=0).T

# ================================================================== heating rate, mean squared torque and mean temperature per joint and segment (as 18_innovation_checks.py, F2)
info, RATE, DT, TAU2, TM, PROD = [], [], [], [], [], []
for sid, idx in df.groupby("segid", sort=False).indices.items():
    if len(idx) < 120: continue
    t = df.t.values[idx]; a, b = idx[:20], idx[-20:]; D = t[-20:].mean() - t[:20].mean()
    info.append(dict(segid=sid, robot=df.robot.values[idx[0]], action=df.action.values[idx[0]], frames=len(idx), D=D))
    DT.append(T[b].mean(0) - T[a].mean(0)); RATE.append(DT[-1] / D); TAU2.append((tau[idx] ** 2).mean(0)); TM.append(T[idx].mean(0))
    PROD.append([(tau[idx, p] * tau[idx, r]).mean() for p, r in PAIRS.values()])
info = pd.DataFrame(info); RATE, DT, TAU2, TM = np.array(RATE), np.array(DT), np.array(TAU2), np.array(TM)
PROD = pd.DataFrame(PROD, columns=list(PAIRS)); LOSS = bj * TAU2; NSEG = len(info); ALL = np.arange(NSEG)
print("segments with at least 120 frames: %d" % NSEG)
HEAT = []

# ================================================================== A1. references: Eq. (5) for the arm joints and for the waist motors with the loss split equally
ARMJ = JOINTS_OF["N5020_arm"]
c_arm, r2_arm = eq5(LOSS[:, ARMJ].ravel(), RATE[:, ARMJ].ravel(), TM[:, ARMJ].ravel()); a_arm = c_arm[0]
ip, ir = PAIRS["waist"]
half = (LOSS[:, ip] + LOSS[:, ir]) / 2; prod = np.sqrt(bj[ip] * bj[ir]) * PROD["waist"].values
Yw = RATE[:, [ip, ir]]; Tw = TM[:, [ip, ir]]; Hw = np.column_stack([half, half])          # one row per segment, columns: motor under the pitch index, motor under the roll index
c_eq, r2_eq = eq5(Hw.ravel(), Yw.ravel(), Tw.ravel())
name = "Eq. (5), reference fits (as 18_innovation_checks.py F2, f2_thermal_fit.csv)"
put(HEAT, name, "arm joints (N5020)", "heating coefficient", a_arm, "K/J", n=RATE[:, ARMJ].size)
put(HEAT, name, "arm joints (N5020)", "R2", r2_arm, "", n=RATE[:, ARMJ].size)
put(HEAT, name, "arm joints (N5020)", "heat capacity (1 / heating coefficient)", 1 / a_arm, "J/K")
put(HEAT, name, "arm joints (N5020)", "mass of copper with this heat capacity", 1 / a_arm / C_CU, "g")
put(HEAT, name, "waist motors, loss split equally", "heating coefficient", c_eq[0], "K/J", n=Yw.size)
put(HEAT, name, "waist motors, loss split equally", "R2", r2_eq, "", n=Yw.size)

# ================================================================== A2. waist: product term with a free coefficient; difference between the two motors
d_rate = RATE[:, ip] - RATE[:, ir]
sign_w = float(np.sign(np.polyfit(prod, d_rate, 1)[0])); cross = sign_w * prod; Cw = np.column_stack([cross, -cross])     # + for the motor under the pitch index, - for the other
def waist_free(rows):
    c, r2 = eq5(np.column_stack([Hw[rows].ravel(), Cw[rows].ravel()]), Yw[rows].ravel(), Tw[rows].ravel())
    return c[0], c[1] / c[0], r2
a_free, ratio_free, r2_free = waist_free(ALL)
ci, ci_many = resample_segments(lambda rows: waist_free(rows)[:2], NSEG)
name = "waist motors, Eq. (5) with the product term added with a free coefficient"
put(HEAT, name, "waist motors", "product term relative to the predicted size", ratio_free, "", n=Yw.size, ci=ci[1], ci_many=ci_many[1])
put(HEAT, name, "waist motors", "heating coefficient", a_free, "K/J", n=Yw.size, ci=ci[0], ci_many=ci_many[0])
put(HEAT, name, "waist motors", "R2", r2_free, "", n=Yw.size)
put(HEAT, name, "waist motors", "heating coefficient relative to that of the arm joints", a_free / a_arm, "")
put(HEAT, name, "waist motors", "sign of the product term for the motor under the pitch index (from the data)", sign_w, "")
name = "waist, difference between the two motors (motor under the pitch index minus the other)"
put(HEAT, name, "all segments", "slope of the heating-rate difference against the signed product term", np.polyfit(cross, d_rate, 1)[0], "K/J", n=NSEG)
put(HEAT, name, "all segments", "correlation", np.corrcoef(cross, d_rate)[0, 1], "", n=NSEG)
put(HEAT, name, "all segments", "expected slope: twice the heating coefficient", 2 * a_free, "K/J")
put(HEAT, name, "all segments", "slope against the predicted loss difference (twice the product term)", np.polyfit(2 * cross, d_rate, 1)[0], "K/J", n=NSEG)
# the four points named in the text: both motors of the two segments with the largest equal-split loss
order = np.argsort(-half); top = order[:2]; single = Hw[top] + Cw[top]
name = "waist, both motors of the two segments with the largest equal-split loss"; who = "; ".join(info.segid.values[top])
put(HEAT, name, who, "heating rate, lowest of the four points", Yw[top].min(), "K/s", n=Yw[top].size)
put(HEAT, name, who, "heating rate, highest of the four points", Yw[top].max(), "K/s", n=Yw[top].size)
put(HEAT, name, who, "equal-split loss, lower of the two segments", half[top].min(), "W", n=len(top))
put(HEAT, name, who, "equal-split loss, higher of the two segments", half[top].max(), "W", n=len(top))
put(HEAT, name, who, "single-motor loss, lowest of the four points", single.min(), "W", n=single.size)
put(HEAT, name, who, "single-motor loss, highest of the four points", single.max(), "W", n=single.size)
put(HEAT, name, info.segid.values[order[2]], "equal-split loss of the next segment", half[order[2]], "W")

# ================================================================== A3. ankle motors: temperature levels, robot B without locomotion (as 36_figure6_temperature.py)
sel = ((info.robot == "B") & ~info.action.isin(g.LOCO)).values; n_sel = int(sel.sum()); ank = {}
name = "ankle motors, mean temperature of a segment, robot B without locomotion"
for side in ["left_ankle", "right_ankle"]:
    p, r = PAIRS[side]; h = ((LOSS[:, p] + LOSS[:, r]) / 2)[sel]; x = (np.sqrt(bj[p] * bj[r]) * PROD[side].values)[sel]
    Tp, Tr = TM[sel, p], TM[sel, r]; s = float(np.sign(np.polyfit(x, Tp - Tr, 1)[0]))             # motor 1 = under the pitch index, motor 2 = under the roll index
    ank[side] = dict(half=h, loss1=h + s * x, loss2=h - s * x, T1=Tp, T2=Tr); sub = side.replace("_", " ")
    put(HEAT, name, sub, "correlation of the temperature difference with the predicted loss difference", np.corrcoef(2 * s * x, Tp - Tr)[0, 1], "", n=n_sel)
    put(HEAT, name, sub, "slope of the temperature difference against the predicted loss difference", np.polyfit(2 * s * x, Tp - Tr, 1)[0], "K/W", n=n_sel)
    put(HEAT, name, sub, "sign of the product term for the motor under the pitch index (from the data)", s, "")
four = lambda k1, k2: np.r_[ank["left_ankle"][k1], ank["right_ankle"][k1], ank["left_ankle"][k2], ank["right_ankle"][k2]]
put(HEAT, name, "four ankle motors", "correlation of the mean temperature with the equal-split loss", np.corrcoef(four("T1", "T2"), four("half", "half"))[0, 1], "", n=4 * n_sel)
put(HEAT, name, "four ankle motors", "correlation of the mean temperature with the single-motor loss", np.corrcoef(four("T1", "T2"), four("loss1", "loss2"))[0, 1], "", n=4 * n_sel)
L = ank["left_ankle"]; hot1, hot2 = L["T1"] > T_HOT, L["T2"] > T_HOT; hot = hot1 | hot2; second = L["T2"] > L["T1"]; n_hot = int(hot.sum())
sub = "left ankle, segments with a motor above %.0f degC on average" % T_HOT
put(HEAT, name, sub, "number of segments", n_hot, "", n=n_hot)
put(HEAT, name, sub, "segments in which the motor under the pitch index is above the threshold", int(hot1.sum()), "", n=n_hot)
put(HEAT, name, sub, "segments in which the motor under the roll index is above the threshold", int(hot2.sum()), "", n=n_hot)
put(HEAT, name, sub, "mean loss of the hotter motor", np.where(second, L["loss2"], L["loss1"])[hot].mean(), "W", n=n_hot)
put(HEAT, name, sub, "mean loss of its partner", np.where(second, L["loss1"], L["loss2"])[hot].mean(), "W", n=n_hot)
put(HEAT, name, sub, "mean loss per motor under an equal split", L["half"][hot].mean(), "W", n=n_hot)

# ================================================================== A4. reject posture: most loaded arm joint of each segment (as 18_innovation_checks.py, F2)
rj = np.where((info.action == "reject").values)[0]; jmax = np.array(ARMJ)[LOSS[rj][:, ARMJ].argmax(1)]
name = "reject posture, most loaded arm joint of each segment"
put(HEAT, name, "reject segments", "mean copper loss", LOSS[rj, jmax].mean(), "W", n=len(rj))
put(HEAT, name, "reject segments", "mean temperature rise", DT[rj, jmax].mean(), "K", n=len(rj))
put(HEAT, name, "reject segments", "mean time between the two windows", info.D.values[rj].mean(), "s", n=len(rj))
put(HEAT, name, "reject segments", "mean heating rate", RATE[rj, jmax].mean(), "K/s", n=len(rj))
HEAT = save(HEAT, "heating_rate_fits.csv")
print("\n== A. heating rates and temperature levels of single motors (heating_rate_fits.csv); intervals: %d resamples of segments ==" % N_REP); show(HEAT)

# ================================================================== B. ratio of the two N7520 coefficients from the heating rates
def t2_slope(J, rows, with_T=True):
    y = RATE[rows][:, J].ravel(); Tm = TM[rows][:, J].ravel() if with_T else np.empty((len(y), 0))
    return eq5(TAU2[rows][:, J].ravel(), y, Tm)[0][0]
J22 = JOINTS_OF["N7520_22"]
types_of = lambda gn: ", ".join(t.replace("_", " ") for t in M["groups"][gn])              # joint types of a coefficient group, read from the model file
SETS = [("N7520-14.3: " + types_of("N7520_14"), JOINTS_OF["N7520_14"]), ("N7520-22.5: " + types_of("N7520_22"), J22)] + \
       [(t.replace("_", " ") + " alone", g.TYPE_IDX[t]) for t in M["groups"]["N7520_14"]]
K22 = 1; NS = len(SETS)                                      # position of the N7520-22.5 set, the denominator of every ratio
def slopes_and_ratios(rows):
    s = np.array([t2_slope(J, rows) for _, J in SETS]); return np.r_[s, s / s[K22]]
est = slopes_and_ratios(ALL); ci, ci_many = resample_segments(slopes_and_ratios, NSEG); RAT = []
for i, (nm, J) in enumerate(SETS):
    r = dict(joints=nm, n_joint_segments=RATE[:, J].size, n_with_temperature_change=int((RATE[:, J] != 0).sum()), slope_K_per_s_per_N2m2=est[i], slope_ci_low=ci[i, 0], slope_ci_high=ci[i, 1])
    if i != K22:
        r.update(ratio_to_N7520_22p5=est[NS + i], ratio_ci_low=ci[NS + i, 0], ratio_ci_high=ci[NS + i, 1], ratio_ci_low_5000=ci_many[NS + i, 0], ratio_ci_high_5000=ci_many[NS + i, 1],
                 ratio_without_temperature_term=t2_slope(J, ALL, False) / t2_slope(J22, ALL, False))
    RAT.append(r)
RAT.append(dict(joints="power fit (g1_power_model_v2.json): ratio of the two copper-loss coefficients", ratio_to_N7520_22p5=M["b_group"]["N7520_14"] / M["b_group"]["N7520_22"]))
RAT = save(RAT, "n7520_heating_ratio.csv")
print("\n== B. Eq. (5) with the mean squared torque in place of the modelled loss (n7520_heating_ratio.csv); intervals: %d resamples of segments ==" % N_REP); print(RAT.round(5).to_string(index=False))

# ================================================================== rows of the power fit: proposed model, the same without the temperature factor, and the three level terms
X = g.features(df, g.V2_SPEC); X.insert(0, "const", 1.0); X = g.tie_types(X, M["groups"]); BASE = list(X.columns)
X0 = g.features(df, dict(cu="type", mech="split")); X0.insert(0, "const", 1.0); X0 = g.tie_types(X0, M["groups"])
cu_j = bj * tau ** 2; ANK = [4, 5, 10, 11]; OTH = [j for j in g.LEG + g.WAIST if j not in ANK]
SETS_L = {"lvl_arm": ("arm motors", g.ARM), "lvl_ankle": ("ankle motors", ANK), "lvl_other": ("other leg and waist motors", OTH)}; LVL = list(SETS_L)
E = pd.DataFrame({c: (cu_j[:, js] * (T0[:, js] - T_LEVEL)).sum(1) for c, (_, js) in SETS_L.items()}, index=df.index)      # copper loss times the start temperature above the fixed reference
meta_all, Xcat = g.bms_align(df, pd.concat([X, X0.add_suffix("@0"), E], axis=1)); k = (meta_all.fsm != 1).values
meta = meta_all[k]; Xc = Xcat[k].reset_index(drop=True); y = meta.P_bms.values; segid = meta.segid.values; boots = meta.boot.values
Xf = Xc[BASE]; Xf0 = Xc[[c + "@0" for c in BASE]].rename(columns=lambda c: c[:-2])

# ================================================================== C1. coefficient of the temperature level at the start of the segment (as 26_review2_checks.py, end of part E)
NEG = -np.inf; cols = BASE + LVL; kw = dict(lower={c: NEG for c in LVL}, **KW)
lvl = g.fit_bounded(Xc[cols], y, **kw)[LVL]
rng = np.random.default_rng(SEED_SESSIONS); sess = np.array(sorted(set(boots))); rb = {b: np.where(boots == b)[0] for b in sess}; bs = []
for r in range(N_REP_SESSIONS):
    ii = np.concatenate([rb[b] for b in rng.choice(sess, len(sess))]); bs.append(g.fit_bounded(Xc[cols].iloc[ii], y[ii], **kw)[LVL])
bs = pd.DataFrame(bs); in_fit = np.isin(segv, np.unique(segid)); LEV = []
for c, (nm, js) in SETS_L.items():
    put(LEV, "copper loss scaled with the start temperature above %.0f degC, coefficient left free (interval: %d resamples of the %d sessions)" % (T_LEVEL, N_REP_SESSIONS, len(sess)), nm,
        "coefficient of the temperature level", lvl[c], "1/K", n=len(y), ci=(bs[c].quantile(.025), bs[c].quantile(.975)))
for c, (nm, js) in SETS_L.items():
    name = "temperature at the start of the segment (mean of the first 15 frames)"
    put(LEV, name, nm, "lowest, all segments", T0[:, js].min(), "degC", n=len(np.unique(segv)))
    put(LEV, name, nm, "highest, all segments", T0[:, js].max(), "degC", n=len(np.unique(segv)))
    put(LEV, name, nm, "lowest, segments with rows in the fit", T0[in_fit][:, js].min(), "degC", n=len(np.unique(segid)))
    put(LEV, name, nm, "highest, segments with rows in the fit", T0[in_fit][:, js].max(), "degC", n=len(np.unique(segid)))

# ================================================================== C2 and D. holds: drift by start temperature (as 24_revision_analyses.py, part 5); reference in the middle of the hold (as 26_review2_checks.py, part B)
p, _ = g.lobo_cv(meta, Xf, y, boots, **KW); p0, _ = g.lobo_cv(meta, Xf0, y, boots, **KW)           # session withheld: proposed model, and the same without the factor
arm_sp = np.abs(dq[:, g.ARM]).sum(1); after_mv = np.zeros(len(df), bool)
for _sid, _ii in df.groupby("segid", sort=False).indices.items():
    _mv = np.where(arm_sp[_ii] > 1.0)[0]
    if len(_mv): after_mv[_ii[_mv[0]:]] = True
hold_fr = df.arm_holding.fillna(False).astype(bool).values & (df.fsm != 1).values & after_mv; where_hold = np.where(hold_fr)[0]; rec = []
hm = hold_fr[meta.index.values]
def slopes(pred):
    """Slope of measured minus model against time over the BMS readings of each hold (at least 12 readings), in W per 10 s."""
    return pd.Series({s: np.polyfit(x.t - x.t.iloc[0], x.r, 1)[0] * 10 for s, x in pd.DataFrame({"t": meta.t.values[hm], "r": (y - pred)[hm]}).groupby(segid[hm]) if len(x) >= 12})
for sid, idx in df[hold_fr].groupby("segid", sort=False).indices.items():
    ii = where_hold[idx]; mid = ii[len(ii) // 2]; late = ii[len(ii) // 2:]; Tmid = T[mid - 7:mid + 8].mean(0)       # reference in the middle of the hold: 15 frames around its central frame
    rec.append(dict(segid=sid, action=df.action.values[ii[0]], set="reject" if df.action.values[ii[0]] == "reject" else "other gestures", hold_frames=len(ii),
                    prediction_lower_by_W=(cu_j[late] * ALPHA * (Tmid - T0[mid])).sum(1).mean(), hottest_arm_motor_rise_K=float((Tmid - T0[mid])[g.ARM].max()),
                    measured_power_second_half_W=df.P_bms.values[late].mean(), arm_start_C=T0[ii[0]][g.ARM].mean()))
H = pd.DataFrame(rec).set_index("segid"); H["drift0"] = slopes(p0); H["drift"] = slopes(p)
Hd = H.dropna(subset=["drift0"]).copy(); Hd["half"] = np.where(Hd.arm_start_C <= Hd.groupby("set").arm_start_C.transform("median"), "cooler half", "warmer half")
name = "drift of measured minus model inside holds, session withheld, by the arm temperature at the start of the segment"
for (st, hf), x in list(Hd.groupby(["set", "half"])) + [((st, "all holds"), x) for st, x in Hd.groupby("set")]:
    put(LEV, name, "%s, %s" % (st, hf), "mean arm temperature at the start of the segment", x.arm_start_C.mean(), "degC", n=len(x))
    put(LEV, name, "%s, %s" % (st, hf), "drift without the temperature factor", x.drift0.mean(), "W per 10 s", n=len(x))
    put(LEV, name, "%s, %s" % (st, hf), "drift with the temperature factor", x.drift.mean(), "W per 10 s", n=len(x))
LEV = save(LEV, "temperature_level_terms.csv")
print("\n== C. temperature level at the start of the segment (temperature_level_terms.csv) =="); show(LEV)

MID = []
for st, x in H.groupby("set"):
    worst = x.prediction_lower_by_W.idxmax()
    MID.append(dict(set=st, n_holds=len(x), prediction_lower_by_W_mean=x.prediction_lower_by_W.mean(), prediction_lower_by_W_largest=x.prediction_lower_by_W.max(),
                    hottest_arm_motor_rise_K_mean=x.hottest_arm_motor_rise_K.mean(), measured_power_second_half_W_mean=x.measured_power_second_half_W.mean(),
                    hold_with_largest_shift=worst, measured_power_second_half_of_that_hold_W=x.measured_power_second_half_W[worst]))
MID = save(MID, "mid_hold_reference.csv")
H.drop(columns=["arm_start_C", "drift0", "drift"]).reset_index().to_csv(os.path.join(A, "mid_hold_reference_holds.csv"), index=False, encoding="utf-8-sig", float_format="%.6g")
print("\n== D. temperature reference taken in the middle of the hold instead of the start of the segment (mid_hold_reference.csv) =="); print(MID.round(3).T.to_string(header=False))
print("\nwritten to analysis/: heating_rate_fits.csv, n7520_heating_ratio.csv, temperature_level_terms.csv, mid_hold_reference.csv, mid_hold_reference_holds.csv")
