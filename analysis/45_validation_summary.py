"""Summary statistics of the validation of the proposed model (Sections 3.1 to 3.3, Tables 3 to 7 and Supplementary Note S2): accuracy by session and by recording day, simple
baselines on the hold-out splits, the split without gesture data under every handling of the sensor response, and the coefficients of fits that leave out part of the data or
give every session its own constant term. Existing data only.

Usage, from the package folder: python analysis/45_validation_summary.py .          (runs for about 45 s)

Scripts that must have run before: analysis/01_load.py and analysis/03_sessions_offsets.py (they write the caches analysis/frames.pkl and analysis/boot.pkl). Part 1 reads
analysis/rev_nested_interval.csv (24_revision_analyses.py, part 3) and part 7 reads analysis/table5_energy_segments.csv and analysis/table5_energy_summary.csv
(40_error_trends.py, part B); these three tables are part of the package, and a part whose table is missing is skipped with one printed line. Printed checks compare the
values recomputed here with analysis/v2_holdout_splits.csv, analysis/v2_coef_table.csv (17_finalize_v2.py), analysis/rev_per_session.csv,
analysis/rev_coef_session_bootstrap.csv (24_revision_analyses.py), analysis/review_kernel_sensitivity.csv (23_review_checks.py) and analysis/kernel_reidentification.csv
(43_sensor_statistics.py) where these files exist; nothing is taken from them.

Result files, all in analysis/ (CSV, UTF-8, line feed, one header line; numbers rounded to six decimals):
  validation_summary_statistics.csv               one row per single number of parts 1 to 7, with its unit and its definition
  validation_summary_by_session.csv               part 1: one row per held-out session
  validation_summary_held_out_day.csv             part 2: one row per model and recording day, and one row per model over all segments
  validation_summary_baselines.csv                part 3: one row per model and hold-out split
  validation_summary_no_gesture_split.csv         part 4: one row per handling of the sensor response and model structure
  validation_summary_no_gesture_coefficients.csv  part 4: every coefficient of these fits, without the gesture data and on all data
  validation_summary_fit_coefficients.csv         parts 4 to 6: every coefficient of every fit, with intervals
  validation_summary_locomotion_windows.csv       part 7: the moving windows of Table 5 by motion and session

Conventions common to all parts. The rows of the fit, the regressors, the bounds and the least-squares solver are those of 17_finalize_v2.py: rows from g1power.bms_align
(Eq. (3)), frames in the damping state left out, driving coefficient fixed at one, braking coefficient between zero and one, copper-loss coefficients not negative. The
measured mean power of a segment is the mean of the BMS readings over its rows of the fit, and an error is predicted minus measured. "Mean absolute error" and "largest
error" refer to these errors of the segment means. Sessions are numbered as in the article (session = boot + 1). The three physical structures are those of Table 6: the
proposed model; shared coefficients without the temperature factor; one coefficient per joint type without the temperature factor (the reference structure).

1  Accuracy by session (Table 4, Section 3.2). The proposed model with each session withheld in turn. Written per session: segments, mean absolute error, bias, largest
   error. Written as single numbers: the error over all segments; the mean of the nine session errors with equal weight per session, its standard deviation between
   sessions and its 95% interval, mean +- t(0.975; 8) sd / sqrt(9), which takes the nine sessions as the independent units; the range and the standard deviation of the
   session bias; the number of sessions in which all segment errors have one sign.
   Stored as an alternative: a 95% interval of the error over all segments from resampling whole sessions, with the segment errors kept as they are (percentiles 2.5 and
   97.5 of 500 random resamples, seed as in 24_revision_analyses.py; and of all possible resamples of the nine sessions, which needs no seed).
   Coverage of the interval of Eq. (4): from the stored standard deviations of analysis/rev_nested_interval.csv, the number of segments inside +- 1.96 sd and inside
   +- t(0.975; 7) sd. Seven degrees of freedom are chosen because the session part of Eq. (4) is estimated from the eight sessions that remain in the fit.
2  Held-out day. Each of the five recording days (column "date" of the frames) is withheld in turn, with all its sessions. Written per day and over all segments for the
   three physical structures and the three baselines of part 3. "Over all segments" pools the errors of the five folds; the mean of the five day errors is stored next to it.
3  Simple baselines on the four hold-out splits of Table 6 and on the held-out day:
   (i)   the mean power of the training segments: the mean of their segment means, each segment with equal weight. Stored as an alternative: the mean over the training
         rows, which is the least-squares fit of a constant alone;
   (ii)  the mean power of the training segments of the same action class (the action label of the segment, 12 classes), and the value of (i) where the class does not
         occur in the training data (always the case for a held-out action class, for the test on gestures and for the test on locomotion, so that (ii) equals (i) there);
   (iii) one copper-loss coefficient for all 29 joints: a constant, one coefficient times the sum of the squared torques with the temperature factor of Eq. (2), and the two
         mechanical terms of Eq. (2), with the bounds of the proposed model (three fitted parameters).
   The column "error_relative_to_training_mean" is the mean absolute error divided by that of (i) on the same split.
4  The split with no gesture data in the fit. For the proposed model and the response of Eq. (1): all coefficients of the fit without gestures next to those of the fit on
   all data, with intervals. For every handling of the sensor response used in Table 7 and in the last paragraph of Section 3.3, and for the three physical structures: the
   error on the gesture segments and the arm and wrist coefficients. The handlings are computed as in 23_review_checks.py (parts A and A2) and 43_sensor_statistics.py
   (part G): response of Eq. (1); response re-identified from the frames without gestures with nine lags; the same with 26 lags identified and lags 0 to 8 kept; boxcar over
   lags 1 to 6; pure delay of 4 frames; no alignment; fit on segment means (one row per segment: means over its frames outside the damping state, without the first
   eight). The range of the error is written over the four handlings that average over several frames (the first four) and over all seven.
   Stored in addition, for the response of Eq. (1): the error on gestures of the reference structure minus that of the proposed model under two kinds of resampling. They
   answer different questions, and every stored name says which kind it is.
   (a) Test segments resampled, coefficients fixed (names with "test_segments_resampled_coefficients_fixed" and "test_sessions_resampled_coefficients_fixed"): percentiles
       2.5 and 97.5 of the error of the proposed model, of the reference structure and of their difference over 300 resamples of the gesture segments and over 500
       resamples of the sessions of the gesture segments, with both fits kept as they are. These ranges describe the test sample only and contain nothing of the
       uncertainty of the two fits.
   (b) Fit resampled, both structures refitted (names with "fit_segments_resampled_both_refitted" and "fit_sessions_resampled_both_refitted"): the segments of the fit
       without gestures, or the sessions that contribute segments to it, are drawn with replacement (500 resamples each; generator, pool and seeds as for the intervals of
       coefficients below, so that the session resamples and the first 300 segment resamples are those behind the intervals of the coefficients of this fit). Both
       structures are fitted to the rows of every resample with the bounds of Section 2.8 and the response of Eq. (1), as in the fit of this split, and are evaluated on
       all gesture segments, which are not resampled. Written: percentiles 2.5, 50 and 97.5 of the difference of the two mean absolute errors, and the percentage of the
       resamples in which the reference structure has the larger error. A resample cannot be fitted if the regressors of the fitted coefficients of one of the two
       structures are linearly dependent on its rows (numpy.linalg.matrix_rank of the columns scaled as in g1power.fit_bounded); such a resample is left out, the number
       left out is written, and the percentiles and the percentage refer to the fitted resamples.
5  Mechanical terms. The braking coefficient and the eight copper-loss coefficients of the fit on all data, of the fit without locomotion and of each of the nine fits that
   withhold one session; the sessions that hold locomotion are found from the data. Correlation between the regressors of the driving and of the braking mechanical power
   on the rows of the fit, that is after the sensor response, as they enter the fit: over all rows, the locomotion rows and the other rows. The braking regressor is
   negative, so the correlation is given between the driving regressor and the magnitude of the braking regressor; between the regressors as defined it has the opposite
   sign. Stored as an alternative: the same correlation over the frames outside the damping state, before the sensor response.
6  One constant term per session. The constant of Eq. (2) is replaced by nine indicator columns, one per session, free in sign; everything else is unchanged. Written: the
   eight copper-loss coefficients and the braking coefficient with their intervals next to those of the fit with one constant (Table 3), and the nine constants.
7  Energy of the moving window of locomotion (Table 5). No new computation of the energy: the number of windows, sessions and commanded motions (the action labels) and
   the errors, among them the error relative to the energy above the constant term, are taken from the two tables of 40_error_trends.py as stored there, for the window
   limits rounded to 0.1 s (Table 5) and not rounded. Two things are added, both formed from the stored values of the windows: the mean and the standard deviation (n - 1)
   of the measured mean power between the windows of one motion; and a baseline in which the mean power of a window is predicted by the mean of the measured mean powers
   of the windows of the same motion in the other session, so that its error in per cent of the mean power is also its error in per cent of the window energy (mean power
   = stored energy / stored duration, limits not rounded; stored as an alternative with the rounded limits).
   The mean and the standard deviation between the windows are written under both conventions of the window limits, and every name says which one it uses: names with
   "limits_rounded" take the mean power of a window with its limits rounded to 0.1 s, as in Table 5 (column window_mean_power_measured_limits_rounded_W of
   analysis/table5_energy_segments.csv); names with "limits_not_rounded" take it with the limits not rounded (column window_mean_power_measured_W of the same table). In
   a window of a few seconds a limit moved by up to 0.05 s changes the mean power, so the two conventions need not give the same spread.

Intervals of coefficients: percentiles 2.5 and 97.5 over 300 resamples of the segments of the fit (seed and order of the draws as in 17_finalize_v2.py, part 1) and over 500
resamples of the sessions of the fit (as in 24_revision_analyses.py, part 2). For the fit on all data these are the resamples behind Table 3. In a resample that does not
contain a session, the constant of that session (part 6) is left out. All random numbers have fixed seeds; two runs give identical result files."""
import sys, os, itertools, math
import numpy as np, pandas as pd
from scipy import stats
from scipy.optimize import nnls
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 300)
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})          # bounds of Section 2.8: driving coefficient fixed at one, braking coefficient at most one, copper terms non-negative
N_SEG, SEED_SEG = 300, 1                                             # resampling of segments: replicates and seed of 17_finalize_v2.py (part 1)
N_SES, SEED_SES = 500, 7                                             # resampling of sessions: replicates and seed of 24_revision_analyses.py (part 2)
N_REFIT = 500                                                        # part 4, fit resampled and both structures refitted: resamples of the segments (seed SEED_SEG) and of the sessions (seed SEED_SES) of the fit
TOL = 1e-9                                                           # a coefficient counts as lying on a bound within this distance
NONGEST = g.LOCO + ["stand still", "squat"]                          # action classes that are not arm gestures
STAT = []
def add(part, name, value, unit, definition): STAT.append(dict(part=part, name=name, value=float(value), unit=unit, definition=definition))
def save(tab, name, decimals=6):
    """Write a result table next to this script: UTF-8, line feed, numbers rounded."""
    tab = tab.copy(); num = tab.select_dtypes("float64").columns; tab[num] = tab[num].round(decimals) + 0.0          # + 0.0 turns -0.0 into 0.0
    tab.to_csv(os.path.join(HERE, name), index=False, encoding="utf-8", lineterminator="\n")
