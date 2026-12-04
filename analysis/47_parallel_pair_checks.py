"""Checks on the loss of the single motors of the parallel mechanisms (both ankles, waist roll/pitch): Sections 2.4, 3.1, 3.5 and 3.6 and Figure 6b and 6c of the article.

What the script computes, from the released telemetry and the coefficients of the proposed model (g1_power_model_v2.json):
  A  Ankle motors, the data of Figure 6c (robot B without locomotion, segments with at least 120 frames): correlation, slope and intercept between the difference of the
     mean temperatures of the two motors of an ankle and the predicted difference of their losses. Over all segments, within the segments in the deep stance and within
     the others, with the session means removed, over the session means alone, and for every session; the number of sessions; 95% intervals with whole sessions resampled.
     Also: how many segments have a positive and a negative predicted difference and how often the temperature difference has the same sign; and the same regression with
     the total loss of the ankle as a second regressor (if the two motors only cooled unequally, the temperature difference would follow the total loss of the ankle and
     not the predicted difference).                                                 -> pair_checks_ankle_temperature.csv, pair_checks_ankle_segments.csv (one row per segment and ankle)
  B  Sign of the product term for each mechanism (left ankle, right ankle, waist): the sign that the rule of the code gives, the sign stored with the data of Figure 6,
     the sign that each session gives on its own, and the sign from the other temperature quantity (heating rates for the ankles, temperature levels for the waist). For
     the ankles also what the data say on whether the two signs are mirror images of each other: directions of the joint axes, signs of the roll torques, and which of
     the two motors is the more loaded and the hotter one.                                                                                        -> pair_checks_product_sign.csv
  C  Deep stance: mean pitch and roll torque of the left and of the right ankle, total modelled loss of each ankle, loss of each of its two motors by the relations of
     Section 2.4 and under an equal split, and the temperatures of the two motors.                                                              -> pair_checks_deep_stance_loads.csv
  D  Waist motors: Eq. (5) with the product term added with a free coefficient (Section 3.5), over all segments, with the session means removed, for every session with at
     least 5 segments, without the two segments that give the four points named in Section 3.5, and without the session of these two segments; 95% intervals with whole
     sessions resampled. The four points themselves.                                             -> pair_checks_waist_heating.csv, pair_checks_waist_four_points.csv
  E  Linkage ratios of Section 3.1 when the coefficient of the single motor is taken from the arm joints: temperature of the arm motors and of the motors of the parallel
     mechanisms, weighted with the squared torque, and the ratios with the arm coefficient referred to the temperature of the pair by the temperature coefficient of copper
     of the model.                                                                                                                     -> pair_checks_linkage_ratio_temperature.csv
All seven result files are written into the folder of this script (CSV, UTF-8, line feed).

Scripts that must have run before: analysis/01_load.py and analysis/03_sessions_offsets.py (caches analysis/frames.pkl and analysis/boot.pkl), then analysis/17_finalize_v2.py
(g1_power_model_v2.json). Read if they exist: analysis/figure6_ankle_temperature.csv and analysis/figure6_motor_heating.csv (36_figure6_temperature.py; comparison of the
segment values and of the signs), analysis/paper_fig7_stance_summary.csv (20_paper_figures.py; printed comparison of the number of segments in each stance) and
model_variants/g1_power_model_no_temperature.json (37_fit_model_variants.py; second coefficient set of part E). With the released package the two cache scripts are enough.
Usage, from the package folder: python analysis/47_parallel_pair_checks.py .

Definitions, taken from the existing scripts:
  - Segment values as in 36_figure6_temperature.py and 41_thermal_statistics.py: segments with at least 120 frames; mean temperature of a motor over all frames of the
    segment; heating rate = difference of the means over the last and the first 20 frames divided by the time between the two windows; loss = coefficient of
    g1_power_model_v2.json times the mean squared torque (k_j = 1, no temperature factor); product term = sqrt(b_pitch b_roll) times the mean of the product of pitch
    and roll torque. Motor 1 is the motor whose temperature is reported under the pitch index, motor 2 the one under the roll index. Loss of a motor by the relations of
    Section 2.4: half the loss of the pair plus (motor 1) or minus (motor 2) the signed product term; predicted difference of the losses, motor 1 minus motor 2: twice the
    signed product term.
  - Sign of the product term, rule of 41_thermal_statistics.py: the sign of the slope of the difference between the two motors (motor 1 minus motor 2) against the
    unsigned product term over all segments of the comparison: difference of the mean temperatures for each ankle (81 segments), of the heating rates for the waist
    (109 segments). 36_figure6_temperature.py has the three signs entered as constants (PITCH_SIGN).
  - Stance (Section 3.6, Figure 7; code of 20_paper_figures.py): standing frames are frames outside the damping state with a summed absolute joint velocity below
    0.5 rad/s and a modelled arm copper loss below 3 W; a segment with at least 20 such frames is in the deep stance when its mean ankle pitch angle over these frames
    (mean of left and right) is below -0.2 rad.
  - Session = boot + 1 (numbers 1 to 9 of Table 4).

Choices made here:
  - Deep stance of a segment in parts A and C: the rule of Section 3.6 above. Two other divisions of the same segments are stored next to it, because the left-ankle
    values inside the deep group depend on the division: by the mean ankle pitch angle over all frames of the segment (same threshold), and by whether a motor of the
    left ankle is above 80 degC on average (the segments named in Section 3.5).
  - Intervals: whole sessions drawn with replacement among the sessions that have segments in the subset, all their segments each time, 2.5th and 97.5th percentile;
    500 resamples with seed 7 (seed and number of resamples as 24_revision_analyses.py part 2; the generator is started anew for every row, as in 40_error_trends.py). Because the sessions are few (six for
    the ankles), the percentiles over all possible resamples, weighted with their probabilities, are written as well; they need no seed. No interval is given for a
    single session, for the session means alone, or for a subset with fewer than four sessions (with three sessions a resample that holds one session alone has a
    probability of 1/27, above 2.5%, so that the percentiles would be the values of single sessions).
  - "Session means removed": the session mean of every variable is subtracted before the regression. For the waist (two rows per segment, one per motor) the mean is taken
    over both motors of the session, which is the same as one intercept per session; the row with the mean taken per session and per motor is written as well.
  - Part B, heating rates of the ankle motors: the ankle motors are far above the temperature of their surroundings, so the difference of the heating rates is regressed
    on the predicted loss difference alone and, in the form of Eq. (5), together with the difference of the mean temperatures (cooling term); both are written, and with
    them the change of the reported temperature inside a segment (heating rate times the time between the two windows), which shows how far the motors are from a
    steady temperature.
  - Part B, directions of the joint axes: the package holds no description of the robot, so they are read from the data. The roll axes of the two ankles are taken to
    point the same way if the two roll angles move together inside the segments (segment means removed).
  - Part C: means over the segments of the per-segment means, once over all frames of the segment (as in Figure 6c) and once over the standing frames only (as in
    Section 3.6). The same quantities are written for all segments of robot B with a standing phase (the set of Section 3.6), standing frames only.
  - Part D, sessions: every session with at least 5 segments is fitted on its own (four parameters, two rows per segment); the standard deviation of the product term and
    the largest equal-split loss of the session are written next to the result, because the term is hardly excited in some sessions.
  - Part D, the four points: both motors of the two segments with the largest equal-split waist loss, as in 41_thermal_statistics.py.
  - Part E: the reported temperatures are weighted with the squared torque of the joint, summed over the joints of the group, over the rows of the fit (regressors passed
    through the sensor response and taken at the fresh BMS samples outside the damping state, g1power.bms_align); the value over all frames outside the damping state is
    written next to it. For a parallel mechanism the temperature is the mean of its two motors (Section 2.4). For the proposed model the coefficients refer to the
    temperature at the start of the segment (reference of k_j), for the coefficient set without the temperature factor to the temperature of the frame. The arm coefficient
    at the temperature of the pair is b_arm (1 + alpha_Cu (T_pair - T_arm)) with alpha_Cu of g1power.py, the linear form of Eq. (2). The absolute level of the reported
    temperature relative to the winding is not known, and the power fit does not identify an effect of the temperature level (Section 3.5), so part E states what the
    temperature coefficient of copper implies and is not a measurement.
No value of the article is entered in the code. Random numbers are used only for the 500 resamples of sessions, with a fixed seed; two runs give identical files.
The script runs for about 15 s."""
import sys, os, json, itertools
from math import lgamma, log
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]
pd.set_option("display.width", 260, "display.max_columns", 80, "display.max_rows", 300, "display.max_colwidth", 90)
df = g.load(ROOT); M = json.load(open(os.path.join(ROOT, "g1_power_model_v2.json"), encoding="utf-8"))
tau, dq, T = g.arrays(df); q = df[[f"q{j}" for j in range(29)]].values.astype(float)
TYPE = [n.replace("left_", "").replace("right_", "") for n in g.JN]
bj = np.array([M["b"][t] for t in TYPE]); ALPHA = g.ALPHA_CU
PAIRS = {m: (g.JN.index(m + "_pitch"), g.JN.index(m + "_roll")) for m in ["left_ankle", "right_ankle", "waist"]}      # parallel mechanisms: (pitch index, roll index)
ANKLES = ["left_ankle", "right_ankle"]; NAME = {"left_ankle": "left ankle", "right_ankle": "right ankle", "waist": "waist"}
MIN_FRAMES, END_FRAMES = 120, 20                     # segments of Eq. (5); windows of the heating rate (18_innovation_checks.py F2, 36_figure6_temperature.py)
T_HOT = 80.0                                         # degC; Section 3.5 counts the segments with a motor of the left ankle above this on average
QUIET_SPEED, ARM_LOSS_MAX, MIN_STANDING, STANCE_ANGLE = 0.5, 3.0, 20, -0.2      # standing frames and stance threshold (rad) of Figure 7, 20_paper_figures.py
N_SES, SEED_SES = 500, 7                             # resampling of whole sessions (24_revision_analyses.py part 2, 40_error_trends.py)
MIN_SEG_SESSION = 5                                  # a session is fitted on its own in part D if it has at least this many segments
Q = [.025, .975]; LO, HI, LO_A, HI_A = "low_sessions_resampled_%d" % N_SES, "high_sessions_resampled_%d" % N_SES, "low_all_possible_resamples", "high_all_possible_resamples"

