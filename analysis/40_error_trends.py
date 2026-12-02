"""Trends of the held-out error with the operating conditions (Sections 3.2 and 3.5) and the summary of the energy of the moving window (Table 5, Sections 3.2 and 4.1).
Written after the analysis, to recompute the values of the article listed here from the released data: the package held no script for most of them and console output for the rest. Only
definitions are taken from the article. The numbers quoted with the items in parts A and B are those printed in the article; none of them enters the computation, and not all of them are
reproduced to the last printed digit (see "Values that differ from the print" at the end).
Article items: Section 3.2, paragraph "The held-out error shows no trend ..." and the paragraph on the energy of the moving window; Section 3.5, paragraph "Absolute temperature level" and the
   paragraph after it; Table 5; Section 4.1, power drawn during the moving window of walking.
Result files, written into the folder of this script: segment_error_covariates.csv (one row per segment: the table behind part A), error_trends.csv (one row per regression),
   table5_energy_segments.csv (one row per locomotion segment) and table5_energy_summary.csv (rows of Table 5 and one row per session, in the two versions of part B).
Scripts that must have run before: analysis/01_load.py and analysis/03_sessions_offsets.py (caches analysis/frames.pkl and analysis/boot.pkl), then analysis/17_finalize_v2.py
   (g1_power_model_v2.json, read for the constant term; analysis/v2_segment_errors_cv.csv, read for a printed comparison only). For the rows "Table S1" of table5_energy_summary.csv also
   analysis/24_revision_analyses.py, analysis/26_review2_checks.py, analysis_supplementary/34_review3_analyses.py and analysis_supplementary/35_review4_checks.py, in this order, followed by
   the copy of manuscript/supplement_S1_segments.csv to the package folder as Supplementary_Table_S1.csv (README, "Order and dependencies"). If that file is missing, the script says so and
   writes the rows "telemetry" only.
Usage, from the package folder: python analysis/40_error_trends.py .

A  Held-out error of the mean power of a segment (proposed model, session withheld; the same values as err_v2 in analysis/v2_segment_errors_cv.csv and error_W in Table S1) against four quantities
   of the segment, defined as in 26_review2_checks.py (parts C and D): pack voltage, state of charge and mean motor temperature (mean over the 29 motors and over the frames that carry a fresh BMS
   reading, the rows of part C of that script), and the measured mean power over the rows of the fit.
   Section 3.2, paragraph "The held-out error shows no trend ...": slopes over all 111 segments against pack voltage (-0.2 W/V, 95% interval -0.6 to +0.2), state of charge (no trend), power
   (-0.035 W per W, -0.056 to -0.013) and mean motor temperature (0.32 W/K; 0.17 to 0.48 if the segments are taken as independent, 0.08 to 0.79 if whole sessions are resampled).
   Section 3.5, paragraph "Absolute temperature level": slope over the nine session means (0.76 W/K, r = 0.74); slope with the session means removed (-0.18 W/K, interval -0.46 to +0.10); slope over
   all segments without the two sessions of the most negative and the most positive bias, which are sessions 5 and 4 (0.16 W/K, -0.06 to +0.35 with whole sessions resampled).
   Section 3.5, next paragraph: the 21 locomotion segments with the session means removed (-1.35 W/K, interval -2.6 to -0.1).
   Intervals. Every regression is an ordinary least-squares line through one point per segment (or per session). Three kinds of 95% interval are written side by side:
   - points independent, slope +-1.96 standard errors: what 26_review2_checks.py (part D) prints for the pooled slopes and 27_sensor_offset_forensics.py (part D) for a within-session slope;
   - points independent, Student t with n - 2 degrees of freedom: the convention of analysis_supplementary/33_offset_model_and_power_model_check.py. For the pooled slopes of Section 3.2 the two
     agree to the digits printed in the article. The article does not say which of the two stands behind the intervals of the two slopes with the session means removed; the values printed there
     (-0.46 to +0.10 and -2.6 to -0.1) are those of the Student t interval, the other convention gives -0.45 to +0.10 and -2.5 to -0.2. In both, the standard error is that of the regression of
     the centred values and does not count the session means as fitted parameters (the factor by which counting them enlarges it, and the Student t interval that follows, are printed);
   - whole sessions resampled: sessions drawn with replacement, pooled slope of every resample, 2.5th and 97.5th percentile. 500 replicates as stated in Section 2.8, generator seeded with 7 as in
     24_revision_analyses.py (part 2) and started anew for every regression, so that all regressions over the nine sessions use the 500 resamples behind the session intervals of Table 3.
     With 500 replicates the ends of such an interval depend on the seed in the second decimal. The percentiles over all possible resamples (24,310 different ones for nine sessions, weighted
     with their probabilities), which need no seed, are therefore written as well. Not computed for the locomotion segments, which come from two sessions.
   The slopes with the session means removed and the session-resampled intervals for pack voltage, state of charge and power are not quoted in the article; they are written for completeness.

B  Energy of the moving window of the locomotion segments (window and time weights as defined in Section 2.9; same code as analysis_supplementary/35_review4_checks.py part D), measured by the BMS
   and predicted with the session withheld. Table 5, every cell; of these, "Mean power (W)" and "Bias (J)" were printed by no script. Section 3.2, paragraph on the energy of the moving window:
   errors and biases of the two sessions (2.3% and 2.6%; -0.2% and +0.6%), error relative to the energy above the constant term (5.1%) and error with equally weighted readings (2.6%; also
   analysis_supplementary/34_review3_analyses.py part A). The constant term is P0 of g1_power_model_v2.json (fit on all data), as in script 34.
   Two versions are written, labelled in the column "source":
   - "Table S1": from the per-segment columns of Supplementary_Table_S1.csv alone. The window limits are listed there with one decimal, and the duration and the mean power (energy of a window
     divided by its duration, averaged over the segments) inherit this rounding. The column "Mean power (W)" of Table 5 (212.4, 195.5, 203.2 and 203.7 W) and the 212 W of Section 4.1 are
     this version; caption of Table 5: "the mean power is the energy of a window divided by its duration, with the window limits rounded to 0.1 s as listed in Supplementary Table S1".
   - "telemetry": recomputed from the telemetry with the window limits not rounded; the mean power is then 213.0, 195.4, 204.5 and 204.3 W, values that the article does not print. The other
     columns of Table 5 are the same in both versions.

Values that differ from the print. The script writes what the definitions give. In five places the article prints a value that is not what the script gives to the last printed digit, or
   that the script gives in one of two readings only:
   - Section 3.2, interval of the pooled temperature slope with whole sessions resampled: the article prints 0.08 to 0.79 W/K. The script gives 0.07 to 0.79 (0.0719 to 0.7911) with 500
     replicates and seed 7, and 0.07 to 0.81 over all possible resamples. The seed of the printed interval was not kept, and with 500 replicates the ends depend on it in the second decimal.
   - Section 3.5, pooled slope without sessions 4 and 5: the article prints 0.16 W/K. The script gives 0.155 (0.15499), which rounds to 0.15; the printed value is what rounding twice
     gives (0.155, then 0.16).
   - Section 3.5, interval of that slope with whole sessions resampled: the article prints -0.06 to +0.35 W/K. The script gives -0.07 to +0.34 (-0.0653 to +0.3428) with 500 replicates and
     seed 7, and -0.06 to +0.35 (-0.0647 to +0.3537) over all possible resamples. Same reason as for the first interval.
   - Section 3.5, intervals of the two slopes with the session means removed: the article prints -0.46 to +0.10 and -2.6 to -0.1 W/K. The script gives these in the Student t columns only;
     with +-1.96 standard errors, the convention of the script that printed the pooled intervals of Section 3.2 (26_review2_checks.py, part D), it gives -0.45 to +0.10 and -2.5 to -0.2.
     The article does not state the method. Both readings take the segments as independent; with the session means counted as fitted parameters the Student t intervals are -0.47 to +0.11
     and -2.62 to -0.08 (printed, not in the result file), and with whole sessions resampled the first is -0.92 to +0.18. All of these contain zero for the first slope and exclude it for
     the second, as in the article.
   - Section 3.2, bias of session 2 for the energy of the moving window: the article prints -0.2%. The script gives -0.146%, which rounds to -0.1%; the printed value is what
     rounding twice gives (-0.15, then -0.2). The bias of session 9 (+0.6%) is reproduced.
   The column "Mean power (W)" of Table 5 and the 212 W of Section 4.1 are reproduced in the rows "Table S1": the caption of Table 5 states that the window limits are rounded to 0.1 s.
   The "windows of 1.2 to 1.3 s" of the three turning segments that are left out (Section 3.2) are the durations with the limits not rounded (1.23, 1.24 and 1.35 s, column
   window_duration_s of table5_energy_segments.csv); from the limits as listed in Supplementary Table S1 the longest is 1.4 s (column window_duration_limits_rounded_s)."""
