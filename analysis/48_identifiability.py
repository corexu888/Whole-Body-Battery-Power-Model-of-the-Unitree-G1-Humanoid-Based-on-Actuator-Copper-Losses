"""How well the data determine the coefficients of the power model: collinearity of the regressors, coefficients of the single joint types, profile of the
N7520-14.3 coefficient, width and kind of the bootstrap intervals, and what the session resamples contain. Existing data only.
Items of the article: Section 2.5 (reference structure with one coefficient per joint type), Section 2.8 (bootstrap intervals), Section 3.1 with Table 3
(coefficients of the proposed model, correlation of the regressors), Section 3.4 (correlation of the coefficients over the bootstrap sets), Supplementary
Note S2 (N7520-14.3 coefficient fixed at a value) and Supplementary Table S5 (excitation).
The rows are the rows of the fit of Section 2.7 (g1power.bms_align, frames in the damping state left out); bounds, hold-out splits and resampling are those of
17_finalize_v2.py, 24_revision_analyses.py, 09_diagnostics.py and analysis_supplementary/32_n7520_coefficient.py.

A Regressors of Eq. (2), filtered with the sensor response (Eq. (3)), over the rows of the fit: correlation matrix of the ten regressors that are not constant
  (eight squared-torque regressors, driving and braking mechanical power) and the variance inflation factor of each (diagonal of the inverse correlation
  matrix). Main reading: the nine regressors whose coefficients are fitted (the driving power has the fixed coefficient one). Two further readings are stored:
  the eight squared-torque regressors alone (as in 39_model_statistics.py) and all ten.                          -> identifiability_regressor_correlation.csv
  Singular values of the matrix of the ten fitted columns (constant and nine regressors), each column divided by its Euclidean norm; condition indices
  (largest singular value over each singular value; the last is the condition number) and the share of the variance of every coefficient that belongs to
  each singular value (variance-decomposition proportions).                                                    -> identifiability_singular_values.csv
  Correlation matrix of the ten parameters over the 300 bootstrap coefficient sets stored in g1_power_model_v2.json (segments resampled), and, as second
  and third reading, over the 500 session resamples and over all possible session resamples.                    -> identifiability_parameter_correlation.csv
B Reference structure (one copper-loss coefficient per joint type, no temperature factor): the 16 coefficients with 95% intervals from resampling segments
  (300 replicates) and sessions (500 replicates, and all possible resamples); the coefficient of the actuator group of each joint type in the proposed
  model with the same three intervals; whether the interval of the joint type and that of its group overlap. Because the reference structure has no
  temperature factor, the group coefficient of the model with shared coefficients and k_j = 1 is stored as a second comparison. For every joint type: its
  share of the squared torque of its group (mean of the filtered regressors over the rows of the fit), its share of the variance of the group regressor
  (covariance with the group regressor over its variance), the root-mean-square torque over all frames outside the damping state, the mean copper loss
  at its coefficient over the rows of the fit, the variance inflation factor among the 17 fitted regressors of the reference structure, and the joint
  type whose regressor is most correlated with its own.                                                         -> identifiability_joint_type_coefficients.csv
  For every pair of joint types of one group: difference of the two coefficients of the reference structure with its interval over the same replicates,
  and whether the interval contains zero.                                                                       -> identifiability_joint_type_differences.csv
C N7520-14.3 coefficient fixed on a grid, the other nine parameters refitted (as part A of 32_n7520_coefficient.py, which stores seven values): in-sample
  root-mean-square error, error of the segment mean on the four hold-out splits of Section 2.9, and the other coefficients. The limits of the grid are the
  smallest and the largest fixed value of analysis_supplementary/n7520_fixed_coefficient.csv; the step is set below.     -> identifiability_n7520_profile.csv
  Range of the fixed coefficient in which each error stays within a tolerance of its minimum over the grid (main tolerance 0.05 W; 0.02 and 0.10 W are
  stored as well); the ends are interpolated linearly between grid values.                                      -> identifiability_n7520_profile_ranges.csv
  For all ten parameters: interval ends, half-width of the interval relative to the value, distance of each end from the value in per cent and share of
  the replicates at a bound, for segments resampled (300 replicates, and 5000 replicates of the same generator to show how stable the ends are) and
  sessions resampled (500 replicates, and all possible resamples).                                              -> identifiability_interval_widths.csv
  The same replicates turned into three kinds of interval: percentile (the kind of the package), basic (reflected percentile) and normal (value plus or
  minus 1.96 standard deviations of the replicates).                                                            -> identifiability_interval_kinds.csv
  Along the grid the refitted waist pitch coefficient changes linearly with the fixed coefficient. The interval of the combination of the two coefficients
  that stays constant along the grid (waist pitch coefficient minus the slope times the N7520-14.3 coefficient) is written to the summary; it shows what
  the data determine of the two together.
D Session resampling: number of the 500 replicates that contain no session with locomotion, and the distribution of every parameter over all replicates,
  over those with at least one locomotion session and over those without; the same over all possible resamples with their probabilities.
                                                                                                                -> identifiability_session_resampling.csv
E Kind of interval: the statements of the scripts that form the intervals are located in the source files (file, line number, statement), and the
  percentiles of the coefficient sets regenerated here are compared with the stored interval ends.              -> identifiability_interval_code_lines.csv
All single numbers, with unit and definition.                                                                   -> identifiability_summary.csv

Conventions chosen here
- Resampling as in the package: segments 300 replicates (seed 1 and order of draws of 17_finalize_v2.py for the proposed model; seed 0 and order of
  09_diagnostics.py for the reference structure), sessions 500 replicates (seed 7, 24_revision_analyses.py part 2). Intervals are the 2.5th and 97.5th
  percentile of the replicates.
- "All possible resamples": nine sessions drawn nine times with replacement give 24310 different resamples; each is fitted once and enters with its
  multinomial probability, so this distribution needs no seed (as in 40_error_trends.py and 42_structure_variants.py). A percentile of it is the
  smallest value at which the cumulative probability reaches the level.
- The fits on all possible resamples and on the 5000 segment replicates use the sums of x x^T and x y per session or segment instead of the stacked rows;
  the minimiser is the same as that of g1power.fit_bounded, and the largest difference over the replicates fitted both ways is printed.
- A replicate counts as at a bound when a copper-loss coefficient is below 1e-9 or the braking coefficient is below 1e-9 or above 1 - 1e-9.
- Two intervals overlap when neither lies wholly above the other.

Result files, written next to this script (CSV, UTF-8, LF): the twelve files named above.
Scripts that must have run before: 01_load.py and 03_sessions_offsets.py (they write the caches analysis/frames.pkl and analysis/boot.pkl); 17_finalize_v2.py
(g1_power_model_v2.json with the stored bootstrap coefficient sets); analysis_supplementary/32_n7520_coefficient.py (n7520_fixed_coefficient.csv: limits of
the grid and the N7520-14.3 coefficient with the ratio of the two N7520 coefficients fixed). The two result files are part of the package, so with the
released package the two cache scripts are enough. Read for the comparisons of part E and for printed checks, where they exist: analysis/v2_coef_table.csv,
analysis/rev_coef_session_bootstrap.csv, analysis/regressor_collinearity.csv and analysis_supplementary/reference_structure_session_bootstrap.csv. Part E
also reads the source files of scripts 09, 17, 24 and 32.
Usage, from the package folder: python analysis/48_identifiability.py ."""
import sys, os, json, itertools
from math import lgamma, log
import numpy as np, pandas as pd
from scipy.optimize import lsq_linear
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]; SUP = os.path.join(ROOT, "analysis_supplementary")
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})     # bounds of Section 2.8: driving coefficient one, braking coefficient at most one, copper-loss coefficients not negative
N_SEG, SEED_SEG = 300, 1                                        # proposed model, segments resampled: replicates and seed of 17_finalize_v2.py (part 1)
N_SEG_REF, SEED_SEG_REF = 300, 0                                # reference structure, segments resampled: replicates and seed of 09_diagnostics.py (part 1)
N_SES, SEED_SES = 500, 7                                        # sessions resampled: replicates and seed of 24_revision_analyses.py (part 2)
N_SEG_LONG = 5000                                               # longer run of the segment resampling (same generator, the first N_SEG replicates are the ones above)
GRID_STEP = 0.001                                               # step of the fixed values of the N7520-14.3 coefficient in part C
TOLERANCES_W = (0.05, 0.02, 0.10)                               # part C: an error counts as unchanged within this distance of its minimum; the first value is the main one
AT_BOUND = 1e-9
Q = (0.025, 0.975)