def save(tab, name):
    tab.to_csv(os.path.join(HERE, name), index=False, encoding="utf-8", float_format="%.6g", lineterminator="\n"); return tab
def section(title): print("\n" + "=" * 150 + "\n" + title + "\n" + "=" * 150)

# ================================================================== weighted statistics and resampling of whole sessions
def wline(x, y, w=None):
    """Correlation, least-squares slope and intercept of y on x; w = how often each row enters (None: once)."""
    w = np.ones(len(x)) if w is None else w
    if (w > 0).sum() < 3: return np.nan, np.nan, np.nan
    sw = w.sum(); mx = (w * x).sum() / sw; my = (w * y).sum() / sw
    sxx = (w * (x - mx) ** 2).sum(); syy = (w * (y - my) ** 2).sum(); sxy = (w * (x - mx) * (y - my)).sum()
    if sxx <= 1e-12 or syy <= 1e-12: return np.nan, np.nan, np.nan
    return sxy / np.sqrt(sxx * syy), sxy / sxx, my - sxy / sxx * mx
def wreg(X, y, w):
    """Least-squares coefficients of y on the columns of X with rows entering w times."""
    sw = np.sqrt(w); return np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)[0]
def all_resamples(k):
    """Every way of drawing k sessions out of k with replacement, as counts per session, with its probability (as 40_error_trends.py)."""
    rows = []
    for bars in itertools.combinations(range(2 * k - 1), k - 1):
        b_ = (-1,) + bars + (2 * k - 1,); rows.append([b_[i + 1] - b_[i] - 1 for i in range(k)])
    logp = lgamma(k + 1) - np.array([sum(lgamma(c + 1) for c in r) for r in rows]) - k * log(k)
    return np.array(rows), np.exp(logp)
def session_intervals(stat, ses):
    """95% intervals of stat(w) with whole sessions resampled. stat takes the number of times each row enters and returns an array.
       Returns (low, high) from N_SES random resamples and (low, high) over all possible resamples; NaN if fewer than four sessions."""
    labels = np.unique(ses); k = len(labels); nan = np.full(len(np.atleast_1d(stat(np.ones(len(ses))))), np.nan)
    if k < 4: return nan, nan, nan, nan
    col = np.searchsorted(labels, ses); rng = np.random.default_rng(SEED_SES)
    draws = np.array([rng.choice(labels, k) for _ in range(N_SES)]); C = (draws[:, :, None] == labels).sum(1)
    bs = np.array([np.atleast_1d(stat(c[col].astype(float))) for c in C]); lo, hi = np.nanquantile(bs, Q, axis=0)
    cm, pr = all_resamples(k); sa = np.array([np.atleast_1d(stat(c[col].astype(float))) for c in cm]); lo_a, hi_a = nan.copy(), nan.copy()
    for j in range(sa.shape[1]):
        ok = np.isfinite(sa[:, j]); o = np.argsort(sa[ok, j], kind="stable"); cw = np.cumsum(pr[ok][o]) / pr[ok].sum(); v = sa[ok, j][o]
        lo_a[j] = v[min(np.searchsorted(cw, Q[0]), len(v) - 1)]; hi_a[j] = v[min(np.searchsorted(cw, Q[1]), len(v) - 1)]
    return lo, hi, lo_a, hi_a
def centred(v, ses):
    return v - pd.Series(v).groupby(ses).transform("mean").values

# ================================================================== per-segment values
t_first = df.groupby("segid").t.min().sort_values(); NO = pd.Series(np.arange(1, len(t_first) + 1), index=t_first.index)       # number of the segment in Table S1
standing = (np.abs(dq).sum(1) < QUIET_SPEED) & (df.fsm != 1).values & ((bj[g.ARM] * tau[:, g.ARM] ** 2).sum(1) < ARM_LOSS_MAX)
def pair_means(rows, m):
    """Per-segment means over the given frames for the mechanism m: torques, their squares and product, the two reported temperatures and the joint angles."""
    p, r = PAIRS[m]
    return {"pitch_torque_Nm": tau[rows, p].mean(), "roll_torque_Nm": tau[rows, r].mean(), "tp2": (tau[rows, p] ** 2).mean(), "tr2": (tau[rows, r] ** 2).mean(),
            "tptr": (tau[rows, p] * tau[rows, r]).mean(), "T1": T[rows, p].mean(), "T2": T[rows, r].mean(),
            "pitch_angle_deg": np.degrees(q[rows, p].mean()), "roll_angle_deg": np.degrees(q[rows, r].mean())}
rec = []
for sid, idx in df.groupby("segid", sort=False).indices.items():
    st = idx[standing[idx]]; t = df.t.values[idx]
    r = dict(segid=sid, no=int(NO[sid]), date=df.date.values[idx[0]], segment=sid.split("|")[1], robot=df.robot.values[idx[0]], session=int(df.boot.values[idx[0]]) + 1,
             action=df.action.values[idx[0]], frames=len(idx), standing_frames=len(st),
             ankle_angle_standing_deg=np.degrees(q[st][:, [4, 10]].mean(1).mean()) if len(st) >= MIN_STANDING else np.nan, ankle_angle_all_frames_deg=np.degrees(q[idx][:, [4, 10]].mean(1).mean()))
    if len(idx) >= MIN_FRAMES:
        D = t[-END_FRAMES:].mean() - t[:END_FRAMES].mean(); rate = (T[idx[-END_FRAMES:]].mean(0) - T[idx[:END_FRAMES]].mean(0)) / D
    for m, (p_, r_) in PAIRS.items():
        for k_, v in pair_means(idx, m).items(): r[m + "|all|" + k_] = v
        if len(st) >= MIN_STANDING:
            for k_, v in pair_means(st, m).items(): r[m + "|standing|" + k_] = v
        if len(idx) >= MIN_FRAMES: r[m + "|rate1"] = rate[p_]; r[m + "|rate2"] = rate[r_]; r[m + "|change1"] = rate[p_] * D; r[m + "|change2"] = rate[r_] * D
    rec.append(r)