import sys, os, json, itertools
from math import lgamma, log
import numpy as np, pandas as pd
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)
df = g.load(ROOT); M = json.load(open(os.path.join(ROOT, "g1_power_model_v2.json"), encoding="utf-8"))
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})
tau, dq, T = g.arrays(df); segi = df.groupby("segid", sort=False).cumcount().values; K = len(g.BMS_FIR) - 1
X = g.features(df, g.V2_SPEC); X.insert(0, "const", 1.0); X = g.tie_types(X)                          # regressors of the proposed model
meta_all, Xall = g.bms_align(df, X); k = (meta_all.fsm != 1).values; meta = meta_all[k]; Xf = Xall[k]
y = meta.P_bms.values; segid = meta.segid.values; boots = meta.boot.values; tt = meta.t.values
p, C = g.lobo_cv(meta, Xf, y, boots, **KW)                                                             # prediction of every fresh BMS row with its session withheld
es = pd.Series(p - y).groupby(segid).mean()
print("check: held-out session, segment means: MAE %.2f W, largest %.2f W, n = %d" % (es.abs().mean(), es.abs().max(), len(es)))
t_first = df.groupby("segid").t.min().sort_values(); NO = pd.Series(np.arange(1, len(t_first) + 1), index=t_first.index)      # number of the segment in Table S1 (all segments in order of time)
S1F = os.path.join(ROOT, "Supplementary_Table_S1.csv"); S1 = pd.read_csv(S1F) if os.path.exists(S1F) else None