# ================================================================== data, regressors, rows of the fit
df = g.load(ROOT)
XT = g.features(df, g.V2_SPEC); XT.insert(0, "const", 1.0)                           # regressors of the proposed model before the coefficients are shared
X1 = g.features(df, dict(cu="type", mech="split")); X1.insert(0, "const", 1.0)       # reference structure: one coefficient per joint type, no temperature factor
meta_all, Xcat = g.bms_align(df, pd.concat([XT, X1.add_suffix("@1")], axis=1)); k = (meta_all.fsm != 1).values; meta = meta_all[k]; Xc = Xcat[k].reset_index(drop=True)
Xp = g.tie_types(Xc[list(XT.columns)])                                               # proposed model, Eq. (2)
Xr = Xc[[c + "@1" for c in X1.columns]].rename(columns=lambda c: c[:-2])             # reference structure
Xs = g.tie_types(Xr)                                                                 # shared coefficients without the temperature factor (k_j = 1)
y = meta.P_bms.values; segid = meta.segid.values; boots = meta.boot.values; acts = meta.action.values
loco = meta.action.isin(g.LOCO).values; gest = ~meta.action.isin(g.LOCO + ["stand still", "squat"]).values
GROUPS = list(g.ACT_GROUPS); GRP_OF = {t: gn for gn, types in g.ACT_GROUPS.items() for t in types}
PARAM = ["const"] + ["cu_" + gn for gn in GROUPS] + ["mech_neg"]                     # the ten parameters of the proposed model
CU = ["cu_" + gn for gn in GROUPS]; FIT = CU + ["mech_neg"]; NONC = CU + ["mech_pos", "mech_neg"]
CU16 = ["cu_" + t for t in g.TYPES]
NAME = {"const": "P0", "mech_pos": "driving_coefficient", "mech_neg": "eta", **{"cu_" + gn: "b_" + gn for gn in GROUPS}, **{"cu_" + t: "b_" + t for t in g.TYPES if t not in GROUPS}}
LABEL = {"const": "P0 (W)", "mech_neg": "eta (braking coefficient)", **{"cu_" + gn: "b, " + gn.replace("N7520_14", "N7520-14.3").replace("N7520_22", "N7520-22.5").replace("_", " ") for gn in GROUPS}}
REG = {"const": "constant", "mech_pos": "driving_mechanical_power", "mech_neg": "braking_mechanical_power", **{"cu_" + gn: "squared_torque_" + gn for gn in GROUPS}}
SUMMARY, FILES, STACKED = [], [], []
def add(part, name, value, unit, definition): SUMMARY.append(dict(part=part, name=name, value=float(value), unit=unit, definition=definition))
def write_csv(table, name, decimals, index=True):
    t = table.round(decimals); fl = t.select_dtypes("floating").columns; t[fl] = t[fl] + 0.0          # + 0.0: no negative zeros in the file
    t.to_csv(os.path.join(HERE, name), index=index, encoding="utf-8", lineterminator="\n"); FILES.append(name)
def largest_difference(a, b): return float(np.nanmax(np.abs(np.asarray(a, float) - np.asarray(b, float))))
def rmse(X, c): return float(np.sqrt(np.mean((X.values @ c.values - y) ** 2)))
def segment_error(resid, seg):
    e = pd.Series(resid).groupby(seg).mean().abs(); return float(e.mean()), float(e.max()), len(e)
def held_out_errors(design, kw):
    """Error of the segment-mean power on the four splits of Section 2.9 (mean absolute error, largest error, segments), as in 32_n7520_coefficient.py and 37_fit_model_variants.py"""
    out = {}
    for name, grp in (("held_out_session", boots), ("held_out_action_class", acts)):
        p, _ = g.lobo_cv(meta, design, y, grp, **kw); out[name] = segment_error(p - y, segid)
    for name, test in (("no_gestures_to_gestures", gest), ("no_locomotion_to_locomotion", loco)):
        c = g.fit_bounded(design[~test], y[~test], **kw); out[name] = segment_error(design[test].values @ c.values - y[test], segid[test])
    return out
def interval(B): return B.quantile(Q[0]), B.quantile(Q[1])

# ------------------------------------------------------------------ resampling
segs = np.array(sorted(set(segid))); rows_seg = {s: np.where(segid == s)[0] for s in segs}
sess = np.array(sorted(set(boots))); rows_ses = {b: np.where(boots == b)[0] for b in sess}
def segment_draws(n, seed):
    """whole segments drawn with replacement: generator, pool and order of the draws of 17_finalize_v2.py (part 1)"""
    rng = np.random.default_rng(seed); return [rng.choice(segs, len(segs)) for _ in range(n)]
def segment_draws_reference(n, seed):
    """the same for the reference structure: generator, pool and order of the draws of 09_diagnostics.py (part 1)"""
    rng = np.random.default_rng(seed); useg = pd.unique(segid); return [rng.choice(useg, len(useg), replace=True) for _ in range(n)]
def session_draws(n, seed):
    """whole sessions drawn with replacement: generator, pool and order of the draws of 24_revision_analyses.py (part 2)"""
    rng = np.random.default_rng(seed); return [rng.choice(sess, len(sess)) for _ in range(n)]
def fit_draws(X, draws, rows):
    """bounded least squares on the stacked rows of every draw, with g1power.fit_bounded as in the scripts named above"""
    out = []
    for d in draws:
        ii = np.concatenate([rows[u] for u in d]); out.append(g.fit_bounded(X.iloc[ii], y[ii], **KW))
    return pd.DataFrame(out).reset_index(drop=True)
def sums_per_unit(X, rows, labels):
    """Sums of x x^T and x y over the rows of every unit (session or segment), columns scaled as in g1power.fit_bounded; the driving power, whose coefficient is one, is moved to the left-hand side"""
    cols = [c for c in X.columns if c != "mech_pos"]; A = X[cols].values.astype(float); t = y - X["mech_pos"].values
    sc = np.sqrt((A ** 2).mean(0)); A = A / sc
    return dict(cols=cols, sc=sc, G=np.array([A[rows[u]].T @ A[rows[u]] for u in labels]), c=np.array([A[rows[u]].T @ t[rows[u]] for u in labels]), X=X, rows=rows, labels=list(labels),
                pos={u: i for i, u in enumerate(labels)}, lb=np.array([-np.inf if n == "const" else 0.0 for n in cols]), ub=np.array([sc[i] if n == "mech_neg" else np.inf for i, n in enumerate(cols)]))
def counts_of(P, draw): return np.bincount([P["pos"][u] for u in draw], minlength=len(P["labels"]))
def fit_counts(P, counts):
    """Bounded least squares on the data in which unit i enters counts[i] times. With G = sum counts_i x x^T = L L^T and c = sum counts_i x y, the sum of squares is |L^T b - L^-1 c|^2 plus a
       constant, so the bounded minimiser is that of the stacked rows. If G is not positive definite (a resample without excitation of some column), the stacked rows are fitted instead."""
    Gm = np.tensordot(counts, P["G"], axes=1); cm = counts @ P["c"]
    try: L = np.linalg.cholesky(Gm)
    except np.linalg.LinAlgError:
        ii = np.concatenate([P["rows"][u] for u, n in zip(P["labels"], counts) for _ in range(int(n))]); STACKED.append(1); return g.fit_bounded(P["X"].iloc[ii], y[ii], **KW)[P["cols"]].values
    return lsq_linear(L.T, np.linalg.solve(L, cm), bounds=(P["lb"], P["ub"]), method="bvls", max_iter=5000).x / P["sc"]
def all_resamples(n):
    """Every way of drawing n units out of n with replacement, as counts per unit, with its probability (as in 40_error_trends.py)"""
    rows = []
    for bars in itertools.combinations(range(2 * n - 1), n - 1):
        b_ = (-1,) + bars + (2 * n - 1,); rows.append([b_[i + 1] - b_[i] - 1 for i in range(n)])
    logp = lgamma(n + 1) - np.array([sum(lgamma(c + 1) for c in r) for r in rows]) - n * log(n)
    return np.array(rows), np.exp(logp)
def exact_percentiles(v, prob, q=Q):
    """Percentiles of a discrete distribution: the smallest value at which the cumulative probability reaches the level (as in 40_error_trends.py and 42_structure_variants.py)"""
    v = np.asarray(v, float); o = np.argsort(v, kind="stable"); cw = np.cumsum(prob[o]) / prob.sum(); return [float(v[o][min(np.searchsorted(cw, x), len(v) - 1)]) for x in q]
def exact_interval(E, prob):
    r = {c: exact_percentiles(E[c].values, prob) for c in E.columns}; return pd.Series({c: v[0] for c, v in r.items()}), pd.Series({c: v[1] for c, v in r.items()})