SEG = pd.DataFrame(rec).sort_values("no").reset_index(drop=True)
for m, (p_, r_) in PAIRS.items():                    # modelled losses of the pair: pitch part, roll part and unsigned product term (W)
    for fs in ["all", "standing"]:
        SEG[f"{m}|{fs}|loss_pitch"] = bj[p_] * SEG[f"{m}|{fs}|tp2"]; SEG[f"{m}|{fs}|loss_roll"] = bj[r_] * SEG[f"{m}|{fs}|tr2"]
        SEG[f"{m}|{fs}|total"] = SEG[f"{m}|{fs}|loss_pitch"] + SEG[f"{m}|{fs}|loss_roll"]; SEG[f"{m}|{fs}|prod"] = np.sqrt(bj[p_] * bj[r_]) * SEG[f"{m}|{fs}|tptr"]
SEG["stance"] = np.where(SEG.ankle_angle_standing_deg.isna(), "", np.where(SEG.ankle_angle_standing_deg < np.degrees(STANCE_ANGLE), "deep", "shallow"))
LONG = SEG[SEG.frames >= MIN_FRAMES].reset_index(drop=True)                                                 # the segments of Eq. (5)
ANK = LONG[(LONG.robot == "B") & ~LONG.action.isin(g.LOCO)].reset_index(drop=True)                          # the segments of Figure 6c
ses_a = ANK.session.values; NA = len(ANK)
section("Segments")
print("segments: %d; with at least %d frames: %d; of these robot B without locomotion (Figure 6c): %d, from %d sessions" % (len(SEG), MIN_FRAMES, len(LONG), NA, len(np.unique(ses_a))))
print("segments of Figure 6c per session: " + ", ".join("session %d: %d" % (s, n) for s, n in ANK.groupby("session").size().items()))
B_st = SEG[(SEG.robot == "B") & (SEG.stance != "")]
print("stance by the rule of Section 3.6, all segments of robot B with a standing phase: %d deep, %d shallow" % ((B_st.stance == "deep").sum(), (B_st.stance == "shallow").sum()))
f7 = os.path.join(HERE, "paper_fig7_stance_summary.csv")
if os.path.exists(f7):
    s7 = pd.read_csv(f7, index_col=0); print("   paper_fig7_stance_summary.csv (20_paper_figures.py): %d deep, %d shallow" % (s7.loc["deep", "n"], s7.loc["shallow", "n"]))

# signs of the product term, rule of 41_thermal_statistics.py (part B gives the details)
SIGN, SIGN_SLOPE = {}, {}
for m in ANKLES:
    SIGN_SLOPE[m] = np.polyfit(ANK[m + "|all|prod"], ANK[m + "|all|T1"] - ANK[m + "|all|T2"], 1)[0]; SIGN[m] = float(np.sign(SIGN_SLOPE[m]))
SIGN_SLOPE["waist"] = np.polyfit(LONG["waist|all|prod"], LONG["waist|rate1"] - LONG["waist|rate2"], 1)[0]; SIGN["waist"] = float(np.sign(SIGN_SLOPE["waist"]))
def motor_losses(tab, m, fs="all"):
    """Loss of motor 1 and motor 2 by the relations of Section 2.4, equal split per motor, predicted difference motor 1 minus motor 2 (W)."""
    half = tab[f"{m}|{fs}|total"].values / 2; x = SIGN[m] * tab[f"{m}|{fs}|prod"].values
    return half + x, half - x, half, 2 * x

# ================================================================== A. ankle motors: temperature difference against predicted loss difference
section("A. Ankle motors (data of Figure 6c): difference of the mean temperatures of the two motors against the predicted difference of their losses")
deep_s36 = (ANK.stance == "deep").values
deep_all = (ANK.ankle_angle_all_frames_deg < np.degrees(STANCE_ANGLE)).values
hot_left = (np.maximum(ANK["left_ankle|all|T1"], ANK["left_ankle|all|T2"]) > T_HOT).values
segs = []
for m in ANKLES:
    l1, l2, half, dl = motor_losses(ANK, m)
    segs.append(pd.DataFrame({"segment_no": ANK.no, "date": ANK.date, "segment": ANK.segment, "session": ANK.session, "action": ANK.action, "frames": ANK.frames, "ankle": NAME[m],
        "deep_stance_rule_of_section_3_6": deep_s36.astype(int), "deep_by_mean_ankle_angle_of_all_frames": deep_all.astype(int), "left_ankle_motor_above_80_degC": hot_left.astype(int),
        "ankle_pitch_angle_standing_frames_deg": ANK.ankle_angle_standing_deg, "ankle_pitch_angle_all_frames_deg": ANK.ankle_angle_all_frames_deg,
        "mean_pitch_torque_Nm": ANK[m + "|all|pitch_torque_Nm"], "mean_roll_torque_Nm": ANK[m + "|all|roll_torque_Nm"], "total_loss_of_the_ankle_W": ANK[m + "|all|total"],
        "sign_of_product_term_for_motor_1": SIGN[m], "loss_motor_1_W": l1, "loss_motor_2_W": l2, "loss_per_motor_equal_split_W": half, "predicted_loss_difference_motor_1_minus_2_W": dl,
        "temperature_motor_1_degC": ANK[m + "|all|T1"], "temperature_motor_2_degC": ANK[m + "|all|T2"], "temperature_difference_motor_1_minus_2_K": ANK[m + "|all|T1"] - ANK[m + "|all|T2"],
        "heating_rate_motor_1_K_per_s": ANK[m + "|rate1"], "heating_rate_motor_2_K_per_s": ANK[m + "|rate2"],
        "temperature_change_within_the_segment_motor_1_K": ANK[m + "|change1"], "temperature_change_within_the_segment_motor_2_K": ANK[m + "|change2"]}))
ASEG = save(pd.concat(segs).sort_values(["segment_no", "ankle"]).reset_index(drop=True), "pair_checks_ankle_segments.csv")
f6 = os.path.join(HERE, "figure6_ankle_temperature.csv")
if os.path.exists(f6):
    F6 = pd.read_csv(f6); F6["ankle"] = F6.ankle.str.replace("_", " "); c = ASEG.merge(F6, on=["segment_no", "ankle"], how="outer", indicator=True)
    print("check against figure6_ankle_temperature.csv: %d rows here, %d there, %d in both; largest difference of the predicted loss difference %.1e W, of the temperature difference %.1e K" % (
        len(ASEG), len(F6), (c._merge == "both").sum(), (c.predicted_loss_difference_motor_1_minus_2_W - c.difference_loss_W).abs().max(), (c.temperature_difference_motor_1_minus_2_K - c.difference_temperature_K).abs().max()))