def read_table(name):
    """A result table of another script, or None if it does not exist."""
    f = os.path.join(HERE, name); return pd.read_csv(f, encoding="utf-8-sig") if os.path.exists(f) else None

# ================================================================== data, regressors and model structures
df = g.load(ROOT)
nd = (df.fsm != 1).values                                            # frames outside the damping state
X16 = g.features(df, dict(cu="type", mech="split")); X16.insert(0, "const", 1.0)          # one copper column per joint type, no temperature factor
X16T = g.features(df, g.V2_SPEC); X16T.insert(0, "const", 1.0)                            # the same with the temperature factor of Eq. (2)
CU16 = [c for c in X16.columns if c.startswith("cu_")]
FR = pd.concat([X16, X16T[CU16].add_suffix("@T")], axis=1)                                # frame-level regressors from which every structure is formed
STRUCT = {"proposed": "Proposed model, Eq. (2)", "shared": "Shared coefficients, no temperature factor", "reference": "One coefficient per joint type, no temperature factor",
          "single": "One copper-loss coefficient for all joints"}
def designs(Xa):
    """Design matrices of the four structures from the columns of FR (frame by frame or after the sensor response; the sensor response is linear, so sums can be formed afterwards)."""
    ref = Xa[list(X16.columns)]
    withT = pd.concat([Xa[["const"]], Xa[[c + "@T" for c in CU16]].rename(columns=lambda c: c[:-2]), Xa[["mech_pos", "mech_neg"]]], axis=1)
    one = pd.DataFrame({"const": withT["const"], "cu_all_joints": withT[CU16].sum(axis=1), "mech_pos": withT["mech_pos"], "mech_neg": withT["mech_neg"]})
    return {"proposed": g.tie_types(withT), "shared": g.tie_types(ref), "reference": ref, "single": one}
def aligned(fir):
    """Rows of the fit for the sensor response `fir` (Eq. (3)), frames in the damping state left out."""
    ma, Xa = g.bms_align(df, FR, fir=fir); kq = (ma.fsm != 1).values; return ma[kq], Xa[kq]
def n_fitted(Xs): return sum(c not in KW["fixed"] for c in Xs.columns)
def seg_mean(v, sid): return pd.Series(np.asarray(v, float)).groupby(np.asarray(sid, object)).mean()
def summary(e): return dict(test_segments=len(e), mean_absolute_error_W=e.abs().mean(), largest_error_W=e.abs().max(), bias_W=e.mean())

meta, XA = aligned(g.BMS_FIR); D = designs(XA)
y = meta.P_bms.values; segid = meta.segid.values.astype(object); boots = meta.boot.values; acts = meta.action.values.astype(object); dates = meta.date.values.astype(object)
gest = ~meta.action.isin(NONGEST).values; loco = meta.action.isin(g.LOCO).values
SEG = meta.groupby("segid").agg(action=("action", "first"), boot=("boot", "first"), date=("date", "first"), robot=("robot", "first"), rows=("t", "size"))
ybar = seg_mean(y, segid)
SESSIONS = sorted(pd.unique(boots)); DAYS = sorted(pd.unique(dates)); CLASSES = sorted(pd.unique(acts))
LOCO_SESSIONS = sorted(int(b) for b in pd.unique(boots[loco]))        # sessions that hold locomotion segments
SPLITS = {"held-out session": [("session %d" % (b + 1), boots != b, boots == b) for b in SESSIONS],
          "held-out action class": [(a, acts != a, acts == a) for a in CLASSES],
          "no gestures -> gestures": [("gestures", ~gest, gest)],
          "no locomotion -> locomotion": [("locomotion", ~loco, loco)],
          "held-out day": [(d, dates != d, dates == d) for d in DAYS]}
for folds in SPLITS.values():
    for _, tr, te in folds: assert not set(segid[tr]) & set(segid[te])          # every segment lies wholly on one side of a split

def model_errors(Xs, folds):
    """Errors of the segment means of the test rows of every fold, coefficients fitted on the training rows."""
    out = []
    for _, tr, te in folds:
        c = g.fit_bounded(Xs[tr], y[tr], **KW); out.append(seg_mean((Xs.values @ c.values - y)[te], segid[te]))
    return pd.concat(out)
def baseline_errors(kind, folds):
    """Errors of the baselines without regressors. kind: 'segments' (mean of the training segment means), 'class' (the same within the action class), 'rows' (mean of the training rows)."""
    out = []; absent = 0
    for _, tr, te in folds:
        trs = pd.unique(segid[tr]); tes = pd.unique(segid[te]); m = ybar[trs].mean()
        if kind == "segments": p = pd.Series(m, index=tes)
        elif kind == "rows": p = pd.Series(y[tr].mean(), index=tes)
        else:
            cm = ybar[trs].groupby(SEG.action[trs].values).mean(); p = pd.Series([cm.get(a, np.nan) for a in SEG.action[tes].values], index=tes)
            absent += int(p.isna().sum()); p = p.fillna(m)
        out.append(p - ybar[tes])
    return pd.concat(out), absent
BASE = {"segments": "Mean power of the training segments", "class": "Mean power of the training segments of the same action class",
        "rows": "Mean power of the training rows (alternative to the mean of the training segments)"}
ERR = {}; ABSENT = {}
for split, folds in SPLITS.items():
    for key in STRUCT: ERR[(key, split)] = model_errors(D[key], folds)
    for key in BASE: ERR[(key, split)], ABSENT[(key, split)] = baseline_errors(key, folds)
LABEL = {**STRUCT, **BASE}; PARAMS = {**{k: n_fitted(D[k]) for k in STRUCT}, "segments": 1, "class": np.nan, "rows": 1}

# ================================================================== resampling
def draws(groups, n, seed):
    """n resamples of the groups (segments or sessions) with replacement; generator, pool and call as in 17_finalize_v2.py (part 1) and 24_revision_analyses.py (part 2)."""
    rng = np.random.default_rng(seed); pool = np.array(sorted(set(groups))); return pool, [rng.choice(pool, len(pool)) for _ in range(n)]
def fit_free(Xs, yy, kw):
    """Bounded least squares; columns that are zero in all rows (the constant of a session that is not in a resample) are left out and returned as NaN."""
    keep = [c for c in Xs.columns if c in kw.get("fixed", {}) or np.any(Xs[c].values != 0)]
    return g.fit_bounded(Xs[keep], yy, **kw).reindex(Xs.columns)
def fit_with_intervals(Xs, tr, kw=KW):
    """Coefficients fitted on the rows `tr`, with the percentile intervals from resampling the segments and the sessions of these rows."""
    Xt = Xs[tr].reset_index(drop=True); yt = y[tr]; c = fit_free(Xt, yt, kw); out = {"value": c}
    for kind, grp, n, seed in (("segments", segid[tr], N_SEG, SEED_SEG), ("sessions", boots[tr], N_SES, SEED_SES)):
        pool, dr = draws(grp, n, seed); rows_of = {s: np.where(grp == s)[0] for s in pool}
        B = pd.DataFrame([fit_free(Xt.iloc[ii], yt[ii], kw) for ii in (np.concatenate([rows_of[s] for s in d]) for d in dr)])
        out[kind + "_lo"] = B.quantile(.025); out[kind + "_hi"] = B.quantile(.975)
    return pd.DataFrame(out)
def bound_of(name, v, kw=KW):
    if name in kw.get("fixed", {}): return "fixed"
    if name.startswith("cu_") and abs(v) < TOL: return "zero (lower bound)"
    if name == "mech_neg" and abs(v) < TOL: return "zero (lower bound)"
    if name == "mech_neg" and abs(v - kw["upper"]["mech_neg"]) < TOL: return "one (upper bound)"
    return ""
COEF_LABEL = {"const": "P0 (W)", "mech_pos": "coefficient of the driving mechanical power", "mech_neg": "eta, coefficient of the braking mechanical power",
              "cu_N7520_14": "b, N7520-14.3", "cu_N7520_22": "b, N7520-22.5", "cu_ankle_pitch": "b, ankle pitch", "cu_ankle_roll": "b, ankle roll", "cu_waist_roll": "b, waist roll",
              "cu_waist_pitch": "b, waist pitch", "cu_N5020_arm": "b, N5020 arm", "cu_W4010": "b, W4010"}
CU8 = ["cu_" + gn for gn in g.ACT_GROUPS]
FITS = []                                                            # rows of validation_summary_fit_coefficients.csv
def store_fit(fit, tab, tr, ref=None, constant="one constant"):
    for name, r in tab.iterrows():
        row = dict(fit=fit, constant_term=constant, rows_in_fit=int(tr.sum()), segments_in_fit=len(set(segid[tr])), sessions_in_fit=len(set(boots[tr])),
                   locomotion_segments_in_fit=len(set(segid[tr & loco])), coefficient=name, label=COEF_LABEL.get(name, name.replace("session_", "P0 of session ") + " (W)"), value=r["value"],
                   interval_segments_resampled_low=r["segments_lo"], interval_segments_resampled_high=r["segments_hi"],
                   interval_sessions_resampled_low=r["sessions_lo"], interval_sessions_resampled_high=r["sessions_hi"], bound=bound_of(name, r["value"]))
        if ref is not None and name in ref.index:
            v0 = ref.loc[name, "value"]
            row.update(value_fit_on_all_data_one_constant=v0, change_percent=100 * (r["value"] / v0 - 1) if v0 != 0 else np.nan,
                       inside_interval_of_all_data_fit_segments_resampled=int(ref.loc[name, "segments_lo"] <= r["value"] <= ref.loc[name, "segments_hi"]),
                       inside_interval_of_all_data_fit_sessions_resampled=int(ref.loc[name, "sessions_lo"] <= r["value"] <= ref.loc[name, "sessions_hi"]))
        FITS.append(row)
ALL = np.ones(len(y), bool)
C_ALL = fit_with_intervals(D["proposed"], ALL); store_fit("all data", C_ALL, ALL, C_ALL)

# ================================================================== 1. accuracy by session
e1 = ERR[("proposed", "held-out session")]; b_of = SEG.boot.reindex(e1.index).values
S1 = pd.DataFrame({"e": e1.values, "boot": b_of}).groupby("boot").agg(segments=("e", "size"), mean_absolute_error_W=("e", lambda s: s.abs().mean()), bias_W=("e", "mean"),
                                                                    largest_error_W=("e", lambda s: s.abs().max()), all_errors_of_one_sign=("e", lambda s: int((s > 0).all() or (s < 0).all())))