def weighted_correlation(V, w):
    w = w / w.sum(); D = V - w @ V; C = (D * w[:, None]).T @ D; s = np.sqrt(np.diag(C)); return C / np.outer(s, s)

print("rows of the fit: %d, segments: %d, sessions: %d" % (len(y), len(segs), len(sess)))
c_prop = g.fit_bounded(Xp, y, **KW); c_ref = g.fit_bounded(Xr, y, **KW); c_shared = g.fit_bounded(Xs, y, **KW)      # fits on all data
D_SEG = segment_draws(N_SEG_LONG, SEED_SEG); D_SES = session_draws(N_SES, SEED_SES)
B_prop_seg = fit_draws(Xp, D_SEG[:N_SEG], rows_seg); B_prop_ses = fit_draws(Xp, D_SES, rows_ses)                 # proposed model: the replicates behind Table 3
B_shared_seg = fit_draws(Xs, D_SEG[:N_SEG], rows_seg); B_shared_ses = fit_draws(Xs, D_SES, rows_ses)             # shared coefficients, k_j = 1: the same draws
B_ref_seg = fit_draws(Xr, segment_draws_reference(N_SEG_REF, SEED_SEG_REF), rows_seg); B_ref_ses = fit_draws(Xr, D_SES, rows_ses)      # reference structure
P_prop_ses = sums_per_unit(Xp, rows_ses, sess); P_ref_ses = sums_per_unit(Xr, rows_ses, sess); P_prop_seg = sums_per_unit(Xp, rows_seg, segs)
COUNTS, PROB = all_resamples(len(sess))                                                                         # all possible session resamples
E_prop = pd.DataFrame([fit_counts(P_prop_ses, c) for c in COUNTS], columns=P_prop_ses["cols"]); E_ref = pd.DataFrame([fit_counts(P_ref_ses, c) for c in COUNTS], columns=P_ref_ses["cols"])
L_prop_seg = pd.DataFrame([fit_counts(P_prop_seg, counts_of(P_prop_seg, d)) for d in D_SEG], columns=P_prop_seg["cols"])         # 5000 segment replicates
chk = [largest_difference(L_prop_seg.iloc[:N_SEG], B_prop_seg[P_prop_seg["cols"]]),
       largest_difference(np.array([fit_counts(P_prop_ses, counts_of(P_prop_ses, d)) for d in D_SES]), B_prop_ses[P_prop_ses["cols"]]),
       largest_difference(np.array([fit_counts(P_ref_ses, counts_of(P_ref_ses, d)) for d in D_SES]), B_ref_ses[P_ref_ses["cols"]])]
print("all possible session resamples: %d, sum of their probabilities %.6f; resamples fitted on the stacked rows because the sums were not positive definite: %d" % (len(PROB), PROB.sum(), len(STACKED)))
print("check: fits from the sums per unit against fits on the stacked rows, largest difference of a coefficient: %.1e (proposed, %d segment replicates), %.1e (proposed, %d session replicates), "
      "%.1e (reference structure, %d session replicates)" % (chk[0], N_SEG, chk[1], N_SES, chk[2], N_SES))
M = json.load(open(os.path.join(ROOT, "g1_power_model_v2.json"), encoding="utf-8"))
STORED = pd.DataFrame(M["uncertainty"]["bootstrap_samples"], columns=[{"P0": "const", "eta_regen": "mech_neg"}.get(c, "cu_" + c[2:]) for c in M["uncertainty"]["bootstrap_columns"]])[PARAM]
print("check: coefficients fitted here against g1_power_model_v2.json, largest difference %.1e; the %d stored bootstrap coefficient sets against the segment replicates regenerated here, largest difference %.1e (stored with five decimals)" % (
    largest_difference(c_prop[PARAM], [M["P0"]] + [M["b_group"][gn] for gn in GROUPS] + [M["eta_regen"]]), len(STORED), largest_difference(STORED, B_prop_seg[PARAM])))
add("fit", "rows_of_the_fit", len(y), "", "rows of the fit (frames with a fresh BMS sample, Section 2.7), damping state left out")
add("fit", "segments", len(segs), "", "segments with rows of the fit"); add("fit", "sessions", len(sess), "", "power-on sessions with rows of the fit")
for nm, X_, c_ in (("proposed_model", Xp, c_prop), ("shared_coefficients_without_temperature_factor", Xs, c_shared), ("reference_structure", Xr, c_ref)):
    add("fit", "in_sample_rmse_" + nm, rmse(X_, c_), "W", "root-mean-square error over the rows of the fit, fitted on all data")

# ================================================================== A. collinearity of the regressors and correlation of the parameters
print("\n== A. filtered regressors of Eq. (2) over the %d rows of the fit: correlation, variance inflation factors, singular values ==" % len(y))
R = Xp[NONC].corr()
def vif(X, cols): return pd.Series(np.diag(np.linalg.inv(X[cols].corr().values)), index=cols)
RC = pd.DataFrame({"label": ["sum of tau^2 k_j, " + gn for gn in GROUPS] + ["sum of max(tau dq, 0)", "sum of min(tau dq, 0)"],
                   "coefficient": [NAME[c] for c in CU] + ["fixed at one", "eta"], "mean": Xp[NONC].mean().values, "standard_deviation": Xp[NONC].std().values}, index=NONC)
for c in NONC: RC["r_" + REG[c]] = R[c]
RC["variance_inflation_factor_nine_fitted_regressors"] = vif(Xp, FIT); RC["variance_inflation_factor_eight_squared_torque_regressors"] = vif(Xp, CU); RC["variance_inflation_factor_all_ten_regressors"] = vif(Xp, NONC)
RC.index = [REG[c] for c in NONC]; RC.index.name = "regressor"
sh = RC[["r_" + REG[c] for c in NONC]].copy(); sh.columns = [c.replace("cu_", "") for c in NONC]; sh.index = sh.columns
print("correlation (mech_pos: driving mechanical power, coefficient fixed at one; mech_neg: braking mechanical power):"); print(sh.round(2).to_string())
print("variance inflation factors:"); print(RC[[c for c in RC.columns if c.startswith("variance")]].rename(columns=lambda c: c.replace("variance_inflation_factor_", "")).round(2).to_string())
pairs = sorted(((abs(R.loc[a, b]), a, b) for i, a in enumerate(FIT) for b in FIT[i + 1:]), reverse=True)
print("pairs of fitted regressors with |r| > 0.6: " + "; ".join("%s ~ %s %+.3f" % (REG[a], REG[b], R.loc[a, b]) for v, a, b in pairs if v > 0.6))
write_csv(RC, "identifiability_regressor_correlation.csv", {**{c: 4 for c in RC.columns}, "mean": 5, "standard_deviation": 5})
_, a_, b_ = pairs[0]; add("A", "largest_correlation_between_two_fitted_regressors", R.loc[a_, b_], "", "largest absolute correlation among the nine fitted regressors: %s and %s" % (REG[a_], REG[b_]))
add("A", "correlation_N7520_14_and_waist_pitch_regressors", R.loc["cu_N7520_14", "cu_waist_pitch"], "", "correlation of the two filtered squared-torque regressors over the rows of the fit")
add("A", "correlation_N7520_14_and_N7520_22_regressors", R.loc["cu_N7520_14", "cu_N7520_22"], "", "correlation of the two filtered squared-torque regressors over the rows of the fit")
add("A", "correlation_N5020_arm_and_W4010_regressors", R.loc["cu_N5020_arm", "cu_W4010"], "", "correlation of the two filtered squared-torque regressors over the rows of the fit")
add("A", "correlation_N7520_22_and_braking_power_regressors", R.loc["cu_N7520_22", "mech_neg"], "", "correlation of the squared-torque regressor with the braking mechanical power (negative values) over the rows of the fit")
add("A", "correlation_driving_and_braking_power_regressors", R.loc["mech_pos", "mech_neg"], "", "correlation of the driving with the braking mechanical power over the rows of the fit")
add("A", "largest_variance_inflation_factor_nine_fitted_regressors", vif(Xp, FIT).max(), "", "largest variance inflation factor among the nine fitted regressors (%s)" % REG[vif(Xp, FIT).idxmax()])
def unit_norm_svd(Mx):
    Wn = Mx / np.linalg.norm(Mx, axis=0); return np.linalg.svd(Wn, full_matrices=False)
