"""Variants of the braking term of the proposed model: braking coefficient fixed at one, and braking split by the sign of the terminal power.

This script was written after the analysis, to recompute from the released data the values of the article listed below; the script that produced them for the article was not kept. Every value is computed here from the telemetry. Values of the article appear only in this docstring; none is entered in the code.
Values recomputed (numbering of the revised article):
  - Supplementary Table S4, rows 1 to 3 ("Proposed, Eq. (2)", "Braking coefficient fixed at one", "Braking split by the sign of the terminal power"): all cells.
  - Supplementary Note S2, paragraph "Braking split by the sign of the terminal power", except its last sentence: the coefficient of the returned power on all data and its range over the fits that leave out one session, the errors of the three forms on held-out sessions, on a held-out action class and on gestures with no gesture data in the fit, the error of the split form on these gestures "at the lowest sum of squares found with 20 further starts", and the three in-sample root-mean-square errors.
  - Section 3.7: the errors of the three forms on held-out sessions.
Result files, written into this folder (analysis_supplementary): braking_variants.csv (one row per variant) and braking_variants_fits.csv (one row per fit: all data and every fold of the four splits).
Scripts that must have run before, in this order: analysis/01_load.py (writes the cache analysis/frames.pkl), analysis/03_sessions_offsets.py (writes the cache analysis/boot.pkl). The script imports analysis/g1power.py and reads no result file of another script. Runs for about three minutes.
Usage: python 31_braking_variants.py <package folder>

Computed for each variant: the error of the segment-mean power on the four hold-out splits of Section 2.9 (mean absolute error and largest error), the in-sample root-mean-square error over the rows of the fit, and the coefficients fitted on all data.
  1  Proposed, Eq. (2): the braking coefficient eta multiplies sum_j min(tau_j*dq_j, 0), 0 <= eta <= 1. Same fit as analysis/17_finalize_v2.py (parts 1 and 2); it is repeated here as the check of this script against analysis/v2_holdout_splits.csv (model v2) and g1_power_model_v2.json.
  2  Braking coefficient fixed at one.
  3  Braking split by the sign of the terminal power (Section 2.4): P = P0 + sum_j max(p_j, 0) + eta_r * sum_j min(p_j, 0) with p_j = b_g*tau_j^2*k_j + tau_j*dq_j and the return coefficient 0 <= eta_r <= 1. The sign of p_j depends on the copper-loss coefficients, so this form is not linear in its parameters and is fitted by non-linear least squares (scipy.optimize.least_squares, trust-region reflective, analytic Jacobian). With eta_r = 1 it is identical to variant 2. Also reported: eta_r over the nine fits that leave out one session each.

The sum of squares of form 3 is piecewise quadratic in the coefficients and has several local minima. Note S2 states the start of the non-linear fit ("Each fit was started from the coefficients of Eq. (2) fitted on the same data") and gives the error on gestures with no gesture data in the fit also for the lowest sum of squares found with 20 further starts; it does not state the scaling of the parameters or the tolerances of the solver. Form 3 is therefore written as three rows:
  3a main row, the one that corresponds to row 3 of Table S4 and to the start stated in Note S2: one solve started from the fit of Eq. (2) on the same rows (its ten parameters, eta as the start of eta_r), the parameters scaled by the columns of the Jacobian, as g.fit_bounded scales the columns of the linear fits, and tolerances of 1e-12.
  3b sensitivity row: same start, scipy.optimize.least_squares called with its default settings (no scaling of the parameters, tolerances of 1e-8). It differs from 3a only in the path of the solver. It is not the main row.
  3c check for local minima, the row of the value that Note S2 gives for the lowest sum of squares found with 20 further starts: the solve of lowest sum of squares among 3a, 3b and N_STARTS = 20 further solves with the settings of 3a, in whose starts the copper-loss coefficients of the fit of Eq. (2) are multiplied by log-normal factors (standard deviation 0.5 in the logarithm) and eta_r is drawn uniformly between 0 and 1 (seed fixed below). It is the lowest sum of squares found and is not guaranteed to be the global minimum; a coefficient that is zero in the fit of Eq. (2) starts at zero in every further start.
Where rows 3a and 3c differ, the solves ended in different local minima, and the hold-out error of form 3 depends on which minimum the solver reaches; rows 3a and 3b differ by the stopping point of the solver inside one minimum. The script prints the fits concerned. In the fit on the 1417 rows without gestures, row 3c reaches a lower sum of squares than row 3a, 184965.8 against 185016.2 W^2 (in-sample root-mean-square error 11.4251 against 11.4267 W), and gives 6.01 / 16.98 W on the gestures against 6.68 / 19.99 W; the two fits differ mainly in the coefficient of the W4010 group, 0.44 against 0.

Not computed here:
  - The statistics of the per-joint terminal power of Section 2.4, paragraph "Braking" (share of the braking joint-frames with positive terminal power, and mean power at the terminals with negative terminal power, in locomotion and elsewhere). The last sentence of the paragraph of Note S2 repeats the second of them.
  - "Braking applied to the summed joint power" of Note S2, which is computed by analysis/26_review2_checks.py, part E (analysis/rev2_model_variants.csv, second row).

Rows of the fit, alignment with the sensor response of Eq. (1) as in Eq. (3), bounds and the four splits are those of analysis/17_finalize_v2.py and analysis/37_fit_model_variants.py: fresh BMS samples outside the damping state, driving coefficient fixed at one, copper-loss coefficients >= 0, P0 free. The per-frame terminal power is passed through the same sensor response as the regressors of Eq. (2); the script asserts that its alignment reproduces g.bms_align.

Values that differ from the print. One value, the largest error in Table S4, row 3, "No gestures -> gestures" (printed 6.7 / 19.9 W); every other value listed above is reproduced at the printed precision by rows 1, 2 and 3a, and the 6.0 W of Note S2 by row 3c.
  - Largest error: the article prints 19.9 W; the main row 3a gives 19.99 W, which is 20.0 at the printed precision. The difference is at the level of the solver: the sum of squares has kinks, the solve stops on its step and function tolerances, and stopping points inside the same local minimum give 19.93 W (row 3b) to 19.99 W (row 3a). Note S2 states the start of the fit and not the settings of the solver. The settings of the main row were not changed to obtain the digit.
The mean error of the same cell is not a difference: Note S2 states the start of each fit and gives both values, "rises from 4.6 W to 6.7 W (to 6.0 W at the lowest sum of squares found with 20 further starts)"; row 3a gives 6.68 W and row 3c 6.01 W.
The coefficient b N7520-14.3 of row 3 (printed 0.0305) is 0.030549 in row 3a, next to the rounding boundary; it is reproduced, but its fourth decimal is at the level of the solver (row 3b: 0.030550)."""
import sys, os
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.sparse import csr_matrix
ROOT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
import g1power as g
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)
N_STARTS = 20                                   # further starts of the non-linear fit in the check for local minima (row 3c)
rng = np.random.default_rng(1)