def ankle_row(m, subset, definition, keep, mode="segments"):
    """One row of the result table. mode: 'segments' (pooled), 'removed' (session means removed), 'session means' (one point per session)."""
    l1, l2, half, dl = motor_losses(ANK, m); x = dl[keep]; y = (ANK[m + "|all|T1"] - ANK[m + "|all|T2"]).values[keep]; L = ANK[m + "|all|total"].values[keep]; ses = ses_a[keep]
    row = {"ankle": NAME[m], "subset": subset, "definition_of_the_subset": definition, "n_segments": int(keep.sum()), "n_sessions": len(np.unique(ses))}
    xr, yr, Lr = x, y, L
    if mode == "removed": xr, yr, Lr = centred(x, ses), centred(y, ses), centred(L, ses)
    if mode == "session means": xr, yr, Lr = [pd.Series(v).groupby(ses).mean().values for v in (x, y, L)]
    r_, sl, ic = wline(xr, yr); row.update({"n_points": len(xr), "correlation": r_, "slope_K_per_W": sl, "intercept_K": np.nan if mode == "removed" else ic})
    if mode != "session means":
        lo, hi, lo_a, hi_a = session_intervals(lambda w: np.array(wline(xr, yr, w)[:2]), ses)
        row.update({"correlation_" + LO: lo[0], "correlation_" + HI: hi[0], "slope_" + LO: lo[1], "slope_" + HI: hi[1],
                    "correlation_" + LO_A: lo_a[0], "correlation_" + HI_A: hi_a[0], "slope_" + LO_A: lo_a[1], "slope_" + HI_A: hi_a[1]})
    row.update({"predicted_loss_difference_lowest_W": x.min(), "predicted_loss_difference_highest_W": x.max(), "temperature_difference_lowest_K": y.min(), "temperature_difference_highest_K": y.max()})
    if mode == "segments":
        row.update({"segments_with_positive_predicted_difference": int((x > 0).sum()), "of_these_with_positive_temperature_difference": int(((x > 0) & (y > 0)).sum()),
                    "segments_with_negative_predicted_difference": int((x < 0).sum()), "of_these_with_negative_temperature_difference": int(((x < 0) & (y < 0)).sum())})
    if len(xr) >= 6 and np.ptp(xr) > 0:                # second regressor: total loss of the ankle (unequal cooling of the two motors would act through it)
        c2 = np.linalg.lstsq(np.column_stack([xr, Lr, np.ones(len(xr))]), yr, rcond=None)[0]
        row.update({"slope_K_per_W_with_total_loss_as_second_regressor": c2[0], "coefficient_of_the_total_loss_K_per_W": c2[1], "correlation_of_predicted_difference_with_total_loss": np.corrcoef(xr, Lr)[0, 1]})
    return row
every = np.ones(NA, bool); rows = []
D36 = "stance by the mean ankle pitch angle over the standing frames, threshold %.1f rad (Section 3.6)" % STANCE_ANGLE
DAL = "mean ankle pitch angle over all frames of the segment, threshold %.1f rad" % STANCE_ANGLE
DHT = "a motor of the left ankle above %.0f degC on average (Section 3.5)" % T_HOT
for m in ANKLES:
    rows.append(ankle_row(m, "all segments", "robot B without locomotion, at least %d frames (Figure 6c)" % MIN_FRAMES, every))
    rows.append(ankle_row(m, "deep stance", D36, deep_s36)); rows.append(ankle_row(m, "other segments", D36, ~deep_s36))
    rows.append(ankle_row(m, "all segments, session means removed", "session mean of both differences subtracted", every, "removed"))
    rows.append(ankle_row(m, "session means, one point per session", "mean of both differences per session", every, "session means"))
    for s in np.unique(ses_a): rows.append(ankle_row(m, "session %d" % s, "segments of this session", ses_a == s))
    rows.append(ankle_row(m, "other division: deep by the angle over all frames", DAL, deep_all)); rows.append(ankle_row(m, "other division: the remaining segments (angle over all frames)", DAL, ~deep_all))
    rows.append(ankle_row(m, "other division: left-ankle motor above %.0f degC" % T_HOT, DHT, hot_left)); rows.append(ankle_row(m, "other division: the remaining segments (no left-ankle motor above %.0f degC)" % T_HOT, DHT, ~hot_left))
AT = save(pd.DataFrame(rows), "pair_checks_ankle_temperature.csv")
print("number of segments in the deep stance: %d by the rule of Section 3.6, %d by the angle over all frames, %d with a left-ankle motor above %.0f degC (in all three: %d)" % (
    deep_s36.sum(), deep_all.sum(), hot_left.sum(), T_HOT, (deep_s36 & deep_all & hot_left).sum()))
print("deep-stance segments (rule of Section 3.6) per session: " + ", ".join("session %d: %d of %d" % (s, deep_s36[ses_a == s].sum(), (ses_a == s).sum()) for s in np.unique(ses_a)))
sh = AT[["ankle", "subset", "n_segments", "n_sessions", "correlation", "slope_K_per_W", "intercept_K", "correlation_" + LO, "correlation_" + HI, "slope_" + LO, "slope_" + HI,
         "predicted_loss_difference_lowest_W", "predicted_loss_difference_highest_W"]].copy()
sh.columns = ["ankle", "subset", "segments", "sessions", "r", "slope K/W", "intercept K", "r low", "r high", "slope low", "slope high", "pred. diff. lowest W", "highest W"]
print("\ncorrelation r, slope and intercept, with 95%% intervals from %d resamples of whole sessions (seed %d):" % (N_SES, SEED_SES)); print(sh.round(3).to_string(index=False))
sh = AT[["ankle", "subset", "correlation_" + LO_A, "correlation_" + HI_A, "slope_" + LO_A, "slope_" + HI_A]].dropna()
sh.columns = ["ankle", "subset", "r low", "r high", "slope low", "slope high"]
print("\nthe same intervals over all possible resamples of the sessions (no seed):"); print(sh.round(3).to_string(index=False))
sh = AT[AT.segments_with_positive_predicted_difference.notna() & AT.subset.isin(["all segments", "deep stance", "other segments"])][["ankle", "subset", "segments_with_positive_predicted_difference",
        "of_these_with_positive_temperature_difference", "segments_with_negative_predicted_difference", "of_these_with_negative_temperature_difference"]]
sh.columns = ["ankle", "subset", "predicted > 0", "of these temperature diff. > 0", "predicted < 0", "of these temperature diff. < 0"]
print("\nsign of the predicted loss difference (motor 1 minus motor 2) and of the temperature difference, number of segments:"); print(sh.astype({c: int for c in sh.columns[2:]}).to_string(index=False))
sh = AT[AT.subset.isin(["all segments", "all segments, session means removed"])][["ankle", "subset", "slope_K_per_W", "slope_K_per_W_with_total_loss_as_second_regressor", "coefficient_of_the_total_loss_K_per_W",
        "correlation_of_predicted_difference_with_total_loss"]]
sh.columns = ["ankle", "subset", "slope alone K/W", "slope with total loss K/W", "coefficient of total loss K/W", "r(predicted difference, total loss)"]
print("\ntemperature difference on the predicted loss difference and the total loss of the ankle (two regressors):"); print(sh.round(3).to_string(index=False))

# ================================================================== B. sign of the product term
section("B. Sign of the product term for the motor reported under the pitch index, one sign for each mechanism")
SG = []
def put(mech, quantity, value, unit="", n=np.nan, ci=None):
    r = dict(mechanism=mech, quantity=quantity, value=value, unit=unit, n=n)
    if ci is not None: r.update({LO: ci[0], HI: ci[1], LO_A: ci[2], HI_A: ci[3]})
    SG.append(r)
f6h = os.path.join(HERE, "figure6_motor_heating.csv"); stored = {}
if os.path.exists(f6): stored.update({m: float(F6[F6.ankle == NAME[m]].pitch_cross_sign.iloc[0]) for m in ANKLES if F6[F6.ankle == NAME[m]].pitch_cross_sign.nunique() == 1})
if os.path.exists(f6h):
    H6 = pd.read_csv(f6h); H6 = H6[(H6.group == "waist") & (H6.channel == "waist_pitch")].set_index("segment_no").signed_cross_term_W.reindex(LONG.no.values).values
    k = np.isfinite(H6) & (np.abs(LONG["waist|all|prod"].values) > 1e-9); ratio = H6[k] / LONG["waist|all|prod"].values[k]
    if len(ratio) and np.allclose(np.abs(ratio), 1, atol=1e-6) and len(np.unique(np.sign(ratio))) == 1: stored["waist"] = float(np.sign(ratio[0]))