cols = ["const"] + FIT; _, s, Vt = unit_norm_svd(Xp[cols].values)
phi = (Vt.T ** 2) / s ** 2; prop = phi / phi.sum(axis=1, keepdims=True)              # prop[k, j]: share of the variance of coefficient k that belongs to singular value j
SV = pd.DataFrame({"singular_value": s, "condition_index": s[0] / s}, index=pd.RangeIndex(1, len(s) + 1, name="number"))
for i, c in enumerate(cols): SV["share_of_variance_percent_" + NAME[c]] = 100 * prop[i]
print("matrix of the ten fitted columns (constant and nine regressors), columns scaled to unit norm:")
print("   singular values " + ", ".join("%.3f" % v for v in s) + "; condition number %.2f" % (s[0] / s[-1]))
for j in (len(s) - 1, len(s) - 2):
    print("   singular value %.3f (condition index %.1f) carries of the variance of: " % (s[j], s[0] / s[j]) + ", ".join("%s %.0f%%" % (NAME[c], 100 * prop[i, j]) for i, c in enumerate(cols) if prop[i, j] > 0.25))
write_csv(SV, "identifiability_singular_values.csv", {"singular_value": 5, "condition_index": 3, **{c: 2 for c in SV.columns if c.startswith("share")}})
add("A", "condition_number_ten_fitted_columns", s[0] / s[-1], "", "largest over smallest singular value of the matrix with the constant and the nine fitted regressors as columns, each scaled to unit norm, rows of the fit")
Z = Xp[FIT].values - Xp[FIT].values.mean(0); sz = unit_norm_svd(Z)[1]
add("A", "condition_number_nine_fitted_regressors_centred", sz[0] / sz[-1], "", "the same without the constant column, the nine regressors centred before scaling (square root of the condition number of their correlation matrix)")
sd = unit_norm_svd(Xp[["const"] + NONC].values)[1]
add("A", "condition_number_with_driving_power", sd[0] / sd[-1], "", "as the first, with the driving mechanical power (coefficient fixed at one) as an eleventh column")
sr = unit_norm_svd(Xr[["const"] + CU16 + ["mech_neg"]].values)[1]
add("A", "condition_number_reference_structure", sr[0] / sr[-1], "", "as the first, for the reference structure: constant, 16 squared-torque regressors of the joint types and braking power (18 columns)")
print("   condition number with the nine regressors centred, no constant column: %.2f; with the driving power as an eleventh column: %.2f; reference structure (18 columns): %.2f" % (sz[0] / sz[-1], sd[0] / sd[-1], sr[0] / sr[-1]))

print("correlation of the parameters over the bootstrap coefficient sets:")
PC = []
for label, Cm in (("segments resampled, %d coefficient sets stored in g1_power_model_v2.json" % len(STORED), STORED.corr().values), ("sessions resampled, %d replicates" % N_SES, B_prop_ses[PARAM].corr().values),
                  ("sessions resampled, all %d possible resamples" % len(PROB), weighted_correlation(E_prop[PARAM].values, PROB))):
    t = pd.DataFrame(Cm, columns=["r_" + NAME[c] for c in PARAM]); t.insert(0, "resampling", label); t.insert(1, "parameter", [NAME[c] for c in PARAM]); PC.append(t)
    sh = pd.DataFrame(Cm, index=[NAME[c] for c in PARAM], columns=[NAME[c] for c in PARAM]); print("   " + label); print(sh.round(2).to_string())
    key = "stored_segment_sets" if "stored" in label else ("session_replicates" if "replicates" in label else "all_session_resamples")
    for a_, b_ in (("cu_N7520_14", "cu_waist_pitch"), ("cu_N5020_arm", "cu_W4010"), ("cu_N7520_14", "cu_N7520_22"), ("cu_N7520_22", "mech_neg"), ("const", "mech_neg")):
        add("A", "parameter_correlation_%s_and_%s_%s" % (NAME[a_], NAME[b_], key), sh.loc[NAME[a_], NAME[b_]], "", "correlation of the two parameters over the coefficient sets: " + label)
    off = sh.where(~np.eye(len(sh), dtype=bool)).abs().stack(); a_, b_ = off.idxmax()
    add("A", "largest_parameter_correlation_" + key, sh.loc[a_, b_], "", "largest absolute correlation between two parameters (%s and %s): %s" % (a_, b_, label))
write_csv(pd.concat(PC, ignore_index=True), "identifiability_parameter_correlation.csv", 4, index=False)

# ================================================================== B. reference structure: one coefficient per joint type
print("\n== B. reference structure: the 16 coefficients of the joint types against the shared coefficient of their actuator group ==")
tau, dq, T = g.arrays(df); nd = (df.fsm != 1).values
i_ref_seg, i_ref_ses, i_ref_all = interval(B_ref_seg), interval(B_ref_ses), exact_interval(E_ref, PROB)
i_prop_seg, i_prop_ses, i_prop_all, i_prop_long = interval(B_prop_seg), interval(B_prop_ses), exact_interval(E_prop, PROB), interval(L_prop_seg)
i_sh_seg, i_sh_ses = interval(B_shared_seg), interval(B_shared_ses)
vif16 = vif(Xr, CU16 + ["mech_neg"]); R16 = Xr[CU16].corr().where(~np.eye(len(CU16), dtype=bool))      # correlation between the regressors of two different joint types
def overlap(lo1, hi1, lo2, hi2): return int(lo1 <= hi2 and lo2 <= hi1)
rows = []
for t in g.TYPES:
    c = "cu_" + t; gn = GRP_OF[t]; gc = "cu_" + gn; mates = ["cu_" + m for m in g.ACT_GROUPS[gn]]; xg = Xr[mates].sum(axis=1); near = R16[c].abs().idxmax()
    r = dict(joint_type=t, actuator_group=gn, joints=len(g.TYPE_IDX[t]), joint_types_in_group=len(mates), torque_rms_Nm=float(np.sqrt((tau[nd][:, g.TYPE_IDX[t]] ** 2).mean())),
             share_of_group_squared_torque_percent=100 * Xr[c].mean() / xg.mean(), share_of_group_regressor_variance_percent=100 * np.cov(Xr[c].values, xg.values)[0, 1] / xg.var(),
             variance_inflation_factor=vif16[c], most_correlated_joint_type=near[3:], correlation_with_that_joint_type=R16.loc[near, c], copper_loss_mean_W=c_ref[c] * Xr[c].mean(), coefficient=c_ref[c],
             segments_lo=i_ref_seg[0][c], segments_hi=i_ref_seg[1][c], sessions_lo=i_ref_ses[0][c], sessions_hi=i_ref_ses[1][c], sessions_all_resamples_lo=i_ref_all[0][c], sessions_all_resamples_hi=i_ref_all[1][c],
             segment_replicates_at_zero_percent=100 * (B_ref_seg[c] <= AT_BOUND).mean(), session_replicates_at_zero_percent=100 * (B_ref_ses[c] <= AT_BOUND).mean(),
             group_coefficient=c_prop[gc], group_segments_lo=i_prop_seg[0][gc], group_segments_hi=i_prop_seg[1][gc], group_sessions_lo=i_prop_ses[0][gc], group_sessions_hi=i_prop_ses[1][gc],
             group_sessions_all_resamples_lo=i_prop_all[0][gc], group_sessions_all_resamples_hi=i_prop_all[1][gc])
    r.update(intervals_overlap_segments=overlap(r["segments_lo"], r["segments_hi"], r["group_segments_lo"], r["group_segments_hi"]),
             intervals_overlap_sessions=overlap(r["sessions_lo"], r["sessions_hi"], r["group_sessions_lo"], r["group_sessions_hi"]),
             intervals_overlap_sessions_all_resamples=overlap(r["sessions_all_resamples_lo"], r["sessions_all_resamples_hi"], r["group_sessions_all_resamples_lo"], r["group_sessions_all_resamples_hi"]),
             group_coefficient_inside_segment_interval=int(r["segments_lo"] <= r["group_coefficient"] <= r["segments_hi"]), group_coefficient_inside_session_interval=int(r["sessions_lo"] <= r["group_coefficient"] <= r["sessions_hi"]),
             group_coefficient_without_temperature_factor=c_shared[gc], group_without_temperature_factor_segments_lo=i_sh_seg[0][gc], group_without_temperature_factor_segments_hi=i_sh_seg[1][gc],
             group_without_temperature_factor_sessions_lo=i_sh_ses[0][gc], group_without_temperature_factor_sessions_hi=i_sh_ses[1][gc])
    r.update(intervals_overlap_segments_without_temperature_factor=overlap(r["segments_lo"], r["segments_hi"], r["group_without_temperature_factor_segments_lo"], r["group_without_temperature_factor_segments_hi"]),
             intervals_overlap_sessions_without_temperature_factor=overlap(r["sessions_lo"], r["sessions_hi"], r["group_without_temperature_factor_sessions_lo"], r["group_without_temperature_factor_sessions_hi"]))
    rows.append(r)