# ================================================================== rows and regressors of the proposed model (as in 17_finalize_v2.py)
df = g.load(ROOT)
X = g.features(df, g.V2_SPEC); X.insert(0, "const", 1.0)
meta_all, Xa = g.bms_align(df, X); k = (meta_all.fsm != 1).values
meta = meta_all[k]; Xf = g.tie_types(Xa[k]); y = meta.P_bms.values; XV = Xf.values
GROUPS = list(g.ACT_GROUPS); NG = len(GROUPS)
assert list(Xf.columns) == ["const"] + [f"cu_{gn}" for gn in GROUPS] + ["mech_pos", "mech_neg"]
segid = np.asarray(meta.segid); boots = np.asarray(meta.boot); acts = np.asarray(meta.action)
gest = ~meta.action.isin(g.LOCO + ["stand still", "squat"]).values; loco = meta.action.isin(g.LOCO).values
ALL = np.arange(len(y))
print("rows of the fit: %d fresh BMS samples, %d segments, %d sessions" % (len(y), len(set(segid)), len(set(boots))))

# ================================================================== per-joint quantities and the sensor response for the terminal power
tau, dq, T = g.arrays(df)
CU = g.features(df, {**g.V2_SPEC, "cu": "joint"})[[f"cu_{n}" for n in g.JN]].values      # tau_j^2 * k_j, one column per joint
PM = tau * dq                                                                           # tau_j * dq_j
GRP = np.zeros(len(g.JN), int)                                                          # coefficient group of every joint
for gi, gn in enumerate(GROUPS):
    for t in g.ACT_GROUPS[gn]: GRP[g.TYPE_IDX[t]] = gi