def sign_block(m, tab, what, unit, d_main):
    """Rows on the sign of one mechanism; returns the slope that each session gives on its own."""
    x = tab[m + "|all|prod"].values; ses = tab.session.values
    put(NAME[m], "sign of the product term for the motor under the pitch index, from all segments of the comparison", SIGN[m], "", len(tab))
    put(NAME[m], "quantity compared: difference between the two motors (pitch index minus roll index) of the " + what, np.nan, "", len(tab))
    lo, hi, lo_a, hi_a = session_intervals(lambda w: np.array([wline(x, d_main, w)[1]]), ses)
    put(NAME[m], "slope of that difference against the unsigned product term (its sign is the sign chosen)", SIGN_SLOPE[m], unit, len(tab), (lo[0], hi[0], lo_a[0], hi_a[0]))
    put(NAME[m], "correlation of that difference with the unsigned product term", np.corrcoef(x, d_main)[0, 1], "", len(tab))
    if m in stored: put(NAME[m], "sign stored with the data of Figure 6 (constant PITCH_SIGN of 36_figure6_temperature.py)", stored[m])
    own = {s: np.polyfit(x[ses == s], d_main[ses == s], 1)[0] for s in np.unique(ses) if (ses == s).sum() >= 3 and np.ptp(x[ses == s]) > 0}
    put(NAME[m], "sessions with at least 3 segments", len(own)); put(NAME[m], "of these, sessions whose own slope has the same sign", int(sum(np.sign(v) == SIGN[m] for v in own.values())))
    return own
own_sign = {}
for m in ANKLES:
    dT = (ANK[m + "|all|T1"] - ANK[m + "|all|T2"]).values; dr = (ANK[m + "|rate1"] - ANK[m + "|rate2"]).values; x = ANK[m + "|all|prod"].values; dP = 2 * SIGN[m] * x
    own_sign[m] = sign_block(m, ANK, "mean temperatures of the segment", "K/W", dT)
    # the other quantity: heating rates of the two motors. Alone, and with the temperature difference as cooling term (form of Eq. (5) for the difference of the two motors)
    put(NAME[m], "sign from the heating rates alone (slope of the difference of the heating rates against the unsigned product term)", float(np.sign(np.polyfit(x, dr, 1)[0])), "", NA)
    put(NAME[m], "correlation of the difference of the heating rates with the predicted loss difference", np.corrcoef(dP, dr)[0, 1], "", NA)
    X2 = np.column_stack([dP, dT, np.ones(NA)])
    def rate_fit(w):
        c = wreg(X2, dr, w); return np.array([c[0], -c[1], c[0] / -c[1] if c[1] != 0 else np.nan])
    est = rate_fit(np.ones(NA)); ci = session_intervals(rate_fit, ses_a); res = dr - X2 @ wreg(X2, dr, np.ones(NA)); HR = "difference of the heating rates on the predicted loss difference and the temperature difference: "
    put(NAME[m], "sign from the heating rates with the temperature difference of the two motors as second regressor (cooling term of Eq. (5))", float(np.sign(est[0]) * SIGN[m]), "", NA)
    put(NAME[m], HR + "coefficient of the predicted loss difference", est[0], "K/J", NA, [v[0] for v in ci])
    put(NAME[m], HR + "cooling coefficient (minus the coefficient of the temperature difference)", est[1], "1/s", NA, [v[1] for v in ci])
    put(NAME[m], HR + "ratio of the two coefficients (temperature difference per watt at equilibrium)", est[2], "K/W", NA, [v[2] for v in ci])
    put(NAME[m], HR + "R2", 1 - (res ** 2).sum() / ((dr - dr.mean()) ** 2).sum(), "", NA)
    for i_, lab in [(1, "pitch"), (2, "roll")]:        # how far the motors are from a steady temperature inside a segment
        ch = ANK[m + "|change%d" % i_].abs().values; CH = "change of the reported temperature between the first and the last %d frames of a segment, motor under the %s index: " % (END_FRAMES, lab)
        put(NAME[m], CH + "mean of the absolute values", ch.mean(), "K", NA); put(NAME[m], CH + "largest absolute value", ch.max(), "K", NA)
xw = LONG["waist|all|prod"].values; dTw = (LONG["waist|all|T1"] - LONG["waist|all|T2"]).values
own_sign["waist"] = sign_block("waist", LONG, "heating rates", "K/J", (LONG["waist|rate1"] - LONG["waist|rate2"]).values)
put("waist", "sign from the mean temperatures of the segment (slope of the temperature difference against the unsigned product term)", float(np.sign(np.polyfit(xw, dTw, 1)[0])), "", len(LONG))
put("waist", "correlation of the temperature difference with the unsigned product term", np.corrcoef(xw, dTw)[0, 1], "", len(LONG))
# left and right ankle: are the two signs mirror images? Directions of the joint axes from the joint angles (the package holds no description of the robot)
for m in ANKLES:
    l1, l2, half, dl = motor_losses(ANK, m); dT = (ANK[m + "|all|T1"] - ANK[m + "|all|T2"]).values
    for lab, k in [("all %d segments" % NA, every), ("deep stance", deep_s36)]:
        put(NAME[m], "mean pitch torque, " + lab, ANK[m + "|all|pitch_torque_Nm"].values[k].mean(), "N m", int(k.sum())); put(NAME[m], "mean roll torque, " + lab, ANK[m + "|all|roll_torque_Nm"].values[k].mean(), "N m", int(k.sum()))
        put(NAME[m], "segments with a negative mean roll torque, " + lab, int((ANK[m + "|all|roll_torque_Nm"].values[k] < 0).sum()), "", int(k.sum()))
        put(NAME[m], "mean roll angle, " + lab, ANK[m + "|all|roll_angle_deg"].values[k].mean(), "deg", int(k.sum()))
        put(NAME[m], "segments in which the relations of Section 2.4 give the larger loss to the motor under the roll index, " + lab, int((dl[k] < 0).sum()), "", int(k.sum()))
        put(NAME[m], "segments in which the motor under the roll index is the hotter one, " + lab, int((dT[k] < 0).sum()), "", int(k.sum()))
robB = (df.robot.values == "B") & (df.fsm != 1).values; loco = df.action.isin(g.LOCO).values; LR = "left and right ankle"; axis_r = {}
for lab, k in [("segments without locomotion", robB & ~loco), ("locomotion segments", robB & loco)]:
    d_ = df[k]; cen = lambda c: (d_[c] - d_.groupby("segid")[c].transform("mean")).values
    for nm, a_, b_ in [("pitch", PAIRS["left_ankle"][0], PAIRS["right_ankle"][0]), ("roll", PAIRS["left_ankle"][1], PAIRS["right_ankle"][1])]:
        axis_r[(nm, lab)] = np.corrcoef(cen(f"q{a_}"), cen(f"q{b_}"))[0, 1]
        put(LR, "correlation between the %s angles of the left and the right ankle inside the segments (segment means removed), robot B, %s" % (nm, lab), axis_r[(nm, lab)], "", int(k.sum()))