# ================================================================== A. trends of the held-out error (Sections 3.2 and 3.5)
# covariates per segment as in 26_review2_checks.py, part C: means over the frames with a fresh BMS reading for which the filtered main-board power exists, outside the damping state
df["P_mb_f"] = df.groupby("segid").P_mb.transform(lambda s: np.convolve(s.values, g.BMS_FIR, mode="full")[:len(s)]); df.loc[segi < K, "P_mb_f"] = np.nan
fresh = df.groupby("segid").cur_raw.transform(lambda s: np.r_[False, np.diff(s.values) != 0]).values.astype(bool) & df.P_mb_f.notna().values & (df.fsm != 1).values
d = df[fresh].copy(); d["Tmot"] = T[fresh].mean(1)
so = d.groupby("segid").agg(pack_voltage_V=("volt_v", "mean"), state_of_charge_pct=("soc", "mean"), mean_motor_temperature_C=("Tmot", "mean"))
info = meta.groupby("segid").agg(date=("date", "first"), robot=("robot", "first"), boot=("boot", "first"), action=("action", "first"))
se = pd.DataFrame({"no": NO.reindex(es.index), "date": info.date, "segment": [s.split("|")[1] for s in es.index], "robot": info.robot, "session": info.boot + 1, "action": info.action,
                   "error_W": es, "mean_power_measured_W": pd.Series(y).groupby(segid).mean()}).join(so).sort_values("no")