info = SEG.groupby("boot").agg(robot=("robot", "first"), day=("date", "first"))
S1 = info.join(S1).reset_index(); S1.insert(0, "session", S1.pop("boot") + 1)
nS = len(S1); m_eq = S1.mean_absolute_error_W.mean(); sd_eq = S1.mean_absolute_error_W.std(ddof=1); tq8 = stats.t.ppf(0.975, nS - 1); half = tq8 * sd_eq / np.sqrt(nS)
P1 = "1 accuracy by session"
add(P1, "held_out_session_error_all_segments", e1.abs().mean(), "W", "proposed model, session withheld: mean absolute error of the segment mean over all %d segments (each segment with equal weight)" % len(e1))
add(P1, "held_out_session_error_all_segments_largest", e1.abs().max(), "W", "largest error of a segment mean, session withheld")
add(P1, "held_out_session_bias_all_segments", e1.mean(), "W", "mean error over all segments, session withheld")
add(P1, "sessions", nS, "", "number of sessions (folds)")
add(P1, "session_error_mean_equal_weight", m_eq, "W", "mean of the %d session errors (mean absolute error of the segments of a session), each session with equal weight" % nS)
add(P1, "session_error_sd_between_sessions", sd_eq, "W", "standard deviation of the %d session errors (n - 1)" % nS)
add(P1, "student_t_quantile_sessions", tq8, "", "t(0.975; %d), used for the interval of the mean of the session errors" % (nS - 1))
add(P1, "session_error_mean_interval_low", m_eq - half, "W", "lower end of the 95%% interval of the mean of the session errors, mean - t(0.975; %d) sd / sqrt(%d)" % (nS - 1, nS))
add(P1, "session_error_mean_interval_high", m_eq + half, "W", "upper end of that interval")
add(P1, "session_error_median", S1.mean_absolute_error_W.median(), "W", "median of the %d session errors" % nS)
add(P1, "session_error_min", S1.mean_absolute_error_W.min(), "W", "smallest session error")
add(P1, "session_error_max", S1.mean_absolute_error_W.max(), "W", "largest session error")
add(P1, "session_bias_min", S1.bias_W.min(), "W", "lowest bias of a session (mean error of its segments, predicted minus measured)")
add(P1, "session_bias_max", S1.bias_W.max(), "W", "highest bias of a session")
add(P1, "session_bias_sd", S1.bias_W.std(ddof=1), "W", "standard deviation of the %d session biases (n - 1)" % nS)
add(P1, "session_bias_mean", S1.bias_W.mean(), "W", "mean of the %d session biases, each session with equal weight" % nS)
add(P1, "sessions_with_all_errors_of_one_sign", S1.all_errors_of_one_sign.sum(), "", "sessions in which every segment error has the same sign, so that the absolute bias equals the mean absolute error")
top3 = S1.sort_values("segments", ascending=False).head(3)
add(P1, "segments_in_the_three_largest_sessions", top3.segments.sum(), "", "segments in the three sessions with the most segments (sessions %s)" % ", ".join(str(s) for s in sorted(top3.session)))
add(P1, "error_of_the_three_largest_sessions_max", top3.mean_absolute_error_W.max(), "W", "largest of the three session errors of these sessions")
# alternative: interval of the error over all segments from resampling whole sessions (segment errors kept)
sum_abs = e1.abs().groupby(b_of).sum().reindex(SESSIONS).values; n_seg_b = S1.segments.values
pool, dr = draws(boots, N_SES, SEED_SES); pos = {b: i for i, b in enumerate(pool)}
CNT = np.array([np.bincount([pos[b] for b in d], minlength=nS) for d in dr]); v500 = (CNT @ sum_abs) / (CNT @ n_seg_b)
MULTISETS = np.array([np.bincount(m_, minlength=nS) for m_ in itertools.combinations_with_replacement(range(nS), nS)])
PROB = np.array([math.factorial(nS) / np.prod([math.factorial(int(c_)) for c_ in cnt]) / nS ** nS for cnt in MULTISETS]); assert abs(PROB.sum() - 1.0) < 1e-9
vx = (MULTISETS @ sum_abs) / (MULTISETS @ n_seg_b); o = np.argsort(vx); cw = np.cumsum(PROB[o])
ex_lo, ex_hi = (float(vx[o][min(np.searchsorted(cw, q), len(vx) - 1)]) for q in (0.025, 0.975))          # smallest value at which the distribution function reaches q, as in 42_structure_variants.py
add(P1, "error_all_segments_interval_sessions_resampled_low", np.percentile(v500, 2.5), "W", "alternative: lower end of the 95%% interval of the error over all segments, whole sessions resampled with the segment errors kept (%d resamples, seed %d)" % (N_SES, SEED_SES))
add(P1, "error_all_segments_interval_sessions_resampled_high", np.percentile(v500, 97.5), "W", "upper end of that interval")
add(P1, "error_all_segments_interval_all_resamples_low", ex_lo, "W", "alternative: the same lower end over all %d possible resamples of the %d sessions with their probabilities (no seed)" % (len(MULTISETS), nS))
add(P1, "error_all_segments_interval_all_resamples_high", ex_hi, "W", "upper end of that interval")
# coverage of the interval of Eq. (4) with 1.96 and with a Student t quantile
NI = read_table("rev_nested_interval.csv")
if NI is not None:
    n_fit_ses = nS - 1; tq7 = stats.t.ppf(0.975, n_fit_ses - 1)
    NI["in196"] = NI.err.abs() <= 1.96 * NI.sd; NI["in_t"] = NI.err.abs() <= tq7 * NI.sd
    cov = NI.groupby("boot").agg(segments_inside_interval_of_eq4_1p96_sd=("in196", "sum"), segments_inside_interval_of_eq4_student_t=("in_t", "sum"), mean_sd_of_eq4_W=("sd", "mean"))
    S1 = S1.join(cov.reindex(S1.session.values - 1).reset_index(drop=True))
    add(P1, "eq4_segments", len(NI), "", "segments with an interval of Eq. (4), all parts estimated without the test session (analysis/rev_nested_interval.csv)")
    add(P1, "eq4_mean_sd", NI.sd.mean(), "W", "mean standard deviation of Eq. (4) over these segments")
    add(P1, "eq4_segments_inside_1p96_sd", NI.in196.sum(), "", "segments whose measured mean power lies within +- 1.96 standard deviations of Eq. (4)")
    add(P1, "eq4_student_t_quantile", tq7, "", "t(0.975; %d): the session part of Eq. (4) is estimated from the %d sessions that remain in the fit" % (n_fit_ses - 1, n_fit_ses))
    add(P1, "eq4_segments_inside_student_t", NI.in_t.sum(), "", "segments within +- t(0.975; %d) standard deviations of Eq. (4)" % (n_fit_ses - 1))
    add(P1, "eq4_sessions_with_a_segment_outside_1p96_sd", (cov.segments_inside_interval_of_eq4_1p96_sd.values < NI.groupby("boot").size().values).sum(), "", "sessions with at least one segment outside +- 1.96 standard deviations")
    add(P1, "eq4_sessions_with_a_segment_outside_student_t", (cov.segments_inside_interval_of_eq4_student_t.values < NI.groupby("boot").size().values).sum(), "", "sessions with at least one segment outside the interval with the Student t quantile")
save(S1, "validation_summary_by_session.csv")

# ================================================================== 2. held-out day, and 3. simple baselines on every split
ORDER = ["proposed", "shared", "reference", "single", "segments", "class", "rows"]
day_info = SEG.groupby("date").agg(sessions=("boot", lambda s: ", ".join(str(int(b) + 1) for b in sorted(set(s)))), robot=("robot", "first"))
HD = []
for key in ORDER:
    e = ERR[(key, "held-out day")]; d_of = SEG.date.reindex(e.index).values; day_mae = []
    for d in DAYS:
        s = summary(e[d_of == d]); day_mae.append(s["mean_absolute_error_W"])
        HD.append(dict(model=LABEL[key], day=d, robot=day_info.robot[d], sessions_of_the_day=day_info.sessions[d], **s))
    HD.append(dict(model=LABEL[key], day="all %d days" % len(DAYS), robot=" and ".join(sorted(set(SEG.robot))), sessions_of_the_day="%d to %d" % (min(SESSIONS) + 1, max(SESSIONS) + 1), **summary(e),
                   mean_of_the_day_errors_W=float(np.mean(day_mae))))
HD = pd.DataFrame(HD); save(HD, "validation_summary_held_out_day.csv")
BL = []
for key in ORDER:
    for split, folds in SPLITS.items():
        s = summary(ERR[(key, split)]); ref = ERR[("segments", split)].abs().mean()
        BL.append(dict(model=LABEL[key], fitted_parameters=PARAMS[key], split=split, folds=len(folds), **s, error_relative_to_training_mean=s["mean_absolute_error_W"] / ref,
                       test_segments_whose_class_is_absent_from_the_training_data=ABSENT.get((key, split), np.nan) if key == "class" else np.nan,
                       cell_for_table_6="%.2f / %.1f" % (s["mean_absolute_error_W"], s["largest_error_W"])))
BL = pd.DataFrame(BL); BL["fitted_parameters"] = BL.fitted_parameters.astype("Int64"); BL["test_segments_whose_class_is_absent_from_the_training_data"] = BL.test_segments_whose_class_is_absent_from_the_training_data.astype("Int64")
save(BL, "validation_summary_baselines.csv")
P2 = "2 held-out day"; e2 = ERR[("proposed", "held-out day")]
add(P2, "recording_days", len(DAYS), "", "recording days, each withheld in turn with all its sessions")
add(P2, "days_with_more_than_one_session", sum(len(set(SEG.boot[SEG.date == d])) > 1 for d in DAYS), "", "recording days that hold more than one session; for the other days the fold is the same as the held-out session")
add(P2, "held_out_day_error_all_segments", e2.abs().mean(), "W", "proposed model, recording day withheld: mean absolute error of the segment mean over all %d segments" % len(e2))
add(P2, "held_out_day_error_all_segments_largest", e2.abs().max(), "W", "largest error of a segment mean, recording day withheld")
add(P2, "held_out_day_bias_all_segments", e2.mean(), "W", "mean error over all segments, recording day withheld")
add(P2, "held_out_day_error_mean_of_days", HD[(HD.model == LABEL["proposed"]) & HD.day.str.startswith("all")].mean_of_the_day_errors_W.iloc[0], "W", "mean of the %d day errors, each day with equal weight" % len(DAYS))
for key in ("shared", "reference"):
    e = ERR[(key, "held-out day")]
    add(P2, "held_out_day_error_all_segments_" + key, e.abs().mean(), "W", "the same for the structure '%s'" % LABEL[key])
    add(P2, "held_out_day_error_all_segments_largest_" + key, e.abs().max(), "W", "largest error, recording day withheld, structure '%s'" % LABEL[key])
P3 = "3 simple baselines"
c1 = g.fit_bounded(D["single"], y, **KW)
add(P3, "single_coefficient_all_data", c1["cu_all_joints"], "W N^-2 m^-2", "copper-loss coefficient of the model with one coefficient for all joints, fitted on all data")
add(P3, "single_coefficient_P0_all_data", c1["const"], "W", "constant of that fit")
add(P3, "single_coefficient_eta_all_data", c1["mech_neg"], "", "braking coefficient of that fit")
add(P3, "measured_segment_mean_power_sd", ybar.std(ddof=1), "W", "standard deviation of the measured mean power of the %d segments (n - 1)" % len(ybar))
add(P3, "measured_segment_mean_power_mean", ybar.mean(), "W", "mean of the measured mean power of the segments")

