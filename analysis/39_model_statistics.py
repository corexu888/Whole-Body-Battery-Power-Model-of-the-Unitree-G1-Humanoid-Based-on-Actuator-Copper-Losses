"""Statistics of the fitted model that are quoted in Sections 2.4 and 3.1, in the Abstract and in Supplementary Note S2 of the article. Existing data only.
This script was written after the analysis, for the data package, to recompute the values of the article listed below from the released data and to store them. The numbers of
part A were in no script; those of parts B, C and E were only printed (26_review2_checks.py part E, 24_revision_analyses.py part 4, 17_finalize_v2.py), and this script computes
them in the same way. The range of part D was printed by 21_walking_phase_power.py, and the two statistics of part F follow from result files that the package already holds.
Items of the article (numbering of the revised article): Section 2.4, paragraphs "Braking" and "Parallel joints"; Supplementary Note S2, paragraph "Braking split by the sign of
the terminal power" (its last sentence); Section 3.1, the first, third and last paragraph below Table 3; Abstract (range of the mean power of a segment).
Result files, all in analysis/: terminal_power_statistics.csv (A), parallel_pair_temperature_check.csv (B), regressor_collinearity.csv (C), segment_power_range.csv (D),
damping_state_check.csv (E), coefficient_table_statistics.csv (F).
Scripts that must have run before: 01_load.py and 03_sessions_offsets.py, which write the caches analysis/frames.pkl and analysis/boot.pkl. Part F also reads three result files
that are part of the package: analysis/v2_coef_table.csv (17_finalize_v2.py), analysis/rev_coef_session_bootstrap.csv (24_revision_analyses.py, after script 17) and
model_variants/g1_power_model_no_temperature.json (37_fit_model_variants.py, after script 17). With the released package the two cache scripts are enough; to rebuild everything
from the telemetry the order is 01, 03, 17, 24, 37, 39. Run from the package folder: python analysis/39_model_statistics.py .
A Section 2.4, paragraph "Braking" (repeated in Supplementary Note S2): terminal power of every joint and frame, p_j = b_g tau_j^2 k_j + tau_j dq_j, at the coefficients of the proposed
  model fitted on all data. Share of the braking joint-frames (tau_j dq_j < 0) that have p_j > 0, and power at the terminals with p_j < 0, in locomotion and elsewhere.
  "Averages" is read as: in every frame the returned power -min(p_j, 0) is summed over the 29 joints, and this sum is averaged over all frames of the class, including the
  frames without a negative terminal. Main result: all frames outside the damping state, because p_j is defined for every joint and frame and needs no BMS sample (the
  frame set of the per-joint statistics of 26_review2_checks.py part G). Second reading, written as extra rows: only the frames that are rows of the fit (frames with a
  fresh BMS sample, Section 2.7); for locomotion it does not round to the printed values. The mean per negative terminal is written as an extra column.
                                                                                                                                                   -> terminal_power_statistics.csv
B Section 2.4, paragraph "Parallel joints": refit with the mean of the two motor temperatures for each parallel pair (both ankles, waist roll/pitch); change of every
  coefficient and of the errors on the four hold-out splits of Section 2.9 (splits as in 37_fit_model_variants.py): the mean absolute error, which the article quotes
  (changes of 0.0113, 0.0108, 0.0315 and 0.0253 W), and the largest error of a segment (-0.0004, 0.0139, 0.1256 and 0.2267 W).                    -> parallel_pair_temperature_check.csv
C Section 3.1: correlation between the copper-loss regressors over the rows of the fit and their variance inflation factors (diagonal of the inverse correlation matrix).
                                                                                                                                                   -> regressor_collinearity.csv
D Section 3.1 and Abstract: range of the mean power of a segment and the share of P0 in it, for three definitions of the mean: all frames of the segment (column P of
  analysis/segments.csv); all frames outside the damping state (printed by 21_walking_phase_power.py); the rows of the fit (Supplementary Table S1, Figure 3). The first
  two give 117.55 to 187.95 W, the third 117.66 to 189.64 W; the share of P0 is 56-90% with each of them.                                          -> segment_power_range.csv
E Section 3.1: BMS power in the zero-torque damping state against the proposed model, per robot. As in 17_finalize_v2.py: fresh BMS samples taken in the damping state
  (never rows of the fit), model output passed through the sensor response. Extra columns: all frames in the damping state with the model output of the frame itself,
  without the sensor response. Robot A was in this state for 10 s inside the squat segment. The frames of robot B are the 3.7 s after an aborted hug, in which the BMS
  reading still contains the hold, so only the columns with the sensor response are meaningful for robot B. (The eleven zero-torque recordings of robot B quoted in the
  same paragraph are the tests of Supplementary Note S1 and are not part of this script.)                                                          -> damping_state_check.csv
F Section 3.1, text below Table 3: change of each coefficient when the temperature factor is left out, and widening of the intervals when sessions are resampled instead of
  segments. Derived from the sources of Table 3: analysis/v2_coef_table.csv (17_finalize_v2.py), analysis/rev_coef_session_bootstrap.csv (24_revision_analyses.py) and
  model_variants/g1_power_model_no_temperature.json (37_fit_model_variants.py), which have to exist. Both coefficient sets are also refitted here as a check.
  The widening is not computed anew: 24_revision_analyses.py already stores it as column width_ratio of rev_coef_session_bootstrap.csv (session interval before rounding
  over segment interval), and this column is copied. The interval ends written next to it have five decimals, so a ratio formed from them differs in the third decimal.
  On the console the interval ends are shown with four decimals: the lower end of the segment interval of b, N7520-14.3 (0.00895 in v2_coef_table.csv) is shown as 0.0090
  and is 0.0089 in Table 3.
  The change without the factor refers to the five-decimal values of v2_coef_table.csv; the console also gives it for the two refits.              -> coefficient_table_statistics.csv
Values that differ from the print (the computation is not adapted to the printed values; where there are two readings, the result file holds both):
- Section 3.1, text below Table 3. Article: without the temperature factor the coefficients change "by 6% or less", W4010 excepted. Script: the largest of these changes is
  5.31% (N7520-14.3); 5.32% between the two refits of this script; 5.45% between the four-decimal entries of Table 3. Reason: the printed figure is an upper bound and not
  a rounded value.
- Section 2.4, "Braking", and Supplementary Note S2. Article: 76% and 92% of the braking joint-frames have p_j > 0, and the power at terminals with p_j < 0 averages 3.6 W
  and 0.1 W; the frames are not named. Script: 76.36%, 92.46%, 3.58 W and 0.14 W over all frames outside the damping state; 75.31%, 92.40%, 3.79 W and 0.15 W over the rows
  of the fit. Reason: the printed values hold for the first frame set only (the second gives 75% and 3.8 W in locomotion).
- Section 3.1, last paragraph below Table 3. Article: in the damping state robot A drew 107.2 W against a model value of 105.9 W; the frames and the use of the sensor
  response are not named. Script: 107.19 W against 105.86 W at the 21 fresh BMS samples taken in that state, with the model output passed through the sensor response;
  107.19 W against 106.24 W over all 102 frames in that state, with the model output of the frame itself. Reason: the printed model value holds for the first reading only
  (the second gives 106.2 W).
Stated in the article, no difference at the printed precision:
- Section 2.4, "Parallel joints": the bound of 0.03 W is that of the "mean absolute error of the four splits of Section 2.9"; the largest change, 0.0315 W, is 0.03 W at two decimals.
- Section 3.1 gives both ranges, 118 to 188 W "as a mean over all frames" and 118 to 190 W "over the rows of the fit of Section 2.7"; the Abstract gives the first.
No random numbers are used."""
import sys, os, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g1power as g
ROOT = sys.argv[1]; A = os.path.join(ROOT, "analysis")
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)
df = g.load(ROOT)
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})
tau, dq, T = g.arrays(df)
GRP_OF = {t: gn for gn, types in g.ACT_GROUPS.items() for t in types}
PAIRS = [(g.JN.index(a), g.JN.index(b)) for a, b in [("left_ankle_pitch", "left_ankle_roll"), ("right_ankle_pitch", "right_ankle_roll"), ("waist_roll", "waist_pitch")]]
LABEL = {"const": "P0 (W)", "cu_N7520_14": "b, N7520-14.3", "cu_N7520_22": "b, N7520-22.5", "cu_ankle_pitch": "b, ankle pitch", "cu_ankle_roll": "b, ankle roll", "cu_waist_roll": "b, waist roll",
         "cu_waist_pitch": "b, waist pitch", "cu_N5020_arm": "b, N5020 arm", "cu_W4010": "b, W4010", "mech_neg": "eta"}