se.round(4).to_csv(os.path.join(HERE, "segment_error_covariates.csv"), index=False, encoding="utf-8-sig")
print("\n== A. held-out error of a segment against operating conditions: %d segments, %d sessions ==" % (len(se), se.session.nunique()))
OLDF = os.path.join(HERE, "v2_segment_errors_cv.csv")
if os.path.exists(OLDF):
    old = pd.read_csv(OLDF, index_col=0).err_v2.reindex(se.index); print("largest difference to err_v2 of v2_segment_errors_cv.csv: %.4f W (%d segments compared)" % ((se.error_W - old).abs().max(), int(old.notna().sum())))
if S1 is not None:
    e1 = pd.Series(S1.error_W.values, index=(S1.date + "|" + S1.segment).values).reindex(se.index); print("largest difference to error_W of Table S1: %.4f W (%d segments compared)" % ((se.error_W - e1).abs().max(), int(e1.notna().sum())))

NREP, SEED = 500, 7                    # session resampling: replicates as in Section 2.8, seed as in 24_revision_analyses.py (part 2)
def resampled_slopes(counts, x, e, ses):
    """Least-squares slope of e on x for every row of counts; a row says how often each session enters the resample (all its segments each time)."""
    xc = x - x.mean(); ec = e - e.mean()
    S = np.array([[np.sum(ses == b), xc[ses == b].sum(), ec[ses == b].sum(), (xc[ses == b] ** 2).sum(), (xc[ses == b] * ec[ses == b]).sum()] for b in np.unique(ses)])
    n, sx, sy, sxx, sxy = (counts @ S).T; den = n * sxx - sx ** 2; ok = den > 1e-9 * n * sxx              # not ok: the covariate is constant in the resample
    return np.where(ok, (n * sxy - sx * sy) / np.where(ok, den, 1.0), np.nan)
def all_resamples(k):
    """Every way of drawing k sessions out of k with replacement, as counts per session, with its probability."""
    rows = []
    for bars in itertools.combinations(range(2 * k - 1), k - 1):
        b_ = (-1,) + bars + (2 * k - 1,); rows.append([b_[i + 1] - b_[i] - 1 for i in range(k)])
    logp = lgamma(k + 1) - np.array([sum(lgamma(c + 1) for c in r) for r in rows]) - k * log(k)
    return np.array(rows), np.exp(logp)
def session_intervals(x, e, ses):
    labels = np.unique(ses); k = len(labels); rng = np.random.default_rng(SEED)
    draws = np.array([rng.choice(labels, k) for r in range(NREP)]); sl = resampled_slopes((draws[:, :, None] == labels).sum(1), x, e, ses)
    cm, pr = all_resamples(k); sa = resampled_slopes(cm, x, e, ses); ok = np.isfinite(sa); o = np.argsort(sa[ok]); cw = np.cumsum(pr[ok][o]) / pr[ok].sum()
    return {"lo_sessions_resampled_%d" % NREP: np.nanquantile(sl, .025), "hi_sessions_resampled_%d" % NREP: np.nanquantile(sl, .975),
            "lo_sessions_all_resamples": sa[ok][o][np.searchsorted(cw, .025)], "hi_sessions_all_resamples": sa[ok][o][np.searchsorted(cw, .975)]}
def trend(quoted_in, cov, data, segments, session_means):
    name, label, unit = cov; ses = data.session.values; x = data[name].values.astype(float); e = data.error_W.values.astype(float); ns = len(np.unique(ses))
    if session_means == "removed": x = x - data.groupby("session")[name].transform("mean").values; e = e - data.groupby("session").error_W.transform("mean").values
    if session_means == "one point per session": x = data.groupby("session")[name].mean().values; e = data.groupby("session").error_W.mean().values
    r = stats.linregress(x, e); n = len(x); h = 1.96 * r.stderr; ht = stats.t.ppf(.975, n - 2) * r.stderr
    row = {"quoted_in": quoted_in, "covariate": label, "unit": unit, "segments": segments, "session_means": session_means, "n_points": n, "n_sessions": ns, "slope": r.slope, "correlation_r": r.rvalue,
           "standard_error": r.stderr, "lo_independent_1.96se": r.slope - h, "hi_independent_1.96se": r.slope + h, "lo_independent_student_t": r.slope - ht, "hi_independent_student_t": r.slope + ht}
    if session_means != "one point per session" and ns > 2: row.update(session_intervals(x, e, ses))
    return row