# ================================================================== 4. the split with no gesture data in the fit
P4 = "4 no gestures in the fit"
C_NG = fit_with_intervals(D["proposed"], ~gest); store_fit("without arm gestures", C_NG, ~gest, C_ALL)
dk = df[["segid", "boot", "P_mb", "P_bms", "cur_raw", "t"]]
def est_kernel(mask, Kk):
    """Raw weights of the BMS response from the two power sensors, frames in `mask`, session means removed; as est_kernel of 23_review_checks.py (part A2) and 43_sensor_statistics.py (part G). Kk = lags minus one."""
    rows_ = []; dm = dk[mask]
    for sid, idx in dm.groupby("segid", sort=False).indices.items():
        gg = dm.iloc[idx]; pm_ = gg.P_mb.interpolate().bfill().values; pb = gg.P_bms.values; I = gg.cur_raw.values; t = gg.t.values
        chg = np.r_[False, np.diff(I) != 0]; okk = np.r_[True, np.diff(t) < 0.2]
        for i in np.where(chg)[0]:
            if i < Kk or not okk[i - Kk:i + 1].all() or not np.isfinite(pm_[i - Kk:i + 1]).all(): continue
            rows_.append((gg.boot.iloc[0], pb[i]) + tuple(pm_[i - kk] for kk in range(Kk + 1)))
    Rk = pd.DataFrame(rows_); Xk = Rk.iloc[:, 2:].values - Rk.groupby(0)[list(Rk.columns[2:])].transform("mean").values; yk = Rk[1].values - Rk.groupby(0)[1].transform("mean").values
    return nnls(Xk, yk)[0]
def box(a, b):
    f = np.zeros(b + 1); f[a:b + 1] = 1.0 / (b - a + 1); return f
def delta(l):
    f = np.zeros(l + 1); f[l] = 1.0; return f
K = len(g.BMS_FIR) - 1; kmask = df.action.isin(NONGEST).values & nd          # frames without gestures, outside the damping state
h9 = est_kernel(kmask, K); h26 = est_kernel(kmask, 25)[:K + 1]
HANDLINGS = [("Identified response, Eq. (1)", g.BMS_FIR, True), ("Response re-identified without the gesture data, nine lags", h9 / h9.sum(), True),
             ("Response re-identified without the gesture data, 26 lags identified and lags 0 to 8 kept", h26 / h26.sum(), True), ("Boxcar over lags 1-6", box(1, 6), True),
             ("Pure delay of 4 frames", delta(4), False), ("No alignment", delta(0), False), ("Fit on segment means", None, False)]
ARM_TYPES = [t for gn in ("N5020_arm", "W4010") for t in g.ACT_GROUPS[gn]]
NG = []; NGC = []; E_NG = {}
for label, fir, averaging in HANDLINGS:
    if fir is None:                                                  # one row per segment, no sensor response; as 23_review_checks.py (part A)
        segi = df.groupby("segid", sort=False).cumcount().values; use = (segi >= K) & nd; sid_u = df.segid[use].values          # the first eight frames of a segment are left out, as there
        Dk = {k_: v.loc[use].groupby(sid_u).mean() for k_, v in designs(FR).items()}
        yk = df.P_bms[use].groupby(sid_u).mean().reindex(Dk["proposed"].index).values; sk = np.array(Dk["proposed"].index, object)
        gk = ~df[use].groupby("segid").action.first().reindex(Dk["proposed"].index).isin(NONGEST).values
    else:
        mk, Xk_ = aligned(fir); Dk = designs(Xk_); yk = mk.P_bms.values; sk = mk.segid.values.astype(object); gk = ~mk.action.isin(NONGEST).values
    for key in ("proposed", "shared", "reference"):
        Xs = Dk[key]; c = g.fit_bounded(Xs[~gk], yk[~gk], **KW); ca = g.fit_bounded(Xs, yk, **KW); e = seg_mean((Xs.values @ c.values - yk)[gk], sk[gk]); E_NG[(label, key)] = e
        r = dict(sensor_handling=label, averages_over_several_frames=int(averaging), structure=LABEL[key], fitted_parameters=n_fitted(Xs), rows_all_data=len(yk), rows_in_fit_without_gestures=int((~gk).sum()),
                 segments_in_fit_without_gestures=len(set(sk[~gk])), **summary(e))
        if key == "reference":
            r.update(arm_joint_type_coefficients=len(ARM_TYPES), arm_joint_type_coefficients_estimated_as_zero_without_gestures=int(sum(abs(c["cu_" + t]) < TOL for t in ARM_TYPES)),
                     arm_joint_type_coefficients_estimated_as_zero_all_data=int(sum(abs(ca["cu_" + t]) < TOL for t in ARM_TYPES)))
        else:
            r.update(b_N5020_arm_fit_without_gestures=c["cu_N5020_arm"], b_N5020_arm_fit_on_all_data=ca["cu_N5020_arm"], b_W4010_fit_without_gestures=c["cu_W4010"], b_W4010_fit_on_all_data=ca["cu_W4010"])
        NG.append(r)
        for name in Xs.columns: NGC.append(dict(sensor_handling=label, structure=LABEL[key], coefficient=name, value_fit_without_gestures=c[name], value_fit_on_all_data=ca[name], bound_fit_without_gestures=bound_of(name, c[name])))
NG = pd.DataFrame(NG)
for c_ in [c_ for c_ in NG.columns if c_.startswith("arm_joint_type")]: NG[c_] = NG[c_].astype("Int64")
save(NG, "validation_summary_no_gesture_split.csv"); save(pd.DataFrame(NGC), "validation_summary_no_gesture_coefficients.csv")
for key in ("proposed", "shared", "reference"):
    x = NG[NG.structure == LABEL[key]]; xa = x[x.averages_over_several_frames == 1]
    add(P4, "error_on_gestures_min_over_averaging_handlings_" + key, xa.mean_absolute_error_W.min(), "W", "structure '%s', no gesture data in the fit: smallest mean absolute error on the gesture segments over the %d handlings of the sensor response that average over several frames (%s)" % (LABEL[key], len(xa), "; ".join(xa.sensor_handling)))
    add(P4, "error_on_gestures_max_over_averaging_handlings_" + key, xa.mean_absolute_error_W.max(), "W", "largest mean absolute error over the same handlings")
    add(P4, "largest_error_on_gestures_min_over_averaging_handlings_" + key, xa.largest_error_W.min(), "W", "smallest of the largest errors of a gesture segment over the same handlings")
    add(P4, "largest_error_on_gestures_max_over_averaging_handlings_" + key, xa.largest_error_W.max(), "W", "largest of the largest errors of a gesture segment over the same handlings")
    add(P4, "error_on_gestures_min_over_all_handlings_" + key, x.mean_absolute_error_W.min(), "W", "smallest mean absolute error on the gesture segments over all %d handlings of Table 7 and Section 3.3" % len(x))
    add(P4, "error_on_gestures_max_over_all_handlings_" + key, x.mean_absolute_error_W.max(), "W", "largest mean absolute error over all %d handlings" % len(x))
x = NG.pivot(index="sensor_handling", columns="structure", values="mean_absolute_error_W")
add(P4, "handlings_in_which_the_proposed_model_has_the_smaller_error", (x[LABEL["proposed"]] < x[LABEL["reference"]]).sum(), "", "handlings of the sensor response, of %d, in which the error on gestures of the proposed model is below that of the reference structure" % len(x))
add(P4, "handlings_in_which_shared_coefficients_have_the_smaller_error", (x[LABEL["shared"]] < x[LABEL["reference"]]).sum(), "", "handlings, of %d, in which shared coefficients without the temperature factor have the smaller error than the reference structure" % len(x))
for name in ("cu_N5020_arm", "cu_W4010", "const", "mech_neg"):
    r = C_NG.loc[name]; lab = COEF_LABEL[name]; u = "W" if name == "const" else ("" if name == "mech_neg" else "W N^-2 m^-2")
    add(P4, name + "_fit_without_gestures", r["value"], u, "%s: proposed model fitted without the gesture segments, response of Eq. (1)" % lab)
    add(P4, name + "_fit_without_gestures_interval_segments_low", r["segments_lo"], u, "lower end of its 95%% interval, %d resamples of the segments of that fit" % N_SEG)
    add(P4, name + "_fit_without_gestures_interval_segments_high", r["segments_hi"], u, "upper end of that interval")
    add(P4, name + "_fit_without_gestures_interval_sessions_low", r["sessions_lo"], u, "lower end of its 95%% interval, %d resamples of the sessions of that fit" % N_SES)
    add(P4, name + "_fit_without_gestures_interval_sessions_high", r["sessions_hi"], u, "upper end of that interval")
    add(P4, name + "_fit_on_all_data", C_ALL.loc[name, "value"], u, "%s: proposed model fitted on all data (Table 3)" % lab)
add(P4, "rows_in_fit_without_gestures", (~gest).sum(), "", "rows of the fit without the gesture segments")
add(P4, "segments_in_fit_without_gestures", len(set(segid[~gest])), "", "segments of the fit without gestures (standing, locomotion, squat)")
add(P4, "sessions_in_fit_without_gestures", len(set(boots[~gest])), "", "sessions with a segment in the fit without gestures")
add(P4, "gesture_segments", len(set(segid[gest])), "", "gesture segments (test segments of this split)")
add(P4, "sessions_of_the_gesture_segments", len(set(boots[gest])), "", "sessions that hold gesture segments")
add(P4, "sessions_with_segments_on_both_sides", len(set(boots[gest]) & set(boots[~gest])), "", "sessions that hold both gesture segments (test) and other segments (fit): the split is not disjoint by session")
# (a) test segments or test sessions resampled, coefficients fixed: intervals of the error on gestures and of the difference between the structures, both fits kept as they are
ep, er = E_NG[(HANDLINGS[0][0], "proposed")], E_NG[(HANDLINGS[0][0], "reference")]; er = er.reindex(ep.index); tsid = np.array(ep.index, object); tb = SEG.boot.reindex(ep.index).values
for kind, grp, n, seed in (("segments", tsid, N_SEG, SEED_SEG), ("sessions", tb, N_SES, SEED_SES)):
    pool, dr = draws(grp, n, seed); rows_of = {s: np.where(grp == s)[0] for s in pool}
    v = np.array([[np.abs(ep.values[ii]).mean(), np.abs(er.values[ii]).mean()] for ii in (np.concatenate([rows_of[s] for s in d]) for d in dr)])
    for nm, col in (("proposed", v[:, 0]), ("reference", v[:, 1]), ("reference_minus_proposed", v[:, 1] - v[:, 0])):
        add(P4, "error_on_gestures_%s_interval_test_%s_resampled_coefficients_fixed_low" % (nm, kind), np.percentile(col, 2.5), "W", "response of Eq. (1), coefficients kept as fitted without gestures: lower end of the 95%% interval of the mean absolute error on gestures (%s), %d resamples of the test %s" % (nm.replace("_", " "), n, kind))
        add(P4, "error_on_gestures_%s_interval_test_%s_resampled_coefficients_fixed_high" % (nm, kind), np.percentile(col, 97.5), "W", "upper end of that interval")