same_axis = all(v > 0 for (nm, lab), v in axis_r.items() if nm == "roll")                                   # both roll joints turn the same way when the body sways
opposite_means = ANK["left_ankle|all|roll_angle_deg"].mean() * ANK["right_ankle|all|roll_angle_deg"].mean() < 0     # and their mean angles have opposite signs, as in a posture symmetric about the sagittal plane
opposite_torques = ANK["left_ankle|all|roll_torque_Nm"].mean() * ANK["right_ankle|all|roll_torque_Nm"].mean() < 0
put(LR, "roll axes of the two ankles point the same way (1 = yes: the roll angles move together inside the segments)", int(same_axis))
put(LR, "mean roll angles of the two ankles have opposite signs (1 = yes)", int(opposite_means)); put(LR, "mean roll torques of the two ankles have opposite signs (1 = yes)", int(opposite_torques))
put(LR, "product of the signs chosen for the left and the right ankle (-1 = opposite signs)", SIGN["left_ankle"] * SIGN["right_ankle"])
mirror = (SIGN["left_ankle"] * SIGN["right_ankle"] == (-1 if same_axis else 1))
put(LR, "the two signs are mirror images of each other (1 = yes; with roll axes pointing the same way a mirror-image load has the opposite roll torque, so the signs must be opposite)", int(mirror))
SGT = save(pd.DataFrame(SG), "pair_checks_product_sign.csv")
for mech, x in SGT.groupby("mechanism", sort=False):
    print("  " + mech)
    for r in x.to_dict("records"):
        val = "" if pd.isna(r["value"]) else ("%.4g %s" % (r["value"], r["unit"])).strip()
        ci = "" if pd.isna(r[LO]) else "  [sessions resampled: %.3g to %.3g; all possible resamples: %.3g to %.3g]" % (r[LO], r[HI], r[LO_A], r[HI_A])
        print("     %s%s%s%s" % (r["quantity"], ": " + val if val else "", "" if pd.isna(r["n"]) else "  (n = %d)" % r["n"], ci))
print("  slope of each session on its own (sign times slope; positive = same sign as chosen):")
for m in ["left_ankle", "right_ankle", "waist"]:
    print("     %-12s %s" % (NAME[m], ", ".join("session %d: %+.3g" % (s, SIGN[m] * v) for s, v in own_sign[m].items())) + ("  K/J" if m == "waist" else "  K/W"))

# ================================================================== C. ankle loads in the deep stance
section("C. Ankle torques and modelled losses by stance (W; losses with k_j = 1)")
def load_rows(tab, keep, segment_set, frame_set):
    fs = "all" if frame_set.startswith("all") else "standing"; out = []
    for m in ANKLES:
        x = tab[keep]; l1, l2, half, dl = motor_losses(x, m, fs); T1, T2, tot = x[f"{m}|{fs}|T1"].mean(), x[f"{m}|{fs}|T2"].mean(), x[f"{m}|{fs}|total"].mean()
        out.append({"segment_set": segment_set, "frames": frame_set, "ankle": NAME[m], "n_segments": len(x), "n_sessions": x.session.nunique(),
                    "mean_pitch_angle_deg": x[f"{m}|{fs}|pitch_angle_deg"].mean(), "mean_roll_angle_deg": x[f"{m}|{fs}|roll_angle_deg"].mean(),
                    "mean_pitch_torque_Nm": x[f"{m}|{fs}|pitch_torque_Nm"].mean(), "mean_roll_torque_Nm": x[f"{m}|{fs}|roll_torque_Nm"].mean(),
                    "total_loss_of_the_ankle_W": tot, "part_from_pitch_torque_W": x[f"{m}|{fs}|loss_pitch"].mean(), "part_from_roll_torque_W": x[f"{m}|{fs}|loss_roll"].mean(),
                    "loss_motor_under_pitch_index_W": l1.mean(), "loss_motor_under_roll_index_W": l2.mean(), "loss_per_motor_equal_split_W": half.mean(),
                    "loss_difference_pitch_index_minus_roll_index_W": dl.mean(), "larger_over_smaller_motor_loss": max(l1.mean(), l2.mean()) / min(l1.mean(), l2.mean()),
                    "temperature_motor_under_pitch_index_degC": T1, "temperature_motor_under_roll_index_degC": T2, "temperature_difference_pitch_index_minus_roll_index_K": T1 - T2,
                    "temperature_difference_per_watt_of_loss_difference_K_per_W": (T1 - T2) / dl.mean(), "temperature_difference_per_watt_of_total_loss_K_per_W": (T1 - T2) / tot})
    return out
F6C = "segments of Figure 6c"; rows = []
for fr in ["all frames of the segment", "standing frames only"]:
    rows += load_rows(ANK, deep_s36, F6C + ", deep stance (rule of Section 3.6)", fr); rows += load_rows(ANK, ~deep_s36, F6C + ", other segments (rule of Section 3.6)", fr)
rows += load_rows(ANK, deep_all, F6C + ", other division: deep by the angle over all frames", "all frames of the segment")
rows += load_rows(ANK, hot_left, F6C + ", other division: left-ankle motor above %.0f degC" % T_HOT, "all frames of the segment")
rows += load_rows(ANK, every, F6C + ", all", "all frames of the segment")
rows += load_rows(B_st, (B_st.stance == "deep").values, "all segments of robot B with a standing phase, deep stance (Section 3.6)", "standing frames only")
rows += load_rows(B_st, (B_st.stance == "shallow").values, "all segments of robot B with a standing phase, shallow stance (Section 3.6)", "standing frames only")
CT = save(pd.DataFrame(rows), "pair_checks_deep_stance_loads.csv")
sh = CT[["segment_set", "frames", "ankle", "n_segments", "mean_pitch_torque_Nm", "mean_roll_torque_Nm", "total_loss_of_the_ankle_W", "loss_motor_under_pitch_index_W", "loss_motor_under_roll_index_W",
         "loss_per_motor_equal_split_W", "loss_difference_pitch_index_minus_roll_index_W", "temperature_motor_under_pitch_index_degC", "temperature_motor_under_roll_index_degC"]].copy()
sh.columns = ["segment set", "frames", "ankle", "n", "pitch N m", "roll N m", "total W", "motor 1 W", "motor 2 W", "equal split W", "difference W", "T motor 1 degC", "T motor 2 degC"]
print("motor 1 = reported under the pitch index, motor 2 = under the roll index; means over the segments of the per-segment means"); print(sh.round(2).to_string(index=False))
d_ = CT[(CT.segment_set == F6C + ", deep stance (rule of Section 3.6)") & (CT.frames == "all frames of the segment")].set_index("ankle"); L_, R_ = d_.loc["left ankle"], d_.loc["right ankle"]
print("deep stance (rule of Section 3.6), all frames, left | right ankle:")
print("   pitch angle %.1f | %.1f deg; roll angle %.1f | %.1f deg; pitch torque %.1f | %.1f N m; roll torque %.2f | %.2f N m; total loss %.1f | %.1f W" % (L_.mean_pitch_angle_deg, R_.mean_pitch_angle_deg,
      L_.mean_roll_angle_deg, R_.mean_roll_angle_deg, L_.mean_pitch_torque_Nm, R_.mean_pitch_torque_Nm, L_.mean_roll_torque_Nm, R_.mean_roll_torque_Nm, L_.total_loss_of_the_ankle_W, R_.total_loss_of_the_ankle_W))
print("   loss difference between the two motors %.1f | %.1f W; temperature difference %.1f | %.1f K" % (L_.loss_difference_pitch_index_minus_roll_index_W, R_.loss_difference_pitch_index_minus_roll_index_W,
      L_.temperature_difference_pitch_index_minus_roll_index_K, R_.temperature_difference_pitch_index_minus_roll_index_K))
print("   temperature difference per watt of predicted loss difference %.2f | %.2f K/W; per watt of total loss of the ankle %.2f | %.2f K/W" % (L_.temperature_difference_per_watt_of_loss_difference_K_per_W,
      R_.temperature_difference_per_watt_of_loss_difference_K_per_W, L_.temperature_difference_per_watt_of_total_loss_K_per_W, R_.temperature_difference_per_watt_of_total_loss_K_per_W))