COV = [("pack_voltage_V", "pack voltage", "W/V"), ("state_of_charge_pct", "state of charge", "W per %"), ("mean_power_measured_W", "measured mean power of the segment", "W per W"),
       ("mean_motor_temperature_C", "mean motor temperature of the segment", "W/K")]
TM = COV[3]; bias = se.groupby("session").error_W.mean(); extreme = sorted([int(bias.idxmin()), int(bias.idxmax())]); loco = se[se.action.isin(g.LOCO)]
ses_T = se.groupby("session").mean_motor_temperature_C.mean()
rows = [trend("Section 3.2", c, se, "all segments", "kept") for c in COV]
rows += [trend("Section 3.5", TM, se, "all segments", "one point per session"), trend("Section 3.5", TM, se, "all segments", "removed"),
         trend("Section 3.5", TM, se[~se.session.isin(extreme)], "all segments without sessions %d and %d" % tuple(extreme), "kept"),
         trend("Section 3.5", TM, loco, "locomotion segments", "removed")]
rows += [trend("not quoted", c, se, "all segments", "removed") for c in COV[:3]]
TR = pd.DataFrame(rows); TR.round(5).to_csv(os.path.join(HERE, "error_trends.csv"), index=False, encoding="utf-8-sig")
print("sessions with the most negative and the most positive mean error: %d (%+.2f W, %d segments, mean motor temperature %.1f C) and %d (%+.2f W, %d segments, %.1f C); coolest session: %d" % (
    bias.idxmin(), bias.min(), int((se.session == bias.idxmin()).sum()), ses_T[bias.idxmin()], bias.idxmax(), bias.max(), int((se.session == bias.idxmax()).sum()), ses_T[bias.idxmax()], ses_T.idxmin()))
print("locomotion segments: %d, by session: %s" % (len(loco), loco.groupby("session").size().to_dict()))
print("slope of the held-out error with 95%% intervals: points independent, +-1.96 standard errors | points independent, Student t | sessions resampled, %d replicates, seed %d | sessions resampled, all %d possible resamples of %d sessions" % (
    NREP, SEED, len(all_resamples(se.session.nunique())[0]), se.session.nunique()))
iv = lambda r_, a, b: "%+.4f to %+.4f" % (r_[a], r_[b]) if np.isfinite(r_[a]) else "-"
for r_ in rows:
    print("   %-37s | %-39s | session means %-21s | n = %3d | slope %+.4f %s, r = %+.2f | %s | %s | %s | %s" % (r_["covariate"], r_["segments"], r_["session_means"], r_["n_points"], r_["slope"], r_["unit"], r_["correlation_r"],
          iv(r_, "lo_independent_1.96se", "hi_independent_1.96se"), iv(r_, "lo_independent_student_t", "hi_independent_student_t"),
          iv(TR.loc[rows.index(r_)], "lo_sessions_resampled_%d" % NREP, "hi_sessions_resampled_%d" % NREP), iv(TR.loc[rows.index(r_)], "lo_sessions_all_resamples", "hi_sessions_all_resamples")))
for label, data in [("all segments", se), ("locomotion segments", loco)]:
    n = len(data); ns = data.session.nunique(); f = np.sqrt((n - 2) / (n - ns - 1)); r_ = TR[(TR.covariate == TM[1]) & (TR.segments == label) & (TR.session_means == "removed")].iloc[0]
    hc = stats.t.ppf(.975, n - ns - 1) * f * r_.standard_error
    print("session means removed, %s: the standard error grows by a factor of %.3f if the %d session means are counted as fitted parameters; Student t interval with the %d degrees of freedom that remain: %+.4f to %+.4f" % (
        label, f, ns, n - ns - 1, r_.slope - hc, r_.slope + hc))