add(P4, "error_on_gestures_reference_minus_proposed", er.abs().mean() - ep.abs().mean(), "W", "response of Eq. (1): mean absolute error on gestures of the reference structure minus that of the proposed model")
add(P4, "gesture_segments_with_smaller_error_of_the_proposed_model", (ep.abs() < er.abs()).sum(), "", "gesture segments, of %d, whose absolute error is smaller with the proposed model than with the reference structure" % len(ep))
# (b) fit segments or fit sessions resampled, both refitted: the same difference with the rows of the fit drawn by segment or by session and both structures fitted to every resample; the gesture segments are not resampled
PAIR = ("proposed", "reference"); XF = {k_: D[k_][~gest].reset_index(drop=True) for k_ in PAIR}; yf = y[~gest]          # rows of the fit without gestures, response of Eq. (1)
XG = {k_: D[k_][gest].groupby(segid[gest]).mean() for k_ in PAIR}; yg = ybar[XG["proposed"].index].values                # gesture segments as means over their rows: the error of a segment mean is linear in the rows
def refit_error(key, ii):
    """Mean absolute error on the gesture segments of the structure `key` fitted on the rows `ii` of the fit without gestures."""
    return float(np.abs(XG[key].values @ g.fit_bounded(XF[key].iloc[ii], yf[ii], **KW).values - yg).mean())
def determined(key, ii):
    """True if the regressors of the fitted coefficients of the structure `key` are linearly independent on the rows `ii` (columns scaled to unit root mean square, as in g1power.fit_bounded)."""
    A = XF[key].iloc[ii][[c_ for c_ in XF[key].columns if c_ not in KW["fixed"]]].values; sc = np.sqrt((A ** 2).mean(0)); sc[sc == 0] = 1.0
    return bool(np.linalg.matrix_rank(A / sc) == A.shape[1])
every = np.arange(len(yf)); assert abs(refit_error("reference", every) - refit_error("proposed", every) - (er.abs().mean() - ep.abs().mean())) < 1e-9          # no resampling: the difference stored above
REFIT = {}
for kind, grp, seed in (("segments", segid[~gest], SEED_SEG), ("sessions", boots[~gest], SEED_SES)):
    pool, dr = draws(grp, N_REFIT, seed); rows_of = {s: np.where(grp == s)[0] for s in pool}; tag = "fit_%s_resampled_both_refitted" % kind; REFIT[kind] = len(pool)
    fitted = [ii for ii in (np.concatenate([rows_of[s] for s in d]) for d in dr) if all(determined(k_, ii) for k_ in PAIR)]          # the resamples in which both fits are determined
    dd = np.array([refit_error("reference", ii) - refit_error("proposed", ii) for ii in fitted])
    what = "response of Eq. (1), the %d %s of the fit without gestures resampled with replacement (%d resamples, seed %d) and both structures refitted on every resample" % (len(pool), kind, N_REFIT, seed)
    add(P4, "error_on_gestures_reference_minus_proposed_%s_percentile_2p5" % tag, np.percentile(dd, 2.5), "W", what + ": percentile 2.5 of the mean absolute error on the %d gesture segments of the reference structure minus that of the proposed model" % len(yg))
    add(P4, "error_on_gestures_reference_minus_proposed_%s_percentile_50" % tag, np.percentile(dd, 50), "W", "percentile 50 (median) of that difference")
    add(P4, "error_on_gestures_reference_minus_proposed_%s_percentile_97p5" % tag, np.percentile(dd, 97.5), "W", "percentile 97.5 of that difference")
    add(P4, "resamples_with_larger_error_of_the_reference_structure_percent_%s" % tag, 100 * (dd > 0).mean(), "%", "fitted resamples of the %s of the fit, in per cent, in which the reference structure has the larger mean absolute error on gestures than the proposed model" % kind)
    add(P4, "resamples_fitted_%s" % tag, len(dd), "", "resamples of the %s of the fit in which both structures were fitted; the three percentiles and the percentage refer to them" % kind)
    add(P4, "resamples_not_fitted_%s" % tag, N_REFIT - len(dd), "", "resamples of the %s of the fit left out because the regressors of one of the two structures are linearly dependent on the rows of the resample" % kind)

# ================================================================== 5. mechanical terms: fits without locomotion and without single sessions; correlation of the two regressors
P5 = "5 mechanical terms"
C_NL = fit_with_intervals(D["proposed"], ~loco); store_fit("without locomotion", C_NL, ~loco, C_ALL)
C_SES = {}
for b in SESSIONS:
    C_SES[b] = fit_with_intervals(D["proposed"], boots != b)
    store_fit("without session %d%s" % (b + 1, " (a session with locomotion)" if b in LOCO_SESSIONS else ""), C_SES[b], boots != b, C_ALL)
eta_folds = pd.Series({b: C_SES[b].loc["mech_neg", "value"] for b in SESSIONS})
add(P5, "sessions_with_locomotion", len(LOCO_SESSIONS), "", "sessions that hold locomotion segments: sessions %s" % ", ".join(str(b + 1) for b in LOCO_SESSIONS))
add(P5, "segments_other_than_locomotion_in_these_sessions", len(set(segid[np.isin(boots, LOCO_SESSIONS) & ~loco])), "", "segments of these sessions that are not locomotion")
add(P5, "locomotion_segments", len(set(segid[loco])), "", "locomotion segments (walking forward, stepping in place, turning)")
add(P5, "locomotion_rows", loco.sum(), "", "rows of the fit in locomotion segments")
def eta_stats(tag, tab, what):
    r = tab.loc["mech_neg"]
    add(P5, "eta_" + tag, r["value"], "", "braking coefficient eta, %s" % what)
    add(P5, "eta_%s_interval_segments_low" % tag, r["segments_lo"], "", "lower end of its 95%% interval, %d resamples of the segments of that fit" % N_SEG)
    add(P5, "eta_%s_interval_segments_high" % tag, r["segments_hi"], "", "upper end of that interval")
    add(P5, "eta_%s_interval_sessions_low" % tag, r["sessions_lo"], "", "lower end of its 95%% interval, %d resamples of the sessions of that fit" % N_SES)
    add(P5, "eta_%s_interval_sessions_high" % tag, r["sessions_hi"], "", "upper end of that interval")
    add(P5, "eta_%s_on_a_bound" % tag, int(bound_of("mech_neg", r["value"]) != ""), "", "1 if this value lies on the bound zero or one, 0 otherwise")
    if tab is C_ALL: return
    ch = 100 * (tab.loc[CU8, "value"] / C_ALL.loc[CU8, "value"] - 1)
    add(P5, "largest_change_of_a_copper_coefficient_" + tag, ch[ch.abs().idxmax()], "%", "%s: largest change of one of the eight copper-loss coefficients against the fit on all data (%s)" % (what, COEF_LABEL[ch.abs().idxmax()]))
    add(P5, "copper_coefficients_inside_the_segment_interval_" + tag, sum(C_ALL.loc[c_, "segments_lo"] <= tab.loc[c_, "value"] <= C_ALL.loc[c_, "segments_hi"] for c_ in CU8), "", "%s: copper-loss coefficients, of eight, inside the interval of the fit on all data with segments resampled" % what)
    add(P5, "copper_coefficients_inside_the_session_interval_" + tag, sum(C_ALL.loc[c_, "sessions_lo"] <= tab.loc[c_, "value"] <= C_ALL.loc[c_, "sessions_hi"] for c_ in CU8), "", "%s: copper-loss coefficients, of eight, inside the interval of the fit on all data with sessions resampled" % what)
eta_stats("all_data", C_ALL, "fit on all data (Table 3)")
eta_stats("without_locomotion", C_NL, "fit without the locomotion segments")
for b in LOCO_SESSIONS: eta_stats("without_session_%d" % (b + 1), C_SES[b], "fit without session %d" % (b + 1))
add(P5, "eta_min_over_session_folds", eta_folds.min(), "", "smallest braking coefficient over the %d fits that withhold one session (session %d withheld)" % (nS, eta_folds.idxmin() + 1))
add(P5, "eta_max_over_session_folds", eta_folds.max(), "", "largest braking coefficient over these fits (session %d withheld)" % (eta_folds.idxmax() + 1))
add(P5, "session_folds_with_eta_on_a_bound", sum(bound_of("mech_neg", v) != "" for v in eta_folds), "", "fits that withhold one session in which the braking coefficient lies on the bound zero or one")
drv = D["proposed"]["mech_pos"].values; brk = -D["proposed"]["mech_neg"].values          # driving power and magnitude of the braking power on the rows of the fit (W)
frames = designs(FR)["proposed"]; f_drv = frames["mech_pos"].values[nd]; f_brk = -frames["mech_neg"].values[nd]; f_loco = df.action.isin(g.LOCO).values[nd]
for tag, what, m, fm in (("all_rows", "all rows of the fit", ALL, np.ones(nd.sum(), bool)), ("locomotion", "rows of the locomotion segments", loco, f_loco), ("other", "rows of the other segments", ~loco, ~f_loco)):
    add(P5, "rows_" + tag, m.sum(), "", "number of rows: %s" % what)
    add(P5, "correlation_driving_braking_" + tag, np.corrcoef(drv[m], brk[m])[0, 1], "", "Pearson correlation between the regressor of the driving mechanical power and the magnitude of the regressor of the braking mechanical power, after the sensor response, %s (opposite sign between the regressors as defined, because the braking regressor is negative)" % what)
    add(P5, "mean_driving_power_" + tag, drv[m].mean(), "W", "mean of the driving mechanical power, sum over the joints of max(tau dq, 0), %s" % what)
    add(P5, "mean_braking_power_" + tag, brk[m].mean(), "W", "mean magnitude of the braking mechanical power, sum over the joints of -min(tau dq, 0), %s" % what)
    add(P5, "correlation_driving_braking_frames_" + tag, np.corrcoef(f_drv[fm], f_brk[fm])[0, 1], "", "alternative: the same correlation frame by frame, before the sensor response, frames outside the damping state (%s, %d frames)" % (what.replace("rows", "frames").replace(" of the fit", ""), fm.sum()))