def design(frames, alpha=g.ALPHA_CU):
    """per-frame regressors of Eq. (2) with shared coefficients; alpha = 0 gives k_j = 1"""
    X = g.features(frames, {**g.V2_SPEC, "alpha": alpha}); X.insert(0, "const", 1.0); return g.tie_types(X)
X = design(df)                                             # proposed model
X0 = design(df, 0.0)                                       # without the temperature factor
dfp = df.copy()                                            # each parallel pair gets the mean of the temperatures of its two motors (reference at segment start taken from this mean)
for a_, b_ in PAIRS:
    m_ = df[[f"T{a_}", f"T{b_}"]].astype(float).mean(axis=1); dfp[f"T{a_}"] = m_; dfp[f"T{b_}"] = m_
XP = design(dfp)
COLS = list(X.columns); CU = [c for c in COLS if c.startswith("cu_")]; PAR = [c for c in COLS if c != "mech_pos"]
meta_all, Xcat = g.bms_align(df, pd.concat([X, XP.add_suffix("@P"), X0.add_suffix("@0")], axis=1)); k = (meta_all.fsm != 1).values
def part(sfx): return Xcat[[c + sfx for c in COLS]].rename(columns=lambda c: c[:len(c) - len(sfx)])
Xf_all = part(""); meta = meta_all[k]; Xf, XfP, Xf0 = Xf_all[k], part("@P")[k], part("@0")[k]
y = meta.P_bms.values; segid = meta.segid.values; boots = meta.boot.values; acts = meta.action.values
gest = ~meta.action.isin(g.LOCO + ["stand still", "squat"]).values; locr = meta.action.isin(g.LOCO).values
coef = g.fit_bounded(Xf, y, **KW)                          # proposed model, all data (Table 3)
print("rows of the fit: %d, segments: %d, sessions: %d" % (len(y), meta.segid.nunique(), meta.boot.nunique()))
mf = os.path.join(ROOT, "g1_power_model_v2.json")
if os.path.exists(mf):
    M = json.load(open(mf, encoding="utf-8")); st = pd.Series({"const": M["P0"], **{f"cu_{gn}": v for gn, v in M["b_group"].items()}, "mech_neg": M["eta_regen"]})
    print("coefficients refitted here against g1_power_model_v2.json: largest relative difference %.1e" % float((coef[st.index] / st - 1).abs().max()))