# ================================================================== B. energy of the moving window (Table 5, Section 3.2)
print("\n== B. energy of the moving window of the locomotion segments, session withheld (Table 5) ==")
P0 = M["P0"]; ls = np.abs(dq[:, g.LEG]).sum(1); rows = []
for sid, gg in df[df.action.isin(g.LOCO)].groupby("segid"):                                           # window and weights as in 35_review4_checks.py, part D
    gg = gg.sort_values("t"); mv = (pd.Series(ls[gg.index]).rolling(10, center=True, min_periods=1).mean() > 1.5).values
    r0 = dict(no=NO[sid], date=gg.date.iloc[0], segment=sid.split("|")[1], session=int(gg.boot.iloc[0]) + 1, action=gg.action.iloc[0])
    if mv.sum() < 30: rows.append(dict(r0, in_energy_table=0, energy_table_exclusion="moving phase shorter than 3 s")); continue
    i0, i1 = np.where(mv)[0][0], np.where(mv)[0][-1]; t0, t1 = gg.t.values[i0 + 12], gg.t.values[i1 - 8]; ta = gg.t.values[0]      # 1.2 s after the legs start to move, 0.8 s before they stop
    rs = np.where(segid == sid)[0]; ts = tt[rs]; inw = (ts >= t0) & (ts <= t1)
    r0.update(window_start_s=t0 - ta, window_end_s=t1 - ta, window_duration_s=t1 - t0, bms_readings_in_window=int(inw.sum()))
    if inw.sum() < 4: rows.append(dict(r0, in_energy_table=0, energy_table_exclusion="fewer than four BMS samples in the window")); continue
    nxt = np.r_[ts[1:], np.inf]; w = np.clip(np.minimum(nxt, t1) - np.maximum(ts, t0), 0, None)          # each reading counts from its own time to the next reading, cut at the window edges
    rows.append(dict(r0, in_energy_table=1, energy_table_exclusion="", window_energy_measured_J=(w * y[rs]).sum(), window_energy_predicted_J=(w * p[rs]).sum(),
                     equal_weights_mean_power_measured_W=y[rs][inw].mean(), equal_weights_mean_power_predicted_W=p[rs][inw].mean()))
L = pd.DataFrame(rows).sort_values("no").reset_index(drop=True)
L["window_energy_error_J"] = L.window_energy_predicted_J - L.window_energy_measured_J; L["window_energy_error_pct"] = 100 * L.window_energy_error_J / L.window_energy_measured_J
L["window_mean_power_measured_W"] = L.window_energy_measured_J / L.window_duration_s
L["window_duration_limits_rounded_s"] = L.window_end_s.round(1) - L.window_start_s.round(1)             # limits with one decimal, as listed in Table S1
L["window_mean_power_measured_limits_rounded_W"] = L.window_energy_measured_J / L.window_duration_limits_rounded_s
L["window_energy_above_constant_term_J"] = L.window_energy_measured_J - P0 * L.window_duration_s
L["window_energy_error_pct_of_energy_above_constant_term"] = 100 * L.window_energy_error_J / L.window_energy_above_constant_term_J
L["equal_weights_error_pct"] = 100 * (L.equal_weights_mean_power_predicted_W - L.equal_weights_mean_power_measured_W) / L.equal_weights_mean_power_measured_W
L = L[["no", "date", "segment", "session", "action", "window_start_s", "window_end_s", "window_duration_s", "window_duration_limits_rounded_s", "bms_readings_in_window", "in_energy_table", "energy_table_exclusion",
       "window_energy_measured_J", "window_energy_predicted_J", "window_energy_error_J", "window_energy_error_pct", "window_mean_power_measured_W", "window_mean_power_measured_limits_rounded_W",
       "window_energy_above_constant_term_J", "window_energy_error_pct_of_energy_above_constant_term", "equal_weights_mean_power_measured_W", "equal_weights_mean_power_predicted_W", "equal_weights_error_pct"]]
L.round(3).to_csv(os.path.join(HERE, "table5_energy_segments.csv"), index=False, encoding="utf-8-sig")
Lt = L[L.in_energy_table == 1]
VER = {"telemetry": pd.DataFrame({"action": Lt.action, "session": Lt.session, "dur": Lt.window_duration_s, "E": Lt.window_energy_measured_J, "err": Lt.window_energy_error_J, "pct": Lt.window_energy_error_pct,
                                  "pct_eq": Lt.equal_weights_error_pct})}