# ================================================================== 6. one constant term per session
P6 = "6 one constant per session"
DUM = ["session_%d" % (b + 1) for b in SESSIONS]
XI = pd.concat([pd.DataFrame({d_: (boots == b).astype(float) for d_, b in zip(DUM, SESSIONS)}, index=D["proposed"].index), D["proposed"].drop(columns="const")], axis=1)
KWI = dict(lower={d_: -np.inf for d_ in DUM}, **KW)
C_INT = fit_with_intervals(XI, ALL, KWI); store_fit("all data, one constant per session", C_INT, ALL, C_ALL, constant="one constant per session")
rmse = lambda Xs, c: float(np.sqrt(np.mean((Xs.values @ c.values - y) ** 2)))
add(P6, "fitted_parameters_one_constant", n_fitted(D["proposed"]), "", "fitted parameters of the proposed model with one constant")
add(P6, "fitted_parameters_one_constant_per_session", n_fitted(XI), "", "fitted parameters with one constant per session")
add(P6, "rmse_rows_one_constant", rmse(D["proposed"], C_ALL["value"]), "W", "root-mean-square residual over the rows of the fit, one constant, all data")
add(P6, "rmse_rows_one_constant_per_session", rmse(XI, C_INT["value"]), "W", "the same with one constant per session")
P0S = C_INT.loc[DUM, "value"]
add(P6, "session_constant_min", P0S.min(), "W", "smallest of the nine session constants (%s)" % P0S.idxmin().replace("_", " "))
add(P6, "session_constant_max", P0S.max(), "W", "largest of the nine session constants (%s)" % P0S.idxmax().replace("_", " "))
add(P6, "session_constant_mean", P0S.mean(), "W", "mean of the nine session constants, each session with equal weight")
add(P6, "session_constant_sd", P0S.std(ddof=1), "W", "standard deviation of the nine session constants (n - 1)")
add(P6, "constant_all_data_one_constant", C_ALL.loc["const", "value"], "W", "P0 of the fit with one constant (Table 3)")
chg = 100 * (C_INT.loc[CU8, "value"] / C_ALL.loc[CU8, "value"] - 1)
for c_ in CU8 + ["mech_neg"]:
    add(P6, c_ + "_one_constant_per_session", C_INT.loc[c_, "value"], "" if c_ == "mech_neg" else "W N^-2 m^-2", "%s with one constant per session" % COEF_LABEL[c_])
    add(P6, c_ + "_one_constant", C_ALL.loc[c_, "value"], "" if c_ == "mech_neg" else "W N^-2 m^-2", "%s with one constant (Table 3)" % COEF_LABEL[c_])
    add(P6, c_ + "_change", 100 * (C_INT.loc[c_, "value"] / C_ALL.loc[c_, "value"] - 1), "%", "change of %s with one constant per session against one constant" % COEF_LABEL[c_])
add(P6, "largest_change_of_a_copper_coefficient", chg[chg.abs().idxmax()], "%", "largest change of one of the eight copper-loss coefficients (%s)" % COEF_LABEL[chg.abs().idxmax()])
add(P6, "copper_coefficients_changed_by_less_than_10_percent", (chg.abs() < 10).sum(), "", "copper-loss coefficients, of eight, that change by less than 10%")
add(P6, "copper_coefficients_inside_the_segment_interval_of_table_3", sum(C_ALL.loc[c_, "segments_lo"] <= C_INT.loc[c_, "value"] <= C_ALL.loc[c_, "segments_hi"] for c_ in CU8), "", "copper-loss coefficients, of eight, whose value with one constant per session lies inside the interval of Table 3 with segments resampled")
add(P6, "copper_coefficients_inside_the_session_interval_of_table_3", sum(C_ALL.loc[c_, "sessions_lo"] <= C_INT.loc[c_, "value"] <= C_ALL.loc[c_, "sessions_hi"] for c_ in CU8), "", "the same for the interval of Table 3 with sessions resampled")
add(P6, "copper_coefficients_identified_segments_resampled", sum(C_INT.loc[c_, "segments_lo"] > 0.02 * C_INT.loc[c_, "value"] for c_ in CU8), "", "copper-loss coefficients, of eight, identified with one constant per session by the rule of Section 2.8 (lower end of the interval above 2% of the value), segments resampled")
add(P6, "copper_coefficients_identified_sessions_resampled", sum(C_INT.loc[c_, "sessions_lo"] > 0.02 * C_INT.loc[c_, "value"] for c_ in CU8), "", "the same with sessions resampled")
FT = pd.DataFrame(FITS)
for c_ in [c_ for c_ in FT.columns if c_.startswith("inside_interval")]: FT[c_] = FT[c_].astype("Int64")          # empty for the session constants, which the fit with one constant does not have
save(FT, "validation_summary_fit_coefficients.csv")

# ================================================================== 7. energy of the moving window of locomotion (Table 5): counts and stored errors
P7 = "7 locomotion energy"
W5 = read_table("table5_energy_segments.csv"); T5 = read_table("table5_energy_summary.csv"); LW = None
if W5 is not None and T5 is not None:
    used = W5[W5.in_energy_table == 1].copy(); out5 = W5[W5.in_energy_table != 1]
    def other_session_mean(col):
        """For every window: mean of `col` over the windows of the same motion in the other session(s)."""
        return np.array([used.loc[(used.action == a) & (used.session != s), col].mean() for a, s in zip(used.action, used.session)])
    used["baseline_error_pct"] = 100 * (other_session_mean("window_mean_power_measured_W") / used.window_mean_power_measured_W - 1)          # error of the mean power = error of the energy, in per cent
    used["baseline_error_pct_above"] = used.baseline_error_pct * used.window_energy_measured_J / used.window_energy_above_constant_term_J    # the same error in per cent of the energy above the constant term
    used["baseline_error_pct_rounded_limits"] = 100 * (other_session_mean("window_mean_power_measured_limits_rounded_W") / used.window_mean_power_measured_limits_rounded_W - 1)
    def win_row(group, kind, x):
        return dict(grouped_by=kind, group=group, windows=len(x), sessions=x.session.nunique(), commanded_motions=x.action.nunique(), window_duration_min_s=x.window_duration_s.min(), window_duration_max_s=x.window_duration_s.max(),
                    bms_readings_min=x.bms_readings_in_window.min(), bms_readings_max=x.bms_readings_in_window.max(), mean_absolute_error_percent=x.window_energy_error_pct.abs().mean(),
                    mean_absolute_error_percent_of_energy_above_constant_term=x.window_energy_error_pct_of_energy_above_constant_term.abs().mean(), largest_error_percent=x.window_energy_error_pct.abs().max(),
                    measured_mean_power_limits_rounded_W=x.window_mean_power_measured_limits_rounded_W.mean(), measured_mean_power_sd_between_windows_limits_rounded_W=x.window_mean_power_measured_limits_rounded_W.std(ddof=1),
                    measured_mean_power_min_limits_rounded_W=x.window_mean_power_measured_limits_rounded_W.min(), measured_mean_power_max_limits_rounded_W=x.window_mean_power_measured_limits_rounded_W.max(),
                    measured_mean_power_limits_not_rounded_W=x.window_mean_power_measured_W.mean(), measured_mean_power_sd_between_windows_limits_not_rounded_W=x.window_mean_power_measured_W.std(ddof=1),
                    mean_of_same_motion_in_other_session_mean_absolute_error_percent=x.baseline_error_pct.abs().mean(),
                    mean_of_same_motion_in_other_session_mean_absolute_error_percent_of_energy_above_constant_term=x.baseline_error_pct_above.abs().mean(),
                    mean_of_same_motion_in_other_session_bias_percent=x.baseline_error_pct.mean(), mean_of_same_motion_in_other_session_largest_error_percent=x.baseline_error_pct.abs().max())
    LW = [win_row("all", "all", used)] + [win_row(a, "motion", x) for a, x in used.groupby("action", sort=False)] + [win_row("session %d" % s, "session", x) for s, x in used.groupby("session")]
    LW += [win_row("%s, session %d" % (a, s), "motion and session", x) for (a, s), x in used.groupby(["action", "session"], sort=False)]
    LW = pd.DataFrame(LW); save(LW, "validation_summary_locomotion_windows.csv")
    add(P7, "windows", len(used), "", "moving windows behind the error over all windows of Table 5 (analysis/table5_energy_segments.csv, in_energy_table = 1)")
    add(P7, "sessions", used.session.nunique(), "", "sessions of these windows: sessions %s" % ", ".join(str(s) for s in sorted(used.session.unique())))
    add(P7, "commanded_motions", used.action.nunique(), "", "commanded motions of these windows: %s" % ", ".join(used.action.unique()))
    add(P7, "windows_per_motion_min", used.groupby("action").size().min(), "", "smallest number of windows of one motion")
    add(P7, "windows_per_motion_max", used.groupby("action").size().max(), "", "largest number of windows of one motion")
    add(P7, "windows_per_motion_and_session_min", used.groupby(["action", "session"]).size().min(), "", "smallest number of windows of one motion in one session")
    add(P7, "windows_left_out", len(out5), "", "locomotion segments whose window is left out: %s" % "; ".join("%d x %s, session %d (%s)" % (len(x), a, s, r_) for (a, s, r_), x in out5.groupby(["action", "session", "energy_table_exclusion"])))
    add(P7, "bms_readings_per_window_min", used.bms_readings_in_window.min(), "", "smallest number of BMS readings in a window")
    for _, r in T5[T5.grouped_by == "all"].iterrows():
        tag = "table_s1_limits" if r.source == "Table S1" else "telemetry_limits"; what = "window limits %s (rows '%s' of analysis/table5_energy_summary.csv)" % (r.window_limits, r.source)
        add(P7, "mean_absolute_error_percent_" + tag, r.mean_absolute_error_pct, "%", "stored mean absolute error of the window energy over all windows, mean of the percentages of the windows; " + what)
        add(P7, "mean_absolute_error_percent_of_energy_above_constant_term_" + tag, r.mean_absolute_error_pct_of_energy_above_constant_term, "%", "stored mean absolute error relative to the measured energy above the constant term, E - P0 x duration, mean of the percentages of the windows; " + what)
        add(P7, "mean_absolute_error_J_" + tag, r.mean_absolute_error_J, "J", "stored mean absolute error of the window energy; " + what)
        add(P7, "bias_J_" + tag, r.bias_J, "J", "stored mean error of the window energy; " + what)
        add(P7, "bias_percent_" + tag, r.bias_pct, "%", "stored mean of the errors in per cent of the window energy (a mean of percentages, so its sign can differ from that of the bias in J); " + what)
        add(P7, "largest_error_percent_" + tag, r.largest_error_pct, "%", "stored largest error of a window in per cent; " + what)
    for a, x in used.groupby("action", sort=False):          # spread between the windows of one motion, under both conventions of the window limits
        pr, pn = x.window_mean_power_measured_limits_rounded_W, x.window_mean_power_measured_W; a_ = a.replace(" ", "_")
        add(P7, "measured_mean_power_sd_limits_rounded_" + a_, pr.std(ddof=1), "W", "standard deviation (n - 1) of the measured mean power between the %d windows of '%s' (mean %.1f W; window limits rounded to 0.1 s, as in Table 5)" % (len(x), a, pr.mean()))
        add(P7, "measured_mean_power_mean_limits_rounded_" + a_, pr.mean(), "W", "mean of the measured mean power of the %d windows of '%s', window limits rounded to 0.1 s, as in Table 5 (column window_mean_power_measured_limits_rounded_W of analysis/table5_energy_segments.csv)" % (len(x), a))
        add(P7, "measured_mean_power_sd_limits_not_rounded_" + a_, pn.std(ddof=1), "W", "standard deviation (n - 1) of the measured mean power between the %d windows of '%s' with the window limits not rounded (column window_mean_power_measured_W of analysis/table5_energy_segments.csv; mean %.1f W)" % (len(x), a, pn.mean()))
        add(P7, "measured_mean_power_mean_limits_not_rounded_" + a_, pn.mean(), "W", "mean of the measured mean power of the %d windows of '%s' with the window limits not rounded" % (len(x), a))
    D_BL = "baseline: mean power of a window predicted by the mean of the measured mean powers of the windows of the same motion in the other session"
    add(P7, "baseline_mean_absolute_error_percent", used.baseline_error_pct.abs().mean(), "%", D_BL + "; mean absolute error in per cent of the window energy over the %d windows (window limits not rounded)" % len(used))
    add(P7, "baseline_mean_absolute_error_percent_of_energy_above_constant_term", used.baseline_error_pct_above.abs().mean(), "%", "the same error relative to the stored energy above the constant term")
    add(P7, "baseline_bias_percent", used.baseline_error_pct.mean(), "%", "mean of the errors of this baseline in per cent of the window energy")
    add(P7, "baseline_largest_error_percent", used.baseline_error_pct.abs().max(), "%", "largest error of a window with this baseline")
    add(P7, "baseline_mean_absolute_error_percent_rounded_limits", used.baseline_error_pct_rounded_limits.abs().mean(), "%", "alternative: mean absolute error of this baseline with the mean power of the windows taken with the window limits rounded to 0.1 s, as in Table 5")
    for a, x in used.groupby("action", sort=False):
        add(P7, "baseline_mean_absolute_error_percent_" + a.replace(" ", "_"), x.baseline_error_pct.abs().mean(), "%", "mean absolute error of this baseline over the %d windows of '%s' (model: %.3f%%)" % (len(x), a, x.window_energy_error_pct.abs().mean()))
    add(P7, "windows_with_smaller_error_of_the_model_than_of_the_baseline", (used.window_energy_error_pct.abs() < used.baseline_error_pct.abs()).sum(), "", "windows, of %d, in which the model has the smaller absolute error than this baseline" % len(used))