# ================================================================== A. terminal power of the joints
print("\n== A. terminal power p_j = b_g tau_j^2 k_j + tau_j dq_j at the fitted coefficients (Section 2.4) ==")
bj = np.zeros(len(g.JN))
for t_, idx in g.TYPE_IDX.items(): bj[idx] = coef["cu_" + GRP_OF[t_]]
segi = df.groupby("segid", sort=False).cumcount().values
T0 = pd.DataFrame(np.where((segi < 15)[:, None], T, np.nan)).groupby(df.segid.values).transform("mean").values      # reference temperature, as in g.features
pm = tau * dq; cuj = bj * tau ** 2 * (1.0 + g.ALPHA_CU * (T - T0)); p = cuj + pm
print("check: sum of the copper terms over the joints against the regressors of the fit, largest difference %.1e W" % np.abs(cuj.sum(axis=1) - X[CU].values @ coef[CU].values).max())
nd = (df.fsm != 1).values; loco = df.action.isin(g.LOCO).values
fitrow = np.zeros(len(df), bool); fitrow[df.index.get_indexer(meta.index)] = True
rows = []
for fset, fm in [("all frames outside the damping state", nd), ("frames that are rows of the fit (fresh BMS sample)", fitrow)]:
    for motion, mm in [("locomotion", loco), ("elsewhere", ~loco)]:
        m_ = fm & mm; pt = p[m_]; br = pm[m_] < 0; neg = pt < 0
        rows.append(dict(frame_set=fset, motion=motion, segments=int(df.segid[m_].nunique()), frames=int(m_.sum()), joint_frames=int(pt.size), braking_joint_frames=int(br.sum()),
                         braking_joint_frames_with_positive_terminal_power=int((pt[br] > 0).sum()), share_of_braking_joint_frames_with_positive_terminal_power_percent=100 * (pt[br] > 0).mean(),
                         joint_frames_with_negative_terminal_power=int(neg.sum()), frames_with_a_negative_terminal_percent=100 * neg.any(axis=1).mean(),
                         mean_power_at_negative_terminals_W=-np.clip(pt, None, 0.0).sum(axis=1).mean(), mean_power_per_negative_terminal_W=-pt[neg].mean(),
                         mean_braking_mechanical_power_W=-np.clip(pm[m_], None, 0.0).sum(axis=1).mean()))