JT = pd.DataFrame(rows)
sh = JT[["joint_type", "actuator_group", "torque_rms_Nm", "share_of_group_squared_torque_percent", "share_of_group_regressor_variance_percent", "variance_inflation_factor", "coefficient", "segments_lo", "segments_hi", "sessions_lo",
         "sessions_hi", "group_coefficient", "group_segments_lo", "group_segments_hi", "group_sessions_lo", "group_sessions_hi", "intervals_overlap_segments", "intervals_overlap_sessions", "intervals_overlap_sessions_all_resamples"]]
sh.columns = ["joint type", "group", "tau rms", "tau^2 %", "var %", "VIF", "b type", "seg lo", "seg hi", "ses lo", "ses hi", "b group", "g seg lo", "g seg hi", "g ses lo", "g ses hi", "ovl seg", "ovl ses", "ovl all"]
print("tau rms: N*m, all frames outside the damping state; tau^2 %: share of the squared torque of the group; var %: share of the variance of the group regressor; VIF: variance inflation factor among the")
print("17 fitted regressors of the reference structure; coefficients in W N^-2 m^-2; seg: %d segment replicates; ses: %d session replicates; ovl: 1 if the interval of the joint type and that of the" % (N_SEG, N_SES))
print("group overlap (all: all possible session resamples)")
print(sh.round({"tau rms": 2, "tau^2 %": 1, "var %": 1, "VIF": 1, **{c: 4 for c in sh.columns[6:16]}}).to_string(index=False))
print("joint types with a variance inflation factor above 30: " + "; ".join("%s %.0f (most correlated with %s, r = %.2f)" % (r.joint_type, r.variance_inflation_factor, r.most_correlated_joint_type, r.correlation_with_that_joint_type)
                                                                           for r in JT.itertuples() if r.variance_inflation_factor > 30))
write_csv(JT, "identifiability_joint_type_coefficients.csv", {**{c: 6 for c in JT.columns}, "torque_rms_Nm": 4, "share_of_group_squared_torque_percent": 2, "share_of_group_regressor_variance_percent": 2, "variance_inflation_factor": 3,
                                                                "correlation_with_that_joint_type": 4, "copper_loss_mean_W": 4, "segment_replicates_at_zero_percent": 2, "session_replicates_at_zero_percent": 2}, index=False)
add("B", "largest_variance_inflation_factor_reference_structure", vif16[CU16].max(), "", "largest variance inflation factor among the 17 fitted regressors of the reference structure (%s)" % vif16[CU16].idxmax()[3:])
multi = JT[JT.joint_types_in_group > 1]
for key, label in (("segments", "%d segment replicates" % N_SEG), ("sessions", "%d session replicates" % N_SES), ("sessions_all_resamples", "all possible session resamples")):
    out = multi.joint_type[multi["intervals_overlap_" + key] == 0].tolist()
    print("joint types of the four groups with more than one joint type whose interval does not overlap that of the group, %s: %d of %d (%s)" % (label, len(out), len(multi), ", ".join(out) if out else "none"))
    add("B", "joint_types_not_overlapping_group_interval_" + key, len(out), "", "number of the %d joint types in groups with more than one joint type whose 95%% interval (reference structure) does not overlap that of the group "
        "coefficient (proposed model), %s: %s" % (len(multi), label, ", ".join(out) if out else "none"))
for key, label in (("segments", "%d segment replicates" % N_SEG), ("sessions", "%d session replicates" % N_SES)):
    out = multi.joint_type[multi["intervals_overlap_%s_without_temperature_factor" % key] == 0].tolist()
    print("   against the group coefficient of the model with shared coefficients and k_j = 1, %s: %d (%s)" % (label, len(out), ", ".join(out) if out else "none"))
    add("B", "joint_types_not_overlapping_group_interval_without_temperature_factor_" + key, len(out), "", "the same against the group coefficient of the model with shared coefficients and no temperature factor, "
        "%s: %s" % (label, ", ".join(out) if out else "none"))
rows = []
for gn, types in g.ACT_GROUPS.items():
    for a_, b_ in itertools.combinations(types, 2):
        ca, cb = "cu_" + a_, "cu_" + b_; r = dict(actuator_group=gn, joint_type_1=a_, joint_type_2=b_, coefficient_1=c_ref[ca], coefficient_2=c_ref[cb], difference=c_ref[ca] - c_ref[cb])
        for key, lo_hi in (("segments", interval(B_ref_seg[ca] - B_ref_seg[cb])), ("sessions", interval(B_ref_ses[ca] - B_ref_ses[cb])), ("sessions_all_resamples", exact_percentiles((E_ref[ca] - E_ref[cb]).values, PROB))):
            r[key + "_lo"], r[key + "_hi"] = float(lo_hi[0]), float(lo_hi[1]); r["interval_contains_zero_" + key] = int(lo_hi[0] <= 0 <= lo_hi[1])
        rows.append(r)
JD = pd.DataFrame(rows)
print("difference between the coefficients of two joint types of one group (reference structure), interval over the same replicates; 0 = the interval does not contain zero:")
print(JD.round(4).to_string(index=False))
write_csv(JD, "identifiability_joint_type_differences.csv", 6, index=False)
for key in ("segments", "sessions", "sessions_all_resamples"):
    add("B", "pairs_of_joint_types_with_different_coefficients_" + key, int((JD["interval_contains_zero_" + key] == 0).sum()), "", "number of the %d pairs of joint types of one group whose difference of coefficients "
        "(reference structure) has a 95%% interval that does not contain zero, %s" % (len(JD), key.replace("_", " ")))

# ================================================================== C. N7520-14.3 coefficient fixed on a grid; width and kind of the intervals
print("\n== C. N7520-14.3 coefficient fixed on a grid, the other parameters refitted; width of the intervals of all parameters ==")
N7 = pd.read_csv(os.path.join(SUP, "n7520_fixed_coefficient.csv"))
v0, v1 = float(N7.fixed_b_N7520_14.min()), float(N7.fixed_b_N7520_14.max()); grid = np.round(v0 + GRID_STEP * np.arange(int(round((v1 - v0) / GRID_STEP)) + 1), 6)
SPLITS = ["held_out_session", "held_out_action_class", "no_gestures_to_gestures", "no_locomotion_to_locomotion"]
def profile_row(kw, value=None):
    c = g.fit_bounded(Xp, y, **kw); r = dict(fixed_b_N7520_14=value, in_sample_rmse_W=rmse(Xp, c))
    for name, (mae, mx, n) in held_out_errors(Xp, kw).items(): r[name + "_mae_W"] = mae; r[name + "_max_W"] = mx
    r.update({NAME[p]: c[p] for p in PARAM if p != "cu_N7520_14"}); r["ratio_b_N7520_14_over_22"] = c["cu_N7520_14"] / c["cu_N7520_22"]; return r, c
free, _ = profile_row(KW)
PR = pd.DataFrame([profile_row(dict(fixed={"mech_pos": 1.0, "cu_N7520_14": float(v)}, upper={"mech_neg": 1.0}), float(v))[0] for v in grid])
CRIT = ["in_sample_rmse_W"] + [s_ + "_mae_W" for s_ in SPLITS]
for c in CRIT: PR.insert(PR.columns.get_loc(c) + 1, c[:-2] + "_minus_minimum_W", PR[c] - PR[c].min())
write_csv(PR, "identifiability_n7520_profile.csv", 6, index=False)
both = N7[N7.fixed_b_N7520_14.notna()].merge(PR, on="fixed_b_N7520_14", suffixes=("_stored", ""))
print("grid: %d values from %.3f to %.3f in steps of %.3f W N^-2 m^-2; check against the %d values of n7520_fixed_coefficient.csv: largest difference %.1e W (errors), %.1e (coefficients)" % (
    len(grid), grid[0], grid[-1], GRID_STEP, len(both), max(largest_difference(both[c + "_stored"], both[c]) for c in CRIT + [s_ + "_max_W" for s_ in SPLITS]),
    max(largest_difference(both.b_N7520_22_stored, both.b_N7520_22), largest_difference(both.b_waist_pitch_stored, both.b_waist_pitch))))