G = np.zeros((len(g.JN), NG)); G[np.arange(len(g.JN)), GRP] = 1.0
# frames that enter each row of the fit: lags 0..K inside the segment, with the weights of g.BMS_FIR (the selection of the rows is that of g.bms_align)
K = len(g.BMS_FIR) - 1
seg_code = pd.factorize(df.segid)[0]; rank = df.groupby("segid", sort=False).cumcount().values
frame_at = -np.ones((seg_code.max() + 1, rank.max() + 1), int); frame_at[seg_code, rank] = np.arange(len(df))
pos = df.index.get_indexer(meta.index)
LAG = frame_at[seg_code[pos][:, None], rank[pos][:, None] - np.arange(K + 1)[None, :]]; assert (LAG >= 0).all()
ALIGN = csr_matrix((np.tile(g.BMS_FIR, len(pos)), (np.repeat(np.arange(len(pos)), K + 1), LAG.ravel())), shape=(len(pos), len(df)))
chk = np.column_stack([ALIGN @ (CU @ G), ALIGN @ np.clip(PM, 0, None).sum(1), ALIGN @ np.clip(PM, None, 0).sum(1)])
dmax = float(np.abs(chk - XV[:, 1:]).max()); assert dmax < 1e-8
print("check: regressors of Eq. (2) rebuilt from the per-joint quantities and the lag table agree with g.bms_align (largest difference %.1e)" % dmax)

# ================================================================== the variants. Every fit returns theta = [P0, b of the eight groups, braking or return coefficient]
def linear_variant(kw):
    """Eq. (2) with the bounded least squares of g.fit_bounded; kw as in the other scripts."""
    def fit(rows): c = g.fit_bounded(Xf.iloc[rows], y[rows], **kw).values; return np.r_[c[:NG + 1], c[NG + 2]]
    def predict(th, rows): return XV[rows] @ np.r_[th[:NG + 1], 1.0, th[NG + 1]]
    return fit, predict
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})                              # proposed model, as in 17_finalize_v2.py
KW_ONE = dict(fixed={"mech_pos": 1.0, "mech_neg": 1.0})                                  # braking coefficient fixed at one
fit_eq2, predict_eq2 = linear_variant(KW)

class TerminalPower:
    """Form split by the sign of the terminal power, on the given rows of the fit."""
    def __init__(self, rows):
        a = ALIGN[rows]; fr = np.unique(a.indices); self.A = a[:, fr].tocsr(); self.c = CU[fr]; self.m = PM[fr]; self.th = None
    def p(self, th):
        if self.th is None or not np.array_equal(th, self.th): self.th = th.copy(); self.pj = self.c * th[1:NG + 1][GRP] + self.m        # terminal power p_j of every joint and frame
        return self.pj
    def predict(self, th):
        p = self.p(th); return self.A @ (th[0] + p.sum(1) - (1.0 - th[NG + 1]) * np.minimum(p, 0.0).sum(1))
    def jac(self, th):
        p = self.p(th); return self.A @ np.column_stack([np.ones(len(p)), (self.c * np.where(p < 0, th[NG + 1], 1.0)) @ G, np.minimum(p, 0.0).sum(1)])