TP = pd.DataFrame(rows)
print("mean_power_at_negative_terminals_W: -min(p_j, 0) summed over the joints of a frame, averaged over all frames of the class; mean_braking_mechanical_power_W: the same for tau_j dq_j")
print(TP.drop(columns=["frame_set"]).rename(columns={"share_of_braking_joint_frames_with_positive_terminal_power_percent": "share_positive_%", "braking_joint_frames_with_positive_terminal_power": "braking_positive",
      "joint_frames_with_negative_terminal_power": "negative_terminals", "frames_with_a_negative_terminal_percent": "frames_neg_%"}).round(3).to_string(index=False))
print("rows 1-2: %s (main result); rows 3-4: %s" % tuple(TP.frame_set.unique()))
TP.round(4).to_csv(os.path.join(A, "terminal_power_statistics.csv"), index=False, encoding="utf-8-sig")

# ================================================================== B. parallel pairs: mean temperature of the two motors
print("\n== B. parallel joints scaled with the mean temperature factor of their two motors (Section 2.4) ==")
def held_out(Xs):
    """segment-mean errors on the four hold-out splits: (mean absolute error, largest error, segments)"""
    out = {}; err = lambda r, s: pd.Series(r).groupby(s).mean().abs()
    for name, grp in (("held-out session", boots), ("held-out action class", acts)):
        pred, _ = g.lobo_cv(meta, Xs, y, grp, **KW); out[name] = err(pred - y, segid)
    for name, te in (("no gestures -> gestures", gest), ("no locomotion -> locomotion", locr)):
        c = g.fit_bounded(Xs[~te], y[~te], **KW); out[name] = err((Xs.values @ c.values - y)[te], segid[te])
    return {n: (e.mean(), e.max(), len(e)) for n, e in out.items()}
coefP = g.fit_bounded(XfP, y, **KW); h, hP = held_out(Xf), held_out(XfP)
rows = [dict(quantity="coefficient", name=c, label=LABEL[c], proposed=coef[c], pair_mean_temperature=coefP[c], difference=coefP[c] - coef[c], relative_change_percent=100 * (coefP[c] / coef[c] - 1)) for c in PAR]
for n in h:
    for i, what in enumerate(["mean absolute error (W)", "largest error (W)"]):
        rows.append(dict(quantity="held-out segment-mean error, " + what, name=n, label="%d segments" % h[n][2], proposed=h[n][i], pair_mean_temperature=hP[n][i], difference=hP[n][i] - h[n][i]))
PP = pd.DataFrame(rows); print(PP.round(4).to_string(index=False))
cc = PP[PP.quantity == "coefficient"].set_index("name"); ee = PP[PP.quantity.str.contains("mean absolute")].set_index("name"); ex = PP[PP.quantity.str.contains("largest")].set_index("name")
print("largest change of a coefficient: %.2f%% (%s); largest change of a mean absolute error: %.3f W (%s); of a largest error: %.3f W (%s)" % (
    cc.relative_change_percent.abs().max(), cc.relative_change_percent.abs().idxmax(), ee.difference.abs().max(), ee.difference.abs().idxmax(), ex.difference.abs().max(), ex.difference.abs().idxmax()))