print("free fit: N7520-14.3 coefficient %.4f, in-sample RMSE %.3f W, error on held-out sessions %.3f W (largest %.2f W)" % (c_prop["cu_N7520_14"], free["in_sample_rmse_W"], free["held_out_session_mae_W"], free["held_out_session_max_W"]))
sh = PR.iloc[::max(1, int(round(0.006 / GRID_STEP)))][["fixed_b_N7520_14", "in_sample_rmse_W"] + [s_ + "_mae_W" for s_ in SPLITS] + ["held_out_session_max_W", "b_waist_pitch", "b_N7520_22", "eta"]]
sh.columns = ["b N7520-14.3", "RMSE in-sample", "session", "action class", "no gestures", "no locomotion", "session, largest", "b waist pitch", "b N7520-22.5", "eta"]
print("every sixth value of the grid (errors in W: mean absolute error of the segment mean on held-out data):"); print(sh.round(4).to_string(index=False))
def range_within(v, e, tol):
    """Interval of v around the minimum of e in which e stays within tol of the minimum; ends interpolated linearly between grid values, or the grid limit where the grid ends first"""
    i0 = int(np.argmin(e)); thr = e[i0] + tol; i = j = i0
    while i > 0 and e[i - 1] <= thr: i -= 1
    while j < len(v) - 1 and e[j + 1] <= thr: j += 1
    lo = v[i] if i == 0 else v[i] - (v[i] - v[i - 1]) * (thr - e[i]) / (e[i - 1] - e[i]); hi = v[j] if j == len(v) - 1 else v[j] + (v[j + 1] - v[j]) * (thr - e[j]) / (e[j + 1] - e[j])
    return float(lo), float(hi), int(i == 0), int(j == len(v) - 1)
rows = []
for c in CRIT:
    for tol in TOLERANCES_W:
        lo, hi, at_lo, at_hi = range_within(grid, PR[c].values, tol)
        rows.append(dict(error=c, tolerance_W=tol, minimum_W=PR[c].min(), fixed_value_at_minimum=float(grid[int(PR[c].values.argmin())]), largest_on_grid_W=PR[c].max(), free_fit_W=free[c], range_lo=lo, range_hi=hi,
                         range_starts_at_lower_grid_limit=at_lo, range_ends_at_upper_grid_limit=at_hi))
RG = pd.DataFrame(rows); write_csv(RG, "identifiability_n7520_profile_ranges.csv", 6, index=False)
print("range of the fixed coefficient in which an error stays within a tolerance of its minimum over the grid (limit: the range reaches the end of the grid):")
for r in RG.itertuples():
    print("   %-36s minimum %.4f W at %.3f, largest %.4f W; within %.2f W: %.4f%s to %.4f%s" % (r.error[:-2].replace("_", " "), r.minimum_W, r.fixed_value_at_minimum, r.largest_on_grid_W, r.tolerance_W,
          r.range_lo, " (limit)" if r.range_starts_at_lower_grid_limit else "", r.range_hi, " (limit)" if r.range_ends_at_upper_grid_limit else ""))
main = RG[RG.tolerance_W == TOLERANCES_W[0]].set_index("error")
add("C", "n7520_14_free_fit", c_prop["cu_N7520_14"], "W N^-2 m^-2", "N7520-14.3 coefficient of the proposed model fitted on all data")
add("C", "n7520_14_grid_lower_limit", grid[0], "W N^-2 m^-2", "smallest fixed value (smallest fixed value of n7520_fixed_coefficient.csv)")
add("C", "n7520_14_grid_upper_limit", grid[-1], "W N^-2 m^-2", "largest fixed value (largest fixed value of n7520_fixed_coefficient.csv)")
for c, nm in (("in_sample_rmse_W", "in_sample_rmse"), ("held_out_session_mae_W", "held_out_session_error")):
    add("C", nm + "_free_fit", free[c], "W", "proposed model with the N7520-14.3 coefficient free" + ("" if c.startswith("in_") else " in every fold"))
    add("C", nm + "_minimum_on_grid", main.minimum_W[c], "W", "smallest value over the grid of fixed N7520-14.3 coefficients"); add("C", nm + "_largest_on_grid", main.largest_on_grid_W[c], "W", "largest value over the grid")
    add("C", nm + "_fixed_value_at_minimum", main.fixed_value_at_minimum[c], "W N^-2 m^-2", "fixed N7520-14.3 coefficient at which the value is smallest")
    for tol in TOLERANCES_W:
        r = RG[(RG.error == c) & (RG.tolerance_W == tol)].iloc[0]
        add("C", "%s_within_%.2f_W_range_lo" % (nm, tol), r.range_lo, "W N^-2 m^-2", "lower end of the range of the fixed coefficient in which the value stays within %.2f W of its minimum%s" % (tol, "; it is the lower limit of the grid" if r.range_starts_at_lower_grid_limit else ""))
        add("C", "%s_within_%.2f_W_range_hi" % (nm, tol), r.range_hi, "W N^-2 m^-2", "upper end of that range%s" % ("; it is the upper limit of the grid" if r.range_ends_at_upper_grid_limit else ""))
add("C", "waist_pitch_change_per_unit_of_n7520_14", (PR.b_waist_pitch.iloc[-1] - PR.b_waist_pitch.iloc[0]) / (grid[-1] - grid[0]), "", "change of the refitted waist pitch coefficient per unit of the fixed N7520-14.3 coefficient, over the whole grid")
add("C", "n7520_22_change_per_unit_of_n7520_14", (PR.b_N7520_22.iloc[-1] - PR.b_N7520_22.iloc[0]) / (grid[-1] - grid[0]), "", "change of the refitted N7520-22.5 coefficient per unit of the fixed N7520-14.3 coefficient, over the whole grid")
add("C", "waist_pitch_at_lower_grid_limit", PR.b_waist_pitch.iloc[0], "W N^-2 m^-2", "refitted waist pitch coefficient with the N7520-14.3 coefficient at the lower limit of the grid")
add("C", "waist_pitch_at_upper_grid_limit", PR.b_waist_pitch.iloc[-1], "W N^-2 m^-2", "refitted waist pitch coefficient with the N7520-14.3 coefficient at the upper limit of the grid")

def at_bound(B, c): return (B[c] <= AT_BOUND) | (B[c] >= 1 - AT_BOUND) if c == "mech_neg" else (B[c] <= AT_BOUND) if c != "const" else pd.Series(False, index=B.index)
SCHEMES = [("segments_%d" % N_SEG, i_prop_seg, B_prop_seg, None), ("segments_%d" % N_SEG_LONG, i_prop_long, L_prop_seg, None), ("sessions_%d" % N_SES, i_prop_ses, B_prop_ses, None), ("sessions_all_resamples", i_prop_all, E_prop, PROB)]
IW = pd.DataFrame({"label": [LABEL[p] for p in PARAM], "value": c_prop[PARAM].values}, index=pd.Index([NAME[p] for p in PARAM], name="parameter"))
for key, (lo, hi), B, w in SCHEMES:
    lo, hi = lo[PARAM].values, hi[PARAM].values; v = c_prop[PARAM].values
    IW[key + "_lo"], IW[key + "_hi"] = lo, hi; IW[key + "_half_width_percent_of_value"] = 100 * (hi - lo) / 2 / v
    IW[key + "_lo_minus_value_percent"], IW[key + "_hi_minus_value_percent"] = 100 * (lo / v - 1), 100 * (hi / v - 1)
    IW[key + "_replicates_at_a_bound_percent"] = [100 * (float(at_bound(B, p).mean()) if w is None else float(w[at_bound(B, p).values].sum() / w.sum())) for p in PARAM]