# ================================================================== D. waist motors: Eq. (5) with the product term
section("D. Waist motors: heating rate on the modelled loss, Eq. (5), with the product term added with a free coefficient")
NL = len(LONG); ses_w = LONG.session.values
half_w = LONG["waist|all|total"].values / 2; cross_w = SIGN["waist"] * LONG["waist|all|prod"].values
RATE2 = LONG[["waist|rate1", "waist|rate2"]].values; TEMP2 = LONG[["waist|all|T1", "waist|all|T2"]].values       # columns: motor under the pitch index, motor under the roll index
def stack(keep, mode="kept"):
    """Rows of the regression (motor 1 of every segment, then motor 2): heating rate, equal-split loss, signed product term, mean temperature, session, and per segment
       the difference of the heating rates and the predicted difference of the losses. mode 'session': session means removed; 'session and motor': removed per motor."""
    y = np.r_[RATE2[keep, 0], RATE2[keep, 1]]; h = np.r_[half_w[keep], half_w[keep]]; c = np.r_[cross_w[keep], -cross_w[keep]]; tm = np.r_[TEMP2[keep, 0], TEMP2[keep, 1]]
    s = np.r_[ses_w[keep], ses_w[keep]]; d = RATE2[keep, 0] - RATE2[keep, 1]; x = 2 * cross_w[keep]; sd = ses_w[keep]
    if mode == "session": y, h, c, tm = [centred(v, s) for v in (y, h, c, tm)]
    if mode == "session and motor":
        key = s * 2 + np.r_[np.zeros(keep.sum(), int), np.ones(keep.sum(), int)]; y, h, c, tm = [centred(v, key) for v in (y, h, c, tm)]
    if mode != "kept": d, x = centred(d, sd), centred(x, sd)
    return y, h, c, tm, s, d, x, sd
def eq5w(cols, y, tm, w):
    """Eq. (5) by least squares with rows entering w times: rate = a * loss (one or two columns) - c * temperature + d. Returns the coefficients and R2."""
    X = np.column_stack(cols + [tm, np.ones(len(y))]); c = wreg(X, y, w)
    my = (w * y).sum() / w.sum(); sst = (w * (y - my) ** 2).sum()
    return c, 1 - (w * (y - X @ c) ** 2).sum() / sst if sst > 0 else np.nan
STATS = ["heating_coefficient_equal_split_K_per_J", "R2_equal_split", "heating_coefficient_with_product_term_K_per_J", "product_term_relative_to_predicted_size", "R2_with_product_term"]
def waist_fit(y, h, c, tm, w):
    c0, r0 = eq5w([h], y, tm, w); c1, r1 = eq5w([h, c], y, tm, w)
    return np.array([c0[0], r0, c1[0], c1[1] / c1[0] if c1[0] != 0 else np.nan, r1])
def waist_row(subset, keep, mode="kept", intervals=True):
    y, h, c, tm, s, d, x, sd = stack(keep, mode); n = int(keep.sum())
    row = {"subset": subset, "n_segments": n, "n_motor_segments": 2 * n, "n_sessions": len(np.unique(sd)), "largest_equal_split_loss_per_motor_W": half_w[keep].max(),
           "standard_deviation_of_the_product_term_W": cross_w[keep].std(ddof=1) if n > 1 else np.nan}
    if n < MIN_SEG_SESSION: return row
    row.update(dict(zip(STATS, waist_fit(y, h, c, tm, np.ones(len(y)))))); r_, sl, _ = wline(x, d)
    row.update({"slope_of_heating_rate_difference_against_predicted_loss_difference_K_per_J": sl, "correlation_of_heating_rate_difference_with_predicted_loss_difference": r_})
    if intervals:
        lo, hi, lo_a, hi_a = session_intervals(lambda w: waist_fit(y, h, c, tm, w), s); lo2, hi2, lo2a, hi2a = session_intervals(lambda w: np.array(wline(x, d, w)[:2]), sd)
        for i, nm in enumerate(STATS): row.update({nm + "_" + LO: lo[i], nm + "_" + HI: hi[i], nm + "_" + LO_A: lo_a[i], nm + "_" + HI_A: hi_a[i]})
        row.update({"slope_of_difference_" + LO: lo2[1], "slope_of_difference_" + HI: hi2[1], "slope_of_difference_" + LO_A: lo2a[1], "slope_of_difference_" + HI_A: hi2a[1]})
    return row
allw = np.ones(NL, bool); order = np.argsort(-half_w, kind="stable"); top = order[:2]; top_mask = np.zeros(NL, bool); top_mask[top] = True
top_sessions = np.unique(ses_w[top]); rows = [waist_row("all segments", allw), waist_row("all segments, session means removed", allw, "session"),
                                              waist_row("all segments, means removed per session and per motor", allw, "session and motor")]
rows.append(waist_row("without the two segments of the four points", ~top_mask))
rows.append(waist_row("without session %s (the session of the four points)" % " and ".join(str(s) for s in top_sessions), ~np.isin(ses_w, top_sessions)))
for s in np.unique(ses_w): rows.append(waist_row("session %d" % s, ses_w == s, intervals=False))
WT = save(pd.DataFrame(rows), "pair_checks_waist_heating.csv")
print("segments: %d from %d sessions; sign of the product term for the motor under the pitch index: %+d" % (NL, len(np.unique(ses_w)), SIGN["waist"]))
sh = WT[["subset", "n_segments", "n_sessions", "standard_deviation_of_the_product_term_W", "largest_equal_split_loss_per_motor_W"] + STATS + ["slope_of_heating_rate_difference_against_predicted_loss_difference_K_per_J",
         "correlation_of_heating_rate_difference_with_predicted_loss_difference"]].copy()
sh.columns = ["subset", "segments", "sessions", "sd product term W", "largest equal split W", "a equal split K/J", "R2 equal split", "a with term K/J", "term / predicted", "R2 with term", "difference slope K/J", "difference r"]
print(sh.round(3).to_string(index=False))
print("\n95%% intervals with whole sessions resampled (%d resamples, seed %d | all possible resamples):" % (N_SES, SEED_SES))
for r in WT[WT["R2_equal_split_" + LO].notna()].to_dict("records"):
    print("  " + r["subset"])
    for nm, lab in zip(STATS + ["slope_of_difference"], ["heating coefficient, equal split (K/J)", "R2, equal split", "heating coefficient with the product term (K/J)",
                                                         "product term relative to the predicted size", "R2 with the product term", "slope of the heating-rate difference (K/J)"]):
        print("     %-50s %.3f to %.3f | %.3f to %.3f" % (lab, r[nm + "_" + LO], r[nm + "_" + HI], r[nm + "_" + LO_A], r[nm + "_" + HI_A]))
# the four points: both motors of the two segments with the largest equal-split loss, and the next segment for comparison
y, h, c, tm, s, d, x, sd = stack(allw); c0, _ = eq5w([h], y, tm, np.ones(len(y))); c1, _ = eq5w([h, c], y, tm, np.ones(len(y))); rows = []
for rank, i in enumerate(order[:3]):
    for k_, lab in enumerate(["motor under the pitch index", "motor under the roll index"]):
        cr = cross_w[i] * (1 if k_ == 0 else -1)
        rows.append({"rank_of_the_segment_by_equal_split_loss": rank + 1, "one_of_the_four_points": int(rank < 2), "segment_no": int(LONG.no[i]), "date": LONG.date[i], "segment": LONG.segment[i], "robot": LONG.robot[i],
                     "session": int(LONG.session[i]), "action": LONG.action[i], "motor": lab, "heating_rate_K_per_s": RATE2[i, k_], "loss_equal_split_W": half_w[i], "signed_product_term_W": cr,
                     "loss_single_motor_W": half_w[i] + cr, "mean_temperature_degC": TEMP2[i, k_], "mean_waist_pitch_torque_Nm": LONG["waist|all|pitch_torque_Nm"][i], "mean_waist_roll_torque_Nm": LONG["waist|all|roll_torque_Nm"][i],
                     "heating_rate_fitted_equal_split_K_per_s": c0[0] * half_w[i] + c0[1] * TEMP2[i, k_] + c0[2], "heating_rate_fitted_with_product_term_K_per_s": c1[0] * half_w[i] + c1[1] * cr + c1[2] * TEMP2[i, k_] + c1[3]})