PP.round(5).to_csv(os.path.join(A, "parallel_pair_temperature_check.csv"), index=False, encoding="utf-8-sig")

# ================================================================== C. collinearity of the copper-loss regressors
print("\n== C. correlation between the copper-loss regressors over the rows of the fit, and variance inflation factors (Section 3.1) ==")
R = Xf[CU].corr(); vif = pd.Series(np.diag(np.linalg.inv(R.values)), index=CU)
RC = R.rename(columns=lambda c: "r_" + c); RC.insert(0, "label", [LABEL[c] for c in CU]); RC["variance_inflation_factor"] = vif; RC.index.name = "regressor"
print(RC.drop(columns=["label"]).round(2).to_string())
for i, a_ in enumerate(CU):
    for b_ in CU[i + 1:]:
        if abs(R.loc[a_, b_]) > 0.6: print("   |r| > 0.6: %s ~ %s: r = %.3f, variance inflation factors %.2f and %.2f" % (a_, b_, R.loc[a_, b_], vif[a_], vif[b_]))
print("   r(N7520_14, N7520_22) = %.3f" % R.loc["cu_N7520_14", "cu_N7520_22"])
RC.round(4).to_csv(os.path.join(A, "regressor_collinearity.csv"), encoding="utf-8-sig")

# ================================================================== D. mean power of a segment and share of P0
print("\n== D. range of the mean BMS power of a segment and share of P0 (Section 3.1, Abstract) ==")
P0 = float(coef["const"]); rows = []
for name, s in [("all frames of the segment", df.groupby("segid").P_bms.mean()), ("all frames outside the damping state", df[nd].groupby("segid").P_bms.mean()),
                ("rows of the fit (frames with a fresh BMS sample, Section 2.7)", meta.groupby("segid").P_bms.mean())]:
    rows.append(dict(mean_taken_over=name, segments=len(s), lowest_segment_mean_W=s.min(), highest_segment_mean_W=s.max(), P0_W=P0, P0_share_lowest_percent=100 * P0 / s.max(),
                     P0_share_highest_percent=100 * P0 / s.min(), segment_with_lowest_mean=s.idxmin(), segment_with_highest_mean=s.idxmax()))
SR = pd.DataFrame(rows); print(SR.round(2).to_string(index=False))
SR.round(3).to_csv(os.path.join(A, "segment_power_range.csv"), index=False, encoding="utf-8-sig")

# ================================================================== E. zero-torque damping state
print("\n== E. damping state (not used for fitting): BMS power against the proposed model, per robot (Section 3.1) ==")
dmp = (meta_all.fsm == 1).values                            # fresh BMS samples taken in the damping state; the eight frames before them belong to the same segment
d1 = pd.DataFrame({"robot": meta_all.robot.values[dmp], "segid": meta_all.segid.values[dmp], "meas": meta_all.P_bms.values[dmp], "model": Xf_all[dmp].values @ coef.values})
d2 = pd.DataFrame({"robot": df.robot.values[~nd], "meas": df.P_bms.values[~nd], "model": X.values[~nd] @ coef.values})
DS = d1.groupby("robot").agg(segments=("segid", "nunique"), bms_samples_in_damping_state=("meas", "size"), measured_W=("meas", "mean"), model_W=("model", "mean"))
DS["measured_minus_model_W"] = DS.measured_W - DS.model_W
DS = DS.join(d2.groupby("robot").agg(frames_in_damping_state=("meas", "size"), measured_all_frames_W=("meas", "mean"), model_all_frames_without_sensor_response_W=("model", "mean")))
DS["segment"] = d1.groupby("robot").segid.agg(lambda s: "; ".join(sorted(set(s))))
print("measured_W, model_W: fresh BMS samples in the damping state, model output passed through the sensor response (as in 17_finalize_v2.py)")
print("*_all_frames_*: every frame in the damping state, model output of the frame itself; for robot B these frames follow an aborted hold and the BMS reading still contains it")
print(DS.rename(columns={"bms_samples_in_damping_state": "bms_samples", "frames_in_damping_state": "frames", "model_all_frames_without_sensor_response_W": "model_all_frames_W"}).round(2).to_string())
DS.round(3).to_csv(os.path.join(A, "damping_state_check.csv"), encoding="utf-8-sig")