write_csv(IW, "identifiability_interval_widths.csv", {**{c: 6 for c in IW.columns}, **{c: 2 for c in IW.columns if "percent" in c}})
sh = IW[["value"] + [k_ + s_ for k_, _, _, _ in SCHEMES for s_ in ("_lo", "_hi", "_half_width_percent_of_value")]].copy()
sh.columns = ["value"] + [a_ + b_ for a_ in ("seg %d" % N_SEG, "seg %d" % N_SEG_LONG, "ses %d" % N_SES, "ses all") for b_ in (" lo", " hi", " +-%")]
print("95%% intervals of the proposed model (2.5th and 97.5th percentile) and their half-width in per cent of the value: segments resampled (%d and %d replicates), sessions resampled (%d replicates and all possible resamples):" % (N_SEG, N_SEG_LONG, N_SES))
print(sh.round({**{c: 4 for c in sh.columns}, **{c: 1 for c in sh.columns if c.endswith("%")}}).to_string())
print("replicates at a bound, per cent (values of 0.005 or more): " + "; ".join("%s: %s" % (k_.replace("_", " "), ", ".join("%s %.2f" % (p, v) for p, v in IW[k_ + "_replicates_at_a_bound_percent"].items() if v >= 0.005) or "none") for k_, _, _, _ in SCHEMES))
for key, (lo, hi), _, _ in SCHEMES: add("C", "copper_loss_intervals_excluding_zero_" + key, int((lo[CU] > 0).sum()), "", "number of the eight copper-loss coefficients whose 95%% interval has a lower end above zero, %s" % key.replace("_", " "))
OUT = N7[N7.fixed_ratio_b_N7520_14_over_22.notna()]
for r in OUT.itertuples():
    tag = "ratio_%.2f" % r.fixed_ratio_b_N7520_14_over_22; v = float(r.b_N7520_14); what = "N7520-14.3 coefficient of the fit with the ratio of the two N7520 coefficients fixed at %.4f (n7520_fixed_coefficient.csv)" % r.fixed_ratio_b_N7520_14_over_22
    add("C", "n7520_14_with_" + tag, v, "W N^-2 m^-2", what)
    msg = []
    for key, (lo, hi), B, w in SCHEMES:
        above = float((B["cu_N7520_14"] >= v).mean()) if w is None else float(w[(B["cu_N7520_14"] >= v).values].sum() / w.sum())
        add("C", "n7520_14_with_%s_minus_upper_end_%s" % (tag, key), v - hi["cu_N7520_14"], "W N^-2 m^-2", "that coefficient minus the upper end of the 95%% interval of the free coefficient, %s (positive: outside the interval)" % key.replace("_", " "))
        add("C", "replicates_at_or_above_n7520_14_with_%s_%s" % (tag, key), 100 * above, "%", "share of the replicates in which the free N7520-14.3 coefficient is at or above that coefficient, %s" % key.replace("_", " "))
        msg.append("%s upper end %.4f, %.2f%% of the replicates at or above" % (key.replace("_", " "), hi["cu_N7520_14"], 100 * above))
    for c, nm in (("in_sample_rmse_W", "in_sample_rmse"), ("held_out_session_mae_W", "held_out_session_error")):
        add("C", "%s_at_n7520_14_with_%s" % (nm, tag), np.interp(v, grid, PR[c].values), "W", "value on the grid (interpolated) with the N7520-14.3 coefficient fixed at that coefficient and the others refitted")
        add("C", "n7520_14_with_%s_inside_range_%s_within_%.2f_W" % (tag, nm, TOLERANCES_W[0]), int(main.range_lo[c] <= v <= main.range_hi[c]), "", "1 if that coefficient lies inside the range in which the value stays within %.2f W of its minimum" % TOLERANCES_W[0])
    print("N7520-14.3 coefficient with the ratio fixed at %.4f: %.4f; %s; on the grid: in-sample RMSE %.3f W, held-out sessions %.3f W" % (r.fixed_ratio_b_N7520_14_over_22, v, "; ".join(msg),
          np.interp(v, grid, PR.in_sample_rmse_W.values), np.interp(v, grid, PR.held_out_session_mae_W.values)))
slope = (PR.b_waist_pitch.iloc[-1] - PR.b_waist_pitch.iloc[0]) / (grid[-1] - grid[0])          # change of the refitted waist pitch coefficient per unit of the fixed N7520-14.3 coefficient
def combination(B): return B["cu_waist_pitch"] - slope * B["cu_N7520_14"]                      # stays constant along the grid
vc = float(combination(c_prop)); msg = []
print("largest deviation of the refitted waist pitch coefficient from a straight line over the grid: %.1e" % largest_difference(PR.b_waist_pitch, PR.b_waist_pitch.iloc[0] + slope * (grid - grid[0])))
add("C", "compensated_combination_value", vc, "W N^-2 m^-2", "waist pitch coefficient plus %.4f times the N7520-14.3 coefficient (proposed model, all data): the combination of the two that the refits keep constant along the grid" % -slope)
for key, _, B, w in SCHEMES:
    lo, hi = interval(combination(B)) if w is None else exact_percentiles(combination(B).values, w)
    add("C", "compensated_combination_lo_" + key, lo, "W N^-2 m^-2", "2.5th percentile of that combination, %s" % key.replace("_", " ")); add("C", "compensated_combination_hi_" + key, hi, "W N^-2 m^-2", "97.5th percentile of that combination, %s" % key.replace("_", " "))
    add("C", "compensated_combination_half_width_percent_" + key, 100 * (hi - lo) / 2 / vc, "%", "half of the width of the 95%% interval of that combination over its value, %s" % key.replace("_", " "))
    msg.append("%s %.4f to %.4f (+-%.1f%%)" % (key.replace("_", " "), lo, hi, 100 * (hi - lo) / 2 / vc))
print("combination that stays constant along the grid, b waist pitch + %.3f b N7520-14.3 = %.4f: %s" % (-slope, vc, "; ".join(msg)))
rows = []
for key, B in (("segments_%d" % N_SEG, B_prop_seg), ("sessions_%d" % N_SES, B_prop_ses)):
    for p in PARAM:
        v = c_prop[p]; lo, hi = B[p].quantile(Q[0]), B[p].quantile(Q[1]); s_ = B[p].std()
        rows.append(dict(resampling=key, parameter=NAME[p], value=v, mean_of_replicates=B[p].mean(), standard_deviation_of_replicates=s_, percentile_lo=lo, percentile_hi=hi, basic_lo=2 * v - hi, basic_hi=2 * v - lo,
                         normal_lo=v - 1.96 * s_, normal_hi=v + 1.96 * s_))
IK = pd.DataFrame(rows); write_csv(IK, "identifiability_interval_kinds.csv", 6, index=False)
print("three kinds of interval from the same replicates (percentile is the kind of the package; basic: 2 value - percentiles; normal: value +- 1.96 sd of the replicates), N7520-14.3 coefficient and eta:")
print(IK[IK.parameter.isin(["b_N7520_14", "eta"])].drop(columns=["mean_of_replicates", "standard_deviation_of_replicates"]).round(4).to_string(index=False))

# ================================================================== D. what the session resamples contain
print("\n== D. session resampling: replicates without a session with locomotion ==")
LOCO_SES = np.array(sorted(set(boots[loco]))); li = [list(sess).index(b) for b in LOCO_SES]
has_500 = np.array([bool(np.isin(d, LOCO_SES).any()) for d in D_SES]); has_all = COUNTS[:, li].sum(axis=1) > 0
p_none = float((1 - len(LOCO_SES) / len(sess)) ** len(sess))
print("sessions with locomotion (numbering of the article): %s, with %s segments; %d of the %d sessions" % (", ".join(str(int(b) + 1) for b in LOCO_SES), " and ".join(str(len(set(segid[loco & (boots == b)]))) for b in LOCO_SES), len(LOCO_SES), len(sess)))
print("replicates without a session with locomotion: %d of %d (%.1f%%); probability over all possible resamples %.2f%% (check: (1 - %d/%d)^%d = %.2f%%)" % ((~has_500).sum(), N_SES, 100 * (~has_500).mean(), 100 * PROB[~has_all].sum(), len(LOCO_SES), len(sess), len(sess), 100 * p_none))
rows = []
for key, B, w, has in (("%d replicates" % N_SES, B_prop_ses, np.full(N_SES, 1.0 / N_SES), has_500), ("all %d possible resamples" % len(PROB), E_prop, PROB, has_all)):
    for label, m in (("all", np.ones(len(B), bool)), ("with at least one session with locomotion", has), ("without a session with locomotion", ~has)):
        for p in PARAM:
            v = B[p].values[m]; ww = w[m]
            lo, med, hi = (np.quantile(v, [Q[0], 0.5, Q[1]]) if key.endswith("replicates") else exact_percentiles(v, ww, (Q[0], 0.5, Q[1])))
            rows.append(dict(resamples=key, replicates=label, parameter=NAME[p], number_of_resamples=int(m.sum()), probability_percent=100 * ww.sum() / w.sum(), value_all_data=c_prop[p], lo=lo, median=med, hi=hi, smallest=v.min(), largest=v.max(),
                             at_a_bound_percent=100 * float(ww[at_bound(B, p).values[m]].sum() / ww.sum())))