LIMITS = {"telemetry": "not rounded", "Table S1": "rounded to 0.1 s"}
if S1 is not None:
    s = S1[S1.in_energy_table == 1]
    VER["Table S1"] = pd.DataFrame({"action": s.action, "session": s.session, "dur": s.moving_window_end_s - s.moving_window_start_s, "E": s.window_energy_measured_J, "err": s.window_energy_error_J,
                                    "pct": s.window_energy_error_pct, "pct_eq": np.nan})
    c = Lt.set_index("no").join(s.set_index("no")[["window_energy_measured_J", "window_energy_error_J", "window_energy_error_pct", "moving_window_start_s", "moving_window_end_s"]], rsuffix="_S1")
    print("telemetry against Table S1, %d segments: largest difference of the measured energy %.3f J, of the error %.3f J and %.3f%%; of the rounded window limits %.2f s" % (
        int(c.window_energy_measured_J_S1.notna().sum()), (c.window_energy_measured_J - c.window_energy_measured_J_S1).abs().max(), (c.window_energy_error_J - c.window_energy_error_J_S1).abs().max(),
        (c.window_energy_error_pct - c.window_energy_error_pct_S1).abs().max(), max((c.window_start_s.round(1) - c.moving_window_start_s).abs().max(), (c.window_end_s.round(1) - c.moving_window_end_s).abs().max())))
else: print("Supplementary_Table_S1.csv was not found in the package folder: table5_energy_summary.csv is written without the rows 'Table S1' (window limits %s), the version in which Table 5 prints its column 'Mean power (W)'" % LIMITS["Table S1"])
def summary(x):
    P = x.E / x.dur; net = x.E - P0 * x.dur
    return dict(segments=len(x), duration_s=x.dur.mean(), mean_power_W=P.mean(), energy_J=x.E.mean(), mean_absolute_error_J=x.err.abs().mean(), mean_absolute_error_pct=x.pct.abs().mean(), bias_J=x.err.mean(),
                bias_pct=x.pct.mean(), largest_error_pct=x.pct.abs().max(), mean_absolute_error_pct_of_energy_above_constant_term=(100 * x.err / net).abs().mean(),
                equal_weights_mean_absolute_error_pct=x.pct_eq.abs().mean(), equal_weights_bias_pct=x.pct_eq.mean())
rows = []
for src in ["Table S1", "telemetry"]:
    if src not in VER: continue
    x = VER[src]; head = dict(source=src, window_limits=LIMITS[src])
    rows += [dict(head, grouped_by="motion", group=a, **summary(x[x.action == a])) for a in g.LOCO] + [dict(head, grouped_by="all", group="all", **summary(x))]
    rows += [dict(head, grouped_by="session", group="session %d" % b, **summary(x[x.session == b])) for b in sorted(x.session.unique())]
T5 = pd.DataFrame(rows); T5.round(3).to_csv(os.path.join(HERE, "table5_energy_summary.csv"), index=False, encoding="utf-8-sig")
print("constant term %.2f W; errors are predicted minus measured; mean power = energy of a window / its duration, averaged over the segments" % P0)
print(T5.rename(columns={"mean_absolute_error_J": "mae_J", "mean_absolute_error_pct": "mae_pct", "largest_error_pct": "largest_pct", "mean_absolute_error_pct_of_energy_above_constant_term": "mae_pct_above_P0",
                         "equal_weights_mean_absolute_error_pct": "eq_w_mae_pct", "equal_weights_bias_pct": "eq_w_bias_pct"}).round(2).to_string(index=False))
out = L[L.in_energy_table == 0]
print("left out of Table 5: %d segments (%s); windows of %.2f to %.2f s with %d to %d BMS readings" % (len(out), "; ".join(sorted(set(out.energy_table_exclusion))), out.window_duration_s.min(), out.window_duration_s.max(),
                                                                                                     out.bms_readings_in_window.min(), out.bms_readings_in_window.max()))