ST = pd.DataFrame(STAT); assert not ST.duplicated(["part", "name"]).any()
save(ST, "validation_summary_statistics.csv")

# ================================================================== printed report
v = ST.set_index(["part", "name"]).value
def sv(part, *names): return tuple(v[(part, n)] for n in names)
def check(label, a, b): print("   check against %s: largest difference %.1e" % (label, float(np.nanmax(np.abs(np.asarray(a, float) - np.asarray(b, float))))))
print("rows of the fit %d, segments %d, sessions %d, recording days %d, action classes %d" % (len(y), len(ybar), nS, len(DAYS), len(CLASSES)))
print("\n== 1. accuracy by session: proposed model, session withheld (W; bias is predicted minus measured) ==")
print(S1.round(2).to_string(index=False))
print("over all %d segments: mean absolute error %.3f W, largest %.2f W, bias %+.2f W" % ((len(e1),) + sv(P1, "held_out_session_error_all_segments", "held_out_session_error_all_segments_largest", "held_out_session_bias_all_segments")))
print("mean of the %d session errors, equal weight per session: %.3f W (sd between sessions %.3f W); 95%% interval with t(0.975; %d) = %.3f: %.2f to %.2f W; median %.2f W" % (
    (nS,) + sv(P1, "session_error_mean_equal_weight", "session_error_sd_between_sessions") + (nS - 1,) + sv(P1, "student_t_quantile_sessions", "session_error_mean_interval_low", "session_error_mean_interval_high", "session_error_median")))
print("session bias: %.2f to %+.2f W, sd %.2f W; sessions in which all errors have one sign: %d; the three largest sessions hold %d segments (session errors up to %.2f W)" % sv(
    P1, "session_bias_min", "session_bias_max", "session_bias_sd", "sessions_with_all_errors_of_one_sign", "segments_in_the_three_largest_sessions", "error_of_the_three_largest_sessions_max"))
print("alternative, error over all segments with whole sessions resampled: %.2f to %.2f W (%d resamples); %.2f to %.2f W (all %d resamples)" % (
    sv(P1, "error_all_segments_interval_sessions_resampled_low", "error_all_segments_interval_sessions_resampled_high") + (N_SES,) + sv(P1, "error_all_segments_interval_all_resamples_low", "error_all_segments_interval_all_resamples_high") + (len(MULTISETS),)))
if NI is not None:
    print("interval of Eq. (4), mean sd %.2f W: %d of %d segments inside +- 1.96 sd (sessions with a segment outside: %d); %d of %d inside +- t(0.975; %d) sd = %.3f sd (sessions with a segment outside: %d)" % (
        v[(P1, "eq4_mean_sd")], v[(P1, "eq4_segments_inside_1p96_sd")], len(NI), v[(P1, "eq4_sessions_with_a_segment_outside_1p96_sd")], v[(P1, "eq4_segments_inside_student_t")], len(NI), nS - 2, v[(P1, "eq4_student_t_quantile")],
        v[(P1, "eq4_sessions_with_a_segment_outside_student_t")]))
else: print("analysis/rev_nested_interval.csv not found: coverage of Eq. (4) not computed")
t = read_table("rev_per_session.csv")
if t is not None: check("analysis/rev_per_session.csv (mae, bias, largest)", S1[["mean_absolute_error_W", "bias_W", "largest_error_W"]].values, t[["mae", "bias", "largest"]].values)

print("\n== 2. held-out day: recording day withheld with all its sessions (W) ==")
x = HD[HD.model == LABEL["proposed"]].drop(columns="model"); print("proposed model:"); print(x.round(2).to_string(index=False))
piv = HD.assign(cell=["%.2f / %.1f" % (a, b) for a, b in zip(HD.mean_absolute_error_W, HD.largest_error_W)]).pivot(index="model", columns="day", values="cell").reindex([LABEL[k_] for k_ in ORDER])
print("mean absolute error / largest error by model and day:"); print(piv.to_string())
t = read_table("v2_holdout_splits.csv")
if t is not None:
    for key, lab in (("proposed", "v2"), ("shared", "tied"), ("reference", "v1")):
        a = HD[(HD.model == LABEL[key]) & ~HD.day.str.startswith("all")]; b = t[(t.model == lab) & t.test.str.startswith("held-out date")]
        check("analysis/v2_holdout_splits.csv, model %s (mae, max, bias per day)" % lab, a[["mean_absolute_error_W", "largest_error_W", "bias_W"]].values, b[["mae", "max", "bias"]].values)

print("\n== 3. simple baselines: mean absolute error / largest error of the segment mean (W) ==")
piv = BL.pivot(index="model", columns="split", values="cell_for_table_6").reindex([LABEL[k_] for k_ in ORDER])[list(SPLITS)]; print(piv.to_string())
print("mean absolute error relative to that of the mean power of the training segments:")
print(BL.pivot(index="model", columns="split", values="error_relative_to_training_mean").reindex([LABEL[k_] for k_ in ORDER])[list(SPLITS)].round(3).to_string())
print("test segments whose class is absent from the training data (class-mean baseline): " + ", ".join("%s %d of %d" % (s, ABSENT[("class", s)], len(ERR[("class", s)])) for s in SPLITS))
print("one copper-loss coefficient for all joints, all data: b = %.4f W N^-2 m^-2, P0 = %.2f W, eta = %.2f; measured segment means: mean %.1f W, sd %.1f W" % sv(
    P3, "single_coefficient_all_data", "single_coefficient_P0_all_data", "single_coefficient_eta_all_data", "measured_segment_mean_power_mean", "measured_segment_mean_power_sd"))
if t is not None:
    name = {"held-out session": "held-out power-on session (9 folds)", "held-out action class": "held-out action class (12 folds)", "no gestures -> gestures": "fit without arm gestures, test on arm gestures",
            "no locomotion -> locomotion": "fit without locomotion, test on locomotion"}
    a = [[BL[(BL.model == LABEL[k_]) & (BL.split == s)][c_].iloc[0] for c_ in ("mean_absolute_error_W", "largest_error_W", "bias_W")] for k_ in ("proposed", "shared", "reference") for s in name]
    b = [[t[(t.model == m_) & (t.test == name[s])][c_].iloc[0] for c_ in ("mae", "max", "bias")] for m_ in ("v2", "tied", "v1") for s in name]
    check("analysis/v2_holdout_splits.csv, three structures on the four splits of Table 6", a, b)

print("\n== 4. no gesture data in the fit: error on the %d gesture segments (W) and arm coefficients (W N^-2 m^-2) ==" % len(ep))
print("fit without gestures: %d rows, %d segments of %d sessions; gesture segments in %d sessions, of which %d also have segments in the fit" % sv(
    P4, "rows_in_fit_without_gestures", "segments_in_fit_without_gestures", "sessions_in_fit_without_gestures", "sessions_of_the_gesture_segments", "sessions_with_segments_on_both_sides"))
print("proposed model, response of Eq. (1): value without gestures (interval, segments resampled; interval, sessions resampled) | value on all data (intervals of Table 3)")
for name in D["proposed"].columns:
    if name == "mech_pos": continue
    a, b = C_NG.loc[name], C_ALL.loc[name]
    print("   %-52s %9.4f (%.4f to %.4f; %.4f to %.4f) %-19s | %9.4f (%.4f to %.4f; %.4f to %.4f)" % (COEF_LABEL[name], a["value"], a["segments_lo"], a["segments_hi"], a["sessions_lo"], a["sessions_hi"],
          bound_of(name, a["value"]), b["value"], b["segments_lo"], b["segments_hi"], b["sessions_lo"], b["sessions_hi"]))
print("error on gestures by handling of the sensor response: mean absolute error / largest error (bias)")
for label, _, _ in HANDLINGS:
    x = NG[NG.sensor_handling == label].set_index("structure")
    print("   %-90s" % label + " | ".join("%s %5.2f / %5.1f (%+6.2f)" % (k_, x.mean_absolute_error_W[LABEL[k_]], x.largest_error_W[LABEL[k_]], x.bias_W[LABEL[k_]]) for k_ in ("proposed", "shared", "reference")))
    r = x.loc[LABEL["proposed"]]; q = x.loc[LABEL["reference"]]
    print("   %-90s" % "" + "proposed: b N5020 arm %.4f (all data %.4f), b W4010 %.4f (all data %.4f); reference: %d of %d arm joint-type coefficients zero (all data %d)" % (
        r.b_N5020_arm_fit_without_gestures, r.b_N5020_arm_fit_on_all_data, r.b_W4010_fit_without_gestures, r.b_W4010_fit_on_all_data, q.arm_joint_type_coefficients_estimated_as_zero_without_gestures,
        q.arm_joint_type_coefficients, q.arm_joint_type_coefficients_estimated_as_zero_all_data))
for key in ("proposed", "shared", "reference"):
    print("range over the handlings, %-55s averaging over several frames: %.2f to %.2f W (largest error %.1f to %.1f W); all handlings: %.2f to %.2f W" % ((LABEL[key] + ":",) + sv(
        P4, "error_on_gestures_min_over_averaging_handlings_" + key, "error_on_gestures_max_over_averaging_handlings_" + key, "largest_error_on_gestures_min_over_averaging_handlings_" + key,
        "largest_error_on_gestures_max_over_averaging_handlings_" + key, "error_on_gestures_min_over_all_handlings_" + key, "error_on_gestures_max_over_all_handlings_" + key)))