# ================================================================== F. statistics derived from the sources of Table 3
print("\n== F. Table 3: change without the temperature factor, and widening of the intervals when sessions are resampled (Section 3.1) ==")
ct = pd.read_csv(os.path.join(A, "v2_coef_table.csv"), index_col=0); sb = pd.read_csv(os.path.join(A, "rev_coef_session_bootstrap.csv"), index_col=0)
N = json.load(open(os.path.join(ROOT, "model_variants", "g1_power_model_no_temperature.json"), encoding="utf-8"))
v0 = pd.Series({"const": N["P0"], **{f"cu_{gn}": v for gn, v in N["b_group"].items()}, "mech_neg": N["eta_regen"]})
coef0 = g.fit_bounded(Xf0, y, **KW)
CT = pd.DataFrame({"label": pd.Series(LABEL), "value": ct.coef, "value_without_temperature_factor": v0}).loc[PAR]; CT.index.name = "parameter"
CT["change_without_temperature_factor_percent"] = 100 * (CT.value_without_temperature_factor / CT.value - 1)
CT["segments_lo"], CT["segments_hi"], CT["sessions_lo"], CT["sessions_hi"] = ct.lo, ct.hi, sb.session_lo, sb.session_hi
CT["interval_width_sessions_over_segments"] = sb.width_ratio          # copied: stored by 24_revision_analyses.py (session interval before rounding over segment interval)
CT["without_factor_inside_segment_interval"] = ((CT.value_without_temperature_factor >= CT.segments_lo) & (CT.value_without_temperature_factor <= CT.segments_hi)).astype(int)
CT["without_factor_inside_session_interval"] = ((CT.value_without_temperature_factor >= CT.sessions_lo) & (CT.value_without_temperature_factor <= CT.sessions_hi)).astype(int)
CT["value_refitted_here"] = coef; CT["value_without_temperature_factor_refitted_here"] = coef0
print(CT.drop(columns=["label"]).rename(columns={"value_without_temperature_factor": "value_kj1", "change_without_temperature_factor_percent": "change_%", "interval_width_sessions_over_segments": "width_ratio",
      "without_factor_inside_segment_interval": "in_seg", "without_factor_inside_session_interval": "in_ses", "value_refitted_here": "refit", "value_without_temperature_factor_refitted_here": "refit_kj1"}).round(4).to_string())
print("stored values against the refits here, largest relative difference: with factor %.1e (v2_coef_table.csv holds five decimals), without factor %.1e" % (
    float((CT.value / CT.value_refitted_here - 1).abs().max()), float((CT.value_without_temperature_factor / CT.value_without_temperature_factor_refitted_here - 1).abs().max())))
ch = CT.change_without_temperature_factor_percent; big = ch.abs().idxmax(); rest = ch.drop(big); wr = CT.interval_width_sessions_over_segments; low = wr.idxmin(); wrest = wr.drop(low)
print("change without the temperature factor: largest %+.1f%% (%s); all others within %.1f%% (largest: %s %+.1f%%)" % (ch[big], big, rest.abs().max(), rest.abs().idxmax(), rest[rest.abs().idxmax()]))
print("   between the two refits of this script instead of the five-decimal values of v2_coef_table.csv: all others within %.2f%% (stored: %.2f%%)" % (
    (100 * (CT.value_without_temperature_factor_refitted_here / CT.value_refitted_here - 1)).drop(big).abs().max(), rest.abs().max()))
print("interval width, sessions over segments: smallest %.2f (%s); all others %.2f (%s) to %.2f (%s)" % (wr[low], low, wrest.min(), wrest.idxmin(), wrest.max(), wrest.idxmax()))
print("   copied from column width_ratio of rev_coef_session_bootstrap.csv; a ratio formed from the five-decimal interval ends differs by up to %.4f" % (
    (CT.sessions_hi - CT.sessions_lo) / (CT.segments_hi - CT.segments_lo) - wr).abs().max())
CT.round(5).to_csv(os.path.join(A, "coefficient_table_statistics.csv"), encoding="utf-8-sig")