BOUNDS = (np.r_[-np.inf, np.zeros(NG), 0.0], np.r_[np.inf, np.full(NG, np.inf), 1.0])    # P0 free, b >= 0, 0 <= eta_r <= 1
SCALED = dict(x_scale="jac", ftol=1e-12, xtol=1e-12, gtol=1e-12, max_nfev=2000)          # settings of rows 3a and 3c; row 3b uses the defaults of scipy
def nl_solve(tp, yy, x0, **settings): return least_squares(lambda th: tp.predict(th) - yy, x0, jac=tp.jac, bounds=BOUNDS, method="trf", **settings)
NL = {}                                                                                 # solves of form 3 by set of rows, shared by rows 3a, 3b and 3c
def nl_fit(rows):
    key = rows.tobytes()
    if key not in NL:
        tp = TerminalPower(rows); yy = y[rows]; x0 = fit_eq2(rows)
        scaled = nl_solve(tp, yy, x0, **SCALED); default = nl_solve(tp, yy, x0); best = min((scaled, default), key=lambda r: r.cost)
        for _ in range(N_STARTS):
            s = x0.copy(); s[1:NG + 1] *= np.exp(rng.normal(0.0, 0.5, NG)); s[NG + 1] = rng.uniform(0.0, 1.0)
            r = nl_solve(tp, yy, s, **SCALED)
            if r.cost < best.cost: best = r
        NL[key] = dict(scaled=scaled.x, default=default.x, best=best.x)
    return NL[key]
def predict_terminal(th, rows): return TerminalPower(rows).predict(th)

TERMINAL = "Braking split by the sign of the terminal power"
VARIANTS = [
    ("Proposed, Eq. (2)", "bounded linear least squares", NG + 2, fit_eq2, predict_eq2),
    ("Braking coefficient fixed at one", "bounded linear least squares", NG + 1) + linear_variant(KW_ONE),
    (TERMINAL, "non-linear least squares, one solve started from the fit of Eq. (2), parameters scaled by the Jacobian", NG + 2, lambda rows: nl_fit(rows)["scaled"], predict_terminal),
    (TERMINAL + ", solver defaults", "non-linear least squares, one solve started from the fit of Eq. (2), default settings of scipy.optimize.least_squares", NG + 2, lambda rows: nl_fit(rows)["default"], predict_terminal),
    (TERMINAL + ", check for local minima", "non-linear least squares, lowest sum of squares of the two solves above and %d further starts" % N_STARTS, NG + 2, lambda rows: nl_fit(rows)["best"], predict_terminal),
]

# ================================================================== the four hold-out splits of Section 2.9 (as in 17_finalize_v2.py, part 2)
PAR = ["P0_W"] + [f"b_{gn}" for gn in GROUPS] + ["braking_or_return_coefficient"]
TABLE_S4 = ["N7520_14", "N7520_22", "waist_pitch"]                                      # the three coefficient columns of Table S4 come first in the result file
def seg_abs_err(pred, rows): return pd.Series(pred - y[rows]).groupby(segid[rows]).mean().abs()
def evaluate(label, method, npar, fit, predict):
    fits = []
    def one_fit(split, held_out, train, test=None):
        th = fit(train); r = predict(th, train) - y[train]; p = None
        rec = dict(variant=label, split=split, held_out=held_out, rows_in_fit=len(train), sum_of_squares=float(r @ r), in_sample_rmse_W=float(np.sqrt(np.mean(r ** 2))), **dict(zip(PAR, th)))
        if test is not None:
            p = predict(th, test); e = seg_abs_err(p, test); rec.update(test_segments=len(e), test_mae_W=e.mean(), test_max_W=e.max())
        fits.append(rec); return th, p
    th_all, _ = one_fit("all data", "none", ALL)
    out = dict(variant=label, fit=method, fitted_parameters=npar, rows=len(y), segments=len(set(segid)), sessions=len(set(boots)))
    for name, groups in (("session", boots), ("action_class", acts)):
        pred = np.zeros(len(y)); coefs = []
        for b in sorted(pd.unique(groups)):
            te = groups == b; th, pred[te] = one_fit("held-out " + name.replace("_", " "), "session %d" % (b + 1) if name == "session" else b, ALL[~te], ALL[te]); coefs.append(th[NG + 1])
        e = seg_abs_err(pred, ALL); out[name + "_mae_W"] = e.mean(); out[name + "_max_W"] = e.max()
        if name == "session": cmin, cmax = min(coefs), max(coefs)
    for name, te, word in (("no_gestures_to_gestures", gest, "arm gestures"), ("no_locomotion_to_locomotion", loco, "locomotion")):
        _, p = one_fit(name.replace("_", " "), word, ALL[~te], ALL[te]); e = seg_abs_err(p, ALL[te]); out[name + "_mae_W"] = e.mean(); out[name + "_max_W"] = e.max()
    out["in_sample_rmse_W"] = fits[0]["in_sample_rmse_W"]
    out["braking_or_return_coefficient"] = th_all[NG + 1]; out["coefficient_min_over_session_folds"] = cmin; out["coefficient_max_over_session_folds"] = cmax
    out["P0_W"] = th_all[0]
    for gn in TABLE_S4 + [gn for gn in GROUPS if gn not in TABLE_S4]: out[f"b_{gn}"] = th_all[1 + GROUPS.index(gn)]
    return out, fits