SR = pd.DataFrame(rows); write_csv(SR, "identifiability_session_resampling.csv", {**{c: 6 for c in SR.columns}, "probability_percent": 3, "at_a_bound_percent": 3}, index=False)
print("braking coefficient eta (value on all data %.3f): 2.5th percentile, median, 97.5th percentile, smallest, largest" % c_prop["mech_neg"])
print(SR[SR.parameter == "eta"][["resamples", "replicates", "number_of_resamples", "probability_percent", "lo", "median", "hi", "smallest", "largest", "at_a_bound_percent"]].round(3).to_string(index=False))
e5 = SR[(SR.parameter == "eta") & SR.resamples.str.endswith("replicates")].set_index("replicates"); ea = SR[(SR.parameter == "eta") & SR.resamples.str.startswith("all")].set_index("replicates")
add("D", "sessions_with_locomotion", len(LOCO_SES), "", "sessions with locomotion segments: sessions %s of the article" % " and ".join(str(int(b) + 1) for b in LOCO_SES))
add("D", "session_replicates_without_locomotion", int((~has_500).sum()), "", "number of the %d session replicates (seed %d) that contain no session with locomotion" % (N_SES, SEED_SES))
add("D", "session_replicates_without_locomotion_percent", 100 * (~has_500).mean(), "%", "the same as a share of the %d replicates" % N_SES)
add("D", "probability_of_a_resample_without_locomotion_percent", 100 * PROB[~has_all].sum(), "%", "probability that a resample of the %d sessions contains none of the %d sessions with locomotion, (1 - %d/%d)^%d" % (len(sess), len(LOCO_SES), len(LOCO_SES), len(sess), len(sess)))
for tag, e_, what in (("replicates", e5, "%d session replicates" % N_SES), ("all_resamples", ea, "all possible session resamples")):
    for lab, nm in (("all", "all"), ("with at least one session with locomotion", "with_locomotion"), ("without a session with locomotion", "without_locomotion")):
        add("D", "eta_lo_%s_%s" % (nm, tag), e_.lo[lab], "", "2.5th percentile of the braking coefficient, %s, resamples: %s" % (what, lab)); add("D", "eta_hi_%s_%s" % (nm, tag), e_.hi[lab], "", "97.5th percentile of the braking coefficient, %s, resamples: %s" % (what, lab))
    add("D", "eta_median_without_locomotion_" + tag, e_["median"]["without a session with locomotion"], "", "median of the braking coefficient over the resamples without a session with locomotion, " + what)
    add("D", "eta_smallest_without_locomotion_" + tag, e_.smallest["without a session with locomotion"], "", "smallest braking coefficient over the resamples without a session with locomotion, " + what)
    add("D", "eta_largest_without_locomotion_" + tag, e_.largest["without a session with locomotion"], "", "largest braking coefficient over the resamples without a session with locomotion, " + what)
    add("D", "eta_at_a_bound_without_locomotion_percent_" + tag, e_.at_a_bound_percent["without a session with locomotion"], "%", "share of the resamples without a session with locomotion in which the braking coefficient is at zero or at one, " + what)
w5 = SR[SR.resamples.str.endswith("replicates") & (SR.replicates == "with at least one session with locomotion")].set_index("parameter"); a5 = SR[SR.resamples.str.endswith("replicates") & (SR.replicates == "all")].set_index("parameter")
ch = pd.DataFrame({"lo_all": a5.lo, "hi_all": a5.hi, "lo_with_locomotion": w5.lo, "hi_with_locomotion": w5.hi}); ch["width_ratio"] = (ch.hi_with_locomotion - ch.lo_with_locomotion) / (ch.hi_all - ch.lo_all)
print("intervals of all parameters over the %d replicates, and over the %d replicates with at least one session with locomotion (width_ratio: second over first):" % (N_SES, int(has_500.sum()))); print(ch.round(4).to_string())
first = int(sess[0]); none_first = np.array([not bool((d == first).any()) for d in D_SES])
robots = sorted(set(meta.robot.values[boots == first])); other = sorted(set(meta.robot.values[boots != first]))
if set(robots).isdisjoint(other):
    print("session %d is the only session of robot %s: %d of the %d replicates (%.1f%%) do not contain it; probability over all possible resamples %.2f%%" % (first + 1, robots[0], none_first.sum(), N_SES, 100 * none_first.mean(), 100 * PROB[COUNTS[:, 0] == 0].sum()))
    add("D", "session_replicates_without_robot_%s_percent" % robots[0], 100 * none_first.mean(), "%", "share of the %d session replicates that do not contain session %d, the only session of robot %s" % (N_SES, first + 1, robots[0]))
    add("D", "probability_of_a_resample_without_robot_%s_percent" % robots[0], 100 * PROB[COUNTS[:, 0] == 0].sum(), "%", "probability that a resample of the %d sessions does not contain session %d" % (len(sess), first + 1))

# ================================================================== E. kind of interval formed by the scripts
print("\n== E. kind of the intervals: statements of the scripts and comparison with the stored interval ends ==")
CODE = [("analysis/17_finalize_v2.py", "boot_fit(Xf.reset_index(drop=True), y, segs, 300)", "proposed model, segments resampled: number of replicates"),
        ("analysis/17_finalize_v2.py", "BS.quantile(.025)", "proposed model, segments resampled (Table 3): interval ends = 2.5th and 97.5th percentile of the replicates"),
        ("analysis/24_revision_analyses.py", "for r in range(500):", "proposed model, sessions resampled: number of replicates"),
        ("analysis/24_revision_analyses.py", "BS.quantile(.025)", "proposed model, sessions resampled (Table 3): interval ends = 2.5th and 97.5th percentile of the replicates"),
        ("analysis/24_revision_analyses.py", "for r in range(100):", "Eq. (4), coverage test: coefficient sets from 100 resamples of the segments of the training sessions"),
        ("analysis/24_revision_analyses.py", "sd_par=(Bf @ xb).std()", "Eq. (4), coverage test: parameter part = standard deviation of the segment prediction over these coefficient sets"),
        ("analysis/17_finalize_v2.py", "bootstrap_samples=", "g1_power_model_v2.json: the stored coefficient sets are the segment replicates"),
        ("analysis/09_diagnostics.py", "Bs.quantile(.025)", "reference structure, segments resampled: interval ends = 2.5th and 97.5th percentile of the replicates"),
        ("analysis_supplementary/32_n7520_coefficient.py", "Bses.quantile(.025)", "reference structure, sessions resampled: interval ends = 2.5th and 97.5th percentile of the replicates")]
rows = []
for path, pattern, what in CODE:
    f = os.path.join(ROOT, *path.split("/"))
    if not os.path.exists(f): continue
    for no, line in enumerate(open(f, encoding="utf-8").read().split("\n"), 1):
        if pattern in line: rows.append(dict(script=path, line=no, what=what, statement=" ".join(line.split())[:200]))
CL = pd.DataFrame(rows); write_csv(CL, "identifiability_interval_code_lines.csv", 6, index=False)
for r in CL.itertuples(): print("   %s, line %d: %s\n      %s" % (r.script, r.line, r.what, r.statement[:170]))
print("pandas quantile with its default: linear interpolation between the two nearest order statistics; replicates at a bound enter unchanged; no bias correction")
for path, what, mine, cols in (
        (("analysis", "v2_coef_table.csv"), "proposed model, segments resampled", i_prop_seg, ("lo", "hi")), (("analysis", "rev_coef_session_bootstrap.csv"), "proposed model, sessions resampled", i_prop_ses, ("session_lo", "session_hi")),
        (("analysis_supplementary", "reference_structure_session_bootstrap.csv"), "reference structure, segments resampled", i_ref_seg, ("segment_lo", "segment_hi")),
        (("analysis_supplementary", "reference_structure_session_bootstrap.csv"), "reference structure, sessions resampled", i_ref_ses, ("session_lo", "session_hi"))):
    f = os.path.join(ROOT, *path)
    if not os.path.exists(f): continue
    st = pd.read_csv(f, index_col=0); ix = [c for c in st.index if c in mine[0].index]; d = max(largest_difference(mine[0][ix], st.loc[ix, cols[0]]), largest_difference(mine[1][ix], st.loc[ix, cols[1]]))
    print("check: %s: 2.5th and 97.5th percentile of the replicates regenerated here against %s, largest difference %.1e (stored with five decimals)" % (what, "/".join(path), d))
    add("E", "largest_difference_to_stored_interval_ends_" + what.replace(", ", "_").replace(" ", "_"), d, "W N^-2 m^-2 (P0: W)", "largest difference between the 2.5th and 97.5th percentile of the replicates regenerated here and the interval ends stored in %s (five decimals)" % "/".join(path))
f = os.path.join(HERE, "regressor_collinearity.csv")
if os.path.exists(f):
    st = pd.read_csv(f, index_col=0); print("check: variance inflation factors of the eight squared-torque regressors against regressor_collinearity.csv, largest difference %.1e" % largest_difference(vif(Xp, CU), st.variance_inflation_factor.reindex(CU)))

SM = pd.DataFrame(SUMMARY); write_csv(SM, "identifiability_summary.csv", 6, index=False)
print("\nresult files written next to this script: " + ", ".join(FILES))