print("handlings in which the error of the proposed model is below that of the reference structure: %d of %d" % (v[(P4, "handlings_in_which_the_proposed_model_has_the_smaller_error")], len(HANDLINGS)))
print("response of Eq. (1), coefficients kept: reference minus proposed %.2f W; 95%% interval %.2f to %.2f W (test segments resampled), %.2f to %.2f W (test sessions resampled); proposed %.2f to %.2f / %.2f to %.2f W; reference %.2f to %.2f / %.2f to %.2f W" % sv(
    P4, "error_on_gestures_reference_minus_proposed", *("error_on_gestures_%s_interval_test_%s_resampled_coefficients_fixed_%s" % (nm, kind, end) for nm in ("reference_minus_proposed", "proposed", "reference")
                                                        for kind in ("segments", "sessions") for end in ("low", "high"))))
for kind, n_groups in REFIT.items():
    print("response of Eq. (1), the %d %s of the fit resampled and both structures refitted (%d resamples, %d not fitted): reference minus proposed %.2f to %.2f W, median %.2f W; reference structure with the larger error in %.1f%% of the resamples" % (
        (n_groups, kind, N_REFIT) + sv(P4, *(nm % kind for nm in ("resamples_not_fitted_fit_%s_resampled_both_refitted", "error_on_gestures_reference_minus_proposed_fit_%s_resampled_both_refitted_percentile_2p5",
        "error_on_gestures_reference_minus_proposed_fit_%s_resampled_both_refitted_percentile_97p5", "error_on_gestures_reference_minus_proposed_fit_%s_resampled_both_refitted_percentile_50",
        "resamples_with_larger_error_of_the_reference_structure_percent_fit_%s_resampled_both_refitted")))))
t = read_table("review_kernel_sensitivity.csv")
if t is not None:
    pairs = [("Identified response, Eq. (1)", "identified response (9 taps)"), ("Boxcar over lags 1-6", "boxcar, lags 1-6"), ("Pure delay of 4 frames", "pure delay, 4 frames"), ("No alignment", "no alignment (lag 0)"), ("Fit on segment means", "fit on segment means (no kernel)")]
    a = [NG[(NG.sensor_handling == p) & (NG.structure == LABEL["proposed"])][["mean_absolute_error_W", "largest_error_W"]].values[0] for p, _ in pairs]
    check("analysis/review_kernel_sensitivity.csv (proposed model, five handlings)", a, [t[t.scheme == q][["nogesture_seg_mae", "nogesture_seg_max"]].values[0] for _, q in pairs])
t = read_table("kernel_reidentification.csv")
if t is not None:
    r = t[(t.split == "no gestures") & (t.fold == "gestures")].iloc[0]
    a = [NG[(NG.sensor_handling == HANDLINGS[i][0]) & (NG.structure == LABEL["proposed"])][["mean_absolute_error_W", "largest_error_W"]].values[0] for i in (1, 2)]
    check("analysis/kernel_reidentification.csv (proposed model, response re-identified with nine and with 26 lags)", a, [[r.mae_W, r.largest_W], [r.mae_26_lags_W, r.largest_26_lags_W]])

print("\n== 5. mechanical terms ==")
print("sessions with locomotion: %s (%d locomotion segments, %d rows; other segments in these sessions: %d)" % ((", ".join(str(b + 1) for b in LOCO_SESSIONS),) + sv(P5, "locomotion_segments", "locomotion_rows", "segments_other_than_locomotion_in_these_sessions")))
cols5 = ["const"] + CU8 + ["mech_neg"]
tab5 = FT[FT.constant_term == "one constant"].pivot(index="fit", columns="coefficient", values="value")[cols5].reindex(pd.unique(FT[FT.constant_term == "one constant"].fit))
print(tab5.rename(columns={"const": "P0", "mech_neg": "eta"}).rename(columns=lambda c: c.replace("cu_", "b_")).round(4).to_string())
for tag in ["all_data", "without_locomotion"] + ["without_session_%d" % (b + 1) for b in LOCO_SESSIONS]:
    line = "eta, %-20s %.3f (segments resampled %.2f to %.2f; sessions resampled %.2f to %.2f)%s" % (
        (tag.replace("_", " ") + ":",) + sv(P5, "eta_" + tag, "eta_%s_interval_segments_low" % tag, "eta_%s_interval_segments_high" % tag, "eta_%s_interval_sessions_low" % tag, "eta_%s_interval_sessions_high" % tag)
        + (" on a bound" if v[(P5, "eta_%s_on_a_bound" % tag)] else "",))
    if tag != "all_data": line += "; largest change of a copper-loss coefficient against the fit on all data %+.1f%%; inside its intervals: %d of 8 (segments resampled), %d of 8 (sessions resampled)" % sv(
        P5, "largest_change_of_a_copper_coefficient_" + tag, "copper_coefficients_inside_the_segment_interval_" + tag, "copper_coefficients_inside_the_session_interval_" + tag)
    print(line)
print("eta over the %d fits that withhold one session: %.3f to %.3f; fits with eta on a bound: %d" % ((nS,) + sv(P5, "eta_min_over_session_folds", "eta_max_over_session_folds", "session_folds_with_eta_on_a_bound")))
for tag in ("all_rows", "locomotion", "other"):
    print("driving against magnitude of braking mechanical power, %-11s r = %+.3f after the sensor response (%d rows; frame by frame %+.3f); mean driving %.2f W, mean braking %.2f W" % (
        (tag.replace("_", " ") + ":",) + sv(P5, "correlation_driving_braking_" + tag, "rows_" + tag, "correlation_driving_braking_frames_" + tag, "mean_driving_power_" + tag, "mean_braking_power_" + tag)))
t = read_table("v2_coef_table.csv"); t2 = read_table("rev_coef_session_bootstrap.csv")
if t is not None: check("analysis/v2_coef_table.csv (values and intervals of Table 3, segments resampled)", C_ALL[["value", "segments_lo", "segments_hi"]].values, t.set_index(t.columns[0]).reindex(C_ALL.index)[["coef", "lo", "hi"]].values)
if t2 is not None: check("analysis/rev_coef_session_bootstrap.csv (intervals of Table 3, sessions resampled)", C_ALL[["sessions_lo", "sessions_hi"]].values, t2.set_index(t2.columns[0]).reindex(C_ALL.index)[["session_lo", "session_hi"]].values)

print("\n== 6. one constant term per session (all data; %d instead of %d fitted parameters) ==" % sv(P6, "fitted_parameters_one_constant_per_session", "fitted_parameters_one_constant"))
print("coefficient: one constant per session (interval, segments resampled; interval, sessions resampled) | one constant, Table 3 (the same intervals) | change")
for name in CU8 + ["mech_neg"]:
    a, b = C_INT.loc[name], C_ALL.loc[name]
    print("   %-52s %7.4f (%.4f to %.4f; %.4f to %.4f) | %7.4f (%.4f to %.4f; %.4f to %.4f) | %+6.1f%%" % (COEF_LABEL[name], a["value"], a["segments_lo"], a["segments_hi"], a["sessions_lo"], a["sessions_hi"],
          b["value"], b["segments_lo"], b["segments_hi"], b["sessions_lo"], b["sessions_hi"], 100 * (a["value"] / b["value"] - 1)))
print("session constants (W): " + ", ".join("%s %.1f" % (d_.replace("session_", ""), P0S[d_]) for d_ in DUM) + "; mean %.1f, sd %.1f, range %.1f to %.1f; one constant %.1f" % sv(
    P6, "session_constant_mean", "session_constant_sd", "session_constant_min", "session_constant_max", "constant_all_data_one_constant"))
print("largest change of a copper-loss coefficient %+.1f%%; inside the intervals of Table 3: %d of 8 (segments resampled), %d of 8 (sessions resampled); identified: %d of 8 (segments), %d of 8 (sessions); rms residual %.3f W against %.3f W" % sv(
    P6, "largest_change_of_a_copper_coefficient", "copper_coefficients_inside_the_segment_interval_of_table_3", "copper_coefficients_inside_the_session_interval_of_table_3", "copper_coefficients_identified_segments_resampled",
    "copper_coefficients_identified_sessions_resampled", "rmse_rows_one_constant_per_session", "rmse_rows_one_constant"))

print("\n== 7. energy of the moving window of locomotion (Table 5), from the tables of 40_error_trends.py ==")
if LW is not None:
    print("%d windows from %d sessions and %d commanded motions; %d windows left out; at least %d BMS readings per window" % sv(P7, "windows", "sessions", "commanded_motions", "windows_left_out", "bms_readings_per_window_min"))
    print(LW.round(2).to_string(index=False))
    for tag in ("table_s1_limits", "telemetry_limits"):
        print("stored, %s: mean absolute error %.1f J = %.2f%% of the window energy, %.2f%% of the energy above the constant term; bias %+.1f J, %+.2f%%; largest %.2f%%" % ((tag.replace("_", " "),) + sv(
            P7, "mean_absolute_error_J_" + tag, "mean_absolute_error_percent_" + tag, "mean_absolute_error_percent_of_energy_above_constant_term_" + tag, "bias_J_" + tag, "bias_percent_" + tag, "largest_error_percent_" + tag)))
    print("measured mean power of the windows of one motion, mean (standard deviation between the windows, n - 1), window limits rounded to 0.1 s | not rounded: " + "; ".join("%s %.2f (%.2f) | %.2f (%.2f) W" % (
        (a,) + sv(P7, *(nm + a.replace(" ", "_") for nm in ("measured_mean_power_mean_limits_rounded_", "measured_mean_power_sd_limits_rounded_", "measured_mean_power_mean_limits_not_rounded_", "measured_mean_power_sd_limits_not_rounded_")))) for a in used.action.unique()))
    print("baseline, mean power of the windows of the same motion in the other session: mean absolute error %.2f%% of the window energy (%.2f%% with the window limits rounded), %.2f%% of the energy above the constant term; bias %+.2f%%; largest %.2f%%" % sv(
        P7, "baseline_mean_absolute_error_percent", "baseline_mean_absolute_error_percent_rounded_limits", "baseline_mean_absolute_error_percent_of_energy_above_constant_term", "baseline_bias_percent", "baseline_largest_error_percent"))
    print("   by motion (baseline against model, %): " + ", ".join("%s %.2f against %.2f" % (a, x.baseline_error_pct.abs().mean(), x.window_energy_error_pct.abs().mean()) for a, x in used.groupby("action", sort=False))
          + "; windows in which the model has the smaller error: %d of %d" % (v[(P7, "windows_with_smaller_error_of_the_model_than_of_the_baseline")], len(used)))
else: print("analysis/table5_energy_segments.csv or analysis/table5_energy_summary.csv not found: part 7 not computed")
print("\nwritten to analysis/: validation_summary_statistics.csv (%d rows), validation_summary_by_session.csv, validation_summary_held_out_day.csv, validation_summary_baselines.csv, validation_summary_no_gesture_split.csv,"
      " validation_summary_no_gesture_coefficients.csv, validation_summary_fit_coefficients.csv%s" % (len(ST), ", validation_summary_locomotion_windows.csv" if LW is not None else ""))