FP = save(pd.DataFrame(rows), "pair_checks_waist_four_points.csv"); four = FP[FP.one_of_the_four_points == 1]
print("\nthe four points (both motors of the two segments with the largest equal-split loss) and the next segment:")
print(FP.drop(columns=["rank_of_the_segment_by_equal_split_loss", "date", "mean_temperature_degC", "mean_waist_pitch_torque_Nm", "mean_waist_roll_torque_Nm"]).round(3).to_string(index=False))
print("four points: heating rate %.2f to %.2f K/s, equal-split loss %.1f to %.1f W, single-motor loss %.1f to %.1f W; robot %s, session %s" % (four.heating_rate_K_per_s.min(), four.heating_rate_K_per_s.max(),
      four.loss_equal_split_W.min(), four.loss_equal_split_W.max(), four.loss_single_motor_W.min(), four.loss_single_motor_W.max(), "/".join(sorted(four.robot.unique())), "/".join(str(v) for v in sorted(four.session.unique()))))

# ================================================================== E. linkage ratios and the temperature of the arm motors
section("E. Linkage ratios of Section 3.1 with the arm coefficient referred to the temperature of the motors of the parallel mechanism")
segi = df.groupby("segid", sort=False).cumcount().values
T0 = pd.DataFrame(np.where((segi < 15)[:, None], T, np.nan)).groupby(df.segid.values).transform("mean").values       # reference temperature of k_j (Section 2.6), as in g1power.features
ARMJ = [j for j, t in enumerate(TYPE) if t in M["groups"]["N5020_arm"]]
COEF = {"ankle pitch": ("ankle_pitch", [PAIRS[m][0] for m in ANKLES], [PAIRS[m] for m in ANKLES]), "ankle roll": ("ankle_roll", [PAIRS[m][1] for m in ANKLES], [PAIRS[m] for m in ANKLES]),
        "waist pitch": ("waist_pitch", [PAIRS["waist"][0]], [PAIRS["waist"]]), "waist roll": ("waist_roll", [PAIRS["waist"][1]], [PAIRS["waist"]])}
cols = {}
for tn, TT in [("start", T0), ("frame", T)]:
    cols["arm|w"] = (tau[:, ARMJ] ** 2).sum(1); cols[f"arm|{tn}"] = (tau[:, ARMJ] ** 2 * TT[:, ARMJ]).sum(1)
    for nm, (grp, js, prs) in COEF.items():
        cols[f"{nm}|w"] = (tau[:, js] ** 2).sum(1); cols[f"{nm}|{tn}"] = sum(tau[:, j] ** 2 * TT[:, list(pr)].mean(1) for j, pr in zip(js, prs))      # temperature of the pair: mean of its two motors
W2 = pd.DataFrame(cols, index=df.index); meta_all, W2f = g.bms_align(df, W2); kfit = (meta_all.fsm != 1).values; W2f = W2f[kfit]; nd = (df.fsm != 1).values
def weighted_T(name, tn): return W2f[f"{name}|{tn}"].sum() / W2f[f"{name}|w"].sum(), W2.loc[nd, f"{name}|{tn}"].sum() / W2.loc[nd, f"{name}|w"].sum()
SETS = [("proposed model (temperature factor k_j)", M["b_group"], "start", "temperature at the start of the segment, the reference of k_j")]
fnt = os.path.join(ROOT, "model_variants", "g1_power_model_no_temperature.json")
if os.path.exists(fnt): SETS.append(("without the temperature factor (k_j = 1)", json.load(open(fnt, encoding="utf-8"))["b_group"], "frame", "temperature of the frame"))
else: print("model_variants/g1_power_model_no_temperature.json not found: only the coefficient set of the proposed model is evaluated")
rows = []
for set_name, B, tn, tdesc in SETS:
    bm = B["N5020_arm"]; Ta, Ta_fr = weighted_T("arm", tn)
    for nm, (grp, js, prs) in COEF.items():
        Tp, Tp_fr = weighted_T(nm, tn); dT = Tp - Ta; f = 1 + ALPHA * dT; al = np.sqrt(B[grp] / (2 * bm)); al_T = np.sqrt(B[grp] / (2 * bm * f))
        rows.append({"coefficient_set": set_name, "temperature_used": tdesc, "joint_space_coefficient": nm, "b_W_per_N2m2": B[grp], "b_arm_W_per_N2m2": bm,
                     "linkage_ratio_alpha_with_b_arm_as_fitted": al, "joint_torque_per_summed_or_differenced_motor_torque_as_fitted": 1 / (2 * al),
                     "torque_squared_weighted_temperature_of_the_pair_degC": Tp, "torque_squared_weighted_temperature_of_the_arm_motors_degC": Ta, "temperature_difference_pair_minus_arm_K": dT,
                     "temperature_coefficient_of_copper_per_K": ALPHA, "change_of_b_arm_at_the_temperature_of_the_pair_percent": 100 * (f - 1),
                     "linkage_ratio_alpha_at_the_temperature_of_the_pair": al_T, "change_of_alpha_percent": 100 * (al_T / al - 1),
                     "joint_torque_per_summed_or_differenced_motor_torque_at_the_temperature_of_the_pair": 1 / (2 * al_T), "change_of_the_torque_ratio_percent": 100 * (al / al_T - 1),
                     "temperature_of_the_pair_all_frames_degC": Tp_fr, "temperature_of_the_arm_motors_all_frames_degC": Ta_fr, "temperature_difference_all_frames_K": Tp_fr - Ta_fr})
ET = save(pd.DataFrame(rows), "pair_checks_linkage_ratio_temperature.csv")
print("rows of the fit: %d (fresh BMS samples outside the damping state); temperature coefficient of copper of the model: %.4f per K" % (len(W2f), ALPHA))
print("alpha = sqrt(b / (2 b_arm)); 'at T pair': b_arm multiplied by 1 + alpha_Cu (T pair - T arm); temperatures weighted with the squared torque over the rows of the fit")
for set_name, x in ET.groupby("coefficient_set", sort=False):
    print("  %s; %s" % (set_name, x.temperature_used.iloc[0]))
    sh = x[["joint_space_coefficient", "b_W_per_N2m2", "torque_squared_weighted_temperature_of_the_pair_degC", "torque_squared_weighted_temperature_of_the_arm_motors_degC", "temperature_difference_pair_minus_arm_K",
            "change_of_b_arm_at_the_temperature_of_the_pair_percent", "linkage_ratio_alpha_with_b_arm_as_fitted", "linkage_ratio_alpha_at_the_temperature_of_the_pair", "change_of_alpha_percent",
            "joint_torque_per_summed_or_differenced_motor_torque_as_fitted", "joint_torque_per_summed_or_differenced_motor_torque_at_the_temperature_of_the_pair", "temperature_difference_all_frames_K"]].copy()
    sh.columns = ["coefficient", "b", "T pair degC", "T arm degC", "difference K", "b_arm change %", "alpha", "alpha at T pair", "alpha change %", "torque ratio", "torque ratio at T pair", "difference, all frames K"]
    print(sh.round(4).to_string(index=False))
print("\nwritten to analysis/: pair_checks_ankle_temperature.csv, pair_checks_ankle_segments.csv, pair_checks_product_sign.csv, pair_checks_deep_stance_loads.csv, pair_checks_waist_heating.csv, "
      "pair_checks_waist_four_points.csv, pair_checks_linkage_ratio_temperature.csv")