rows, fits = [], []
for v in VARIANTS:
    o, f = evaluate(*v); rows.append(o); fits += f
R = pd.DataFrame(rows); F = pd.DataFrame(fits)
R.round(6).to_csv(os.path.join(HERE, "braking_variants.csv"), index=False, encoding="utf-8-sig")
F.round(6).to_csv(os.path.join(HERE, "braking_variants_fits.csv"), index=False, encoding="utf-8-sig")

# ================================================================== summary
print("\n== variants of the braking term (Supplementary Table S4, Note S2): error of the segment-mean power on held-out data (W), mean absolute error / largest error ==")
SPLITS = ["session", "action_class", "no_gestures_to_gestures", "no_locomotion_to_locomotion"]
for r in R.itertuples():
    print(r.variant + "  [" + r.fit + "]")
    print("    " + ";  ".join("%s %.2f / %.1f" % (s.replace("_", " "), getattr(r, s + "_mae_W"), getattr(r, s + "_max_W")) for s in SPLITS))
    print("    b N7520-14.3 %.4f, b N7520-22.5 %.4f, b waist pitch %.4f (W N^-2 m^-2), P0 %.2f W; in-sample RMS error %.2f W" % (r.b_N7520_14, r.b_N7520_22, r.b_waist_pitch, r.P0_W, r.in_sample_rmse_W))
    print("    braking / return coefficient %.2f on all data, %.2f to %.2f over the %d fits that leave out one session" % (r.braking_or_return_coefficient, r.coefficient_min_over_session_folds, r.coefficient_max_over_session_folds, r.sessions))
a, b, c = (F[F.variant == v[0]].reset_index(drop=True) for v in VARIANTS[2:])
D = pd.DataFrame({"split": a.split, "held_out": a.held_out, "rmse_3a": a.in_sample_rmse_W, "rmse_3b": b.in_sample_rmse_W, "rmse_3c": c.in_sample_rmse_W, "b_N7520_14_3a": a.b_N7520_14, "b_N7520_14_3b": b.b_N7520_14, "b_N7520_14_3c": c.b_N7520_14,
                  "test_mae_3a": a.test_mae_W, "test_mae_3b": b.test_mae_W, "test_mae_3c": c.test_mae_W, "test_max_3a": a.test_max_W, "test_max_3b": b.test_max_W, "test_max_3c": c.test_max_W})
lower = (c.sum_of_squares < a.sum_of_squares * (1 - 1e-6)).values
print("\nlocal minima of the form split by the terminal power (3a scaled solve, 3b solver defaults, 3c lowest sum of squares of all starts):")
print("in %d of %d fits a start of 3c reaches a sum of squares lower than that of 3a by more than 1e-6 of its value:" % (int(lower.sum()), len(a)))
if lower.any(): print(D[lower].round(4).to_string(index=False))
moved = (((a.test_mae_W - b.test_mae_W).abs() > 0.005) | ((a.test_max_W - b.test_max_W).abs() > 0.005)).values
print("in %d of %d fits the hold-out errors of 3a and 3b differ by more than 0.005 W:" % (int(moved.sum()), len(a)))
if moved.any(): print(D[moved].round(4).to_string(index=False))
print("\nwrote braking_variants.csv (%d rows) and braking_variants_fits.csv (%d rows) into %s" % (len(R), len(F), os.path.basename(HERE)))
