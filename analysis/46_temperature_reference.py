"""Reference temperature of the temperature factor k_j of Eq. (2) and of the copper-loss coefficients (Sections 2.6, 3.1 and 3.5). Existing data only.

The proposed model scales the copper loss of joint j with k_j = 1 + a (T_j - T_j,0), where T_j,0 is the reported motor temperature at the start of the segment and a is the
coefficient g1power.ALPHA_CU. A temperature coefficient of copper belongs to the temperature it refers to: the resistance of copper is proportional to 234.5 degC + T, so the
coefficient per kelvin is 1 / (234.5 + T_ref), which is 0.00393 per K referred to 20 degC and less referred to a warmer start. This script computes what follows from that.

A  Drift of measured minus modelled power during a static hold (W per 10 s) against the coefficient of the temperature factor, as in 18_innovation_checks.py (F4) and
   Figure 6a, on a grid from 0 to 0.012 per K in steps of 0.0001 per K. Two forms of the factor are evaluated on the same grid:
     linear factor     k = 1 + a (T - T0)                            a refers to the temperature at the start of the segment (the form of the proposed model)
     resistance law    k = (1 + a (T - 20)) / (1 + a (T0 - 20))      a refers to 20 degC; a = 1 / (234.5 + 20) gives k = (234.5 + T) / (234.5 + T0)
   For each form: the drift of the reject holds, of the holds of the other gestures, of all holds, and of the cooler and the warmer half of the reject holds (split at the
   median arm temperature at the start of the segment, as in 24_revision_analyses.py, part 5); the coefficient at which each of these drifts is zero; and 95% intervals of
   that coefficient.                                                                    -> temperature_reference_drift_curve.csv, temperature_reference_zero_drift.csv
B  The proposed model with the factor replaced by the resistance law of copper referred to the start temperature, k = (234.5 + T) / (234.5 + T0): drift inside the holds,
   error of the segment mean on the four hold-out splits of Table 6, and every coefficient next to that of the proposed fit, both with the two intervals of Table 3
   (300 resamples of the segments as in 17_finalize_v2.py, 500 resamples of the sessions as in 24_revision_analyses.py). The other rows of the first table are for comparison:
   no factor; the proposed factor; the law with g1power.ALPHA_CU taken as the value at 20 degC; the linear factor with the coefficient that the law gives at the mean
   start temperature of the arm motors in the reject holds; and the linear factor and the law referred to a fixed 45 degC instead of the start of the segment (the "level"
   rows of 18_innovation_checks.py, F4).                                                -> temperature_reference_factor_variants.csv, temperature_reference_coefficients.csv
C  Per coefficient group, for the arm motors and the ankle motors taken together and for all motors: lowest, mean and highest reported temperature at the start of a
   segment; the mean of the reported temperature and of the start temperature weighted with the squared torque; the coefficient per kelvin that the resistance law
   gives at these start temperatures, and by how much the coefficient of the proposed model exceeds it.          -> temperature_reference_group_temperatures.csv
D  Size of the effect of the absolute temperature, which the model leaves out: change of the copper loss of each group, in per cent and in watts, if its motors are 30 K
   away from the squared-torque-weighted mean temperature of the data, by the resistance law. And the ratios of the pitch and roll coefficients of the two parallel
   mechanisms to the arm coefficient (Section 3.1), as fitted and scaled to a common temperature with the same law.
                                                                                        -> temperature_reference_level_effect.csv, temperature_reference_parallel_ratios.csv
   One row per hold, with its drift without factor, with the proposed factor and with the resistance law, and its own zero-drift coefficients:
                                                                                        -> temperature_reference_holds.csv

Result files (written next to this script; UTF-8 without byte-order mark, LF line ends): the eight files named above.
Scripts that must have run before: analysis/01_load.py, then analysis/03_sessions_offsets.py (they write the caches analysis/frames.pkl and analysis/boot.pkl). Nothing else
is needed. Five result files of the package are read for printed comparisons only, where they exist: analysis/f4_temperature_coefficient.csv (18_innovation_checks.py F4),
analysis/v2_coef_table.csv (17_finalize_v2.py), analysis/rev_coef_session_bootstrap.csv (24_revision_analyses.py), analysis/rev2_excitation.csv (26_review2_checks.py) and
analysis/paper_fig7_stance_summary.csv (20_paper_figures.py). No number of these files and no number of the article enters a computation.
Usage, from the package folder: python analysis/46_temperature_reference.py .          (about a minute and a half)

Conventions taken from the existing scripts
  - Rows of the fit: g1power.bms_align (Eq. (3)), frames in the damping state left out; bounds of Section 2.8. The sensor response is applied to the further regressors
    of this script with the same weights at the same rows (checked against bms_align for the regressors of the proposed model).
  - Drift inside a hold: for every hold (frames flagged arm_holding) with at least 12 BMS readings, the least-squares slope of measured minus model against time, times 10;
    model prediction with the session of the hold withheld; mean over the holds of a set (18_innovation_checks.py F4, 24_revision_analyses.py part 5).
  - Hold-out splits: held-out session, held-out action class, no gestures -> gestures, no locomotion -> locomotion, as in 37_fit_model_variants.py and 42_structure_variants.py;
    error of the segment mean, mean absolute and largest. Session bias: mean error of the rows of a withheld session (g1power.summarize).
  - Start temperature T0: mean of the first 15 frames of the segment for each motor (g1power.features).
  - Mean copper loss of a group: coefficient of the proposed model times the sum of the squared torques, without the factor, over all frames outside the damping state
    (26_review2_checks.py part G, Supplementary Table S5). Standing phases and the two stances: 20_paper_figures.py (Figure 7): frames with sum |dq| < 0.5 rad/s and
    arm copper loss < 3 W, segments of robot B with at least 20 such frames, deep stance if the mean ankle pitch angle is below -0.2 rad.

Choices made here (alternatives are stored where they could matter)
  1. Zero-drift coefficient: where the mean drift of the set changes sign on the grid, by linear interpolation between the two grid points.
  2. Intervals of the zero-drift coefficient and of the drift, 2.5th and 97.5th percentile:
     - holds resampled: the holds of the set drawn with replacement, 300 times, generator seeded with 1 (number and seed of the segment resampling of 17_finalize_v2.py),
       started anew for every set so that both forms of the factor see the same draws;
     - sessions resampled: the nine sessions drawn with replacement, 500 times, generator seeded with 7 and drawn as in 24_revision_analyses.py (part 2), so that these are
       the 500 resamples behind the session intervals of Table 3; every drawn session brings its holds. Because only some sessions contain holds, the percentiles over all
       possible resamples of the nine sessions, weighted with their probabilities, are written as well; they need no seed.
     In both, the predictions are those of the fits on the recorded data (session withheld); only the holds are resampled. Resamples in which the set has no hold or the
     drift does not change sign on the grid are counted and left out.
     - alternative, linear factor only (columns "..._model_refitted"): the whole procedure repeated on every resample. The 111 segments are drawn 300 times (seed 1, the
       resamples of 17_finalize_v2.py) and the nine sessions 500 times (seed 7, as above); in each resample the model is fitted again with the session of each hold withheld,
       at every twentieth point of the grid (steps of 0.002 per K), and the zero crossing is interpolated. This adds the uncertainty of the coefficients to that of the holds.
  3. Resistance law: 234.5 degC is the textbook constant of annealed copper; it corresponds to 0.003929 per K at 20 degC. The row "resistance law with the coefficient of
     the proposed model taken at 20 degC" of part B uses g1power.ALPHA_CU at 20 degC instead, that is the constant 1 / ALPHA_CU - 20 degC in place of 234.5 degC.
  4. Temperature of a group. A joint of a serial group has one motor and one reported temperature. For the four joint types of the parallel mechanisms (ankle pitch and
     roll, waist roll and pitch) the two reported temperatures of a pair belong to its two motors, and by the relations of Section 2.4 each joint-space term
     b tau^2 is dissipated half in each motor; the temperature assigned to such a term is therefore the mean of the two motors of the pair, and the start temperatures
     of these groups are listed over both motors. The alternative, the channel reported under the index of the joint itself (the one that Eq. (2) uses), is stored in the
     columns "..._own_index_channel" and in separate rows of the ratio table.
  5. Weighting with the squared torque: sum of tau_j^2 T_j over the joints of the group and the rows of the fit, both passed through the sensor response, divided by the
     same sum of tau_j^2. Where joints of several coefficient groups are taken together (arm motors, ankle motors, waist roll and pitch motors, all motors) each squared
     torque is multiplied by the coefficient of its group, so that the weight is the modelled copper loss. The mean over all frames outside the damping state, the
     frames of Supplementary Table S5, is stored next to it.
  6. Reference temperature of a coefficient set: the coefficients fitted with the factor (proposed model, resistance law) belong to the start temperatures, so their
     reference is the squared-torque-weighted mean of T0; the coefficients fitted without the factor belong to the temperatures of the data, so their reference is the
     squared-torque-weighted mean of T. Ratios at a common temperature: b_joint / b_arm times (234.5 + reference of the arm group) / (234.5 + reference of the joint
     group); the common temperature itself drops out. With the relations of Section 2.4, alpha = sqrt(b / (2 b_arm)) and the joint torque per unit of summed motor torque
     is 1 / (2 alpha). Intervals of the ratios: the 500 session resamples of choice 2 with the model fitted again on each; the reference temperatures are those of the resample.
  7. Change of the copper loss for 30 K: 30 / (234.5 + reference temperature), with the squared-torque-weighted mean temperature of the group as reference; the same with
     the plain mean of the start temperatures as reference is stored next to it. In watts it is given for the mean loss of the group, for the segment with the largest
     mean loss of the group, and for the standing phases in the shallow and in the deep stance. How far the start temperatures and the temperatures of the data lie
     from the reference is written in the same table, so that the 30 K can be compared with the range of the data.
No random number is used outside the two seeded generators; two runs give identical files."""
import sys, os, itertools
from math import lgamma, log
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 300)
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})          # bounds of Section 2.8: driving coefficient fixed at one, braking coefficient at most one, copper terms non-negative
T_INF_CU = 234.5                                                     # degC; the resistance of annealed copper is proportional to T_INF_CU + T (textbook constant)
T_NOMINAL = 20.0                                                     # degC; temperature to which a quoted temperature coefficient of copper refers
ALPHA_20 = 1.0 / (T_INF_CU + T_NOMINAL)                              # coefficient of this law at 20 degC, per K
T_LEVEL = 45.0                                                       # degC; fixed reference of the "level" variants, as in 18_innovation_checks.py (F4)
DELTA_T = 30.0                                                       # K; departure from the mean temperature of the data for which part D gives the change of the copper loss
GRID = np.arange(121) / 10000.0                                      # coefficients of part A, per K
COARSE = GRID[::20]                                                  # coefficients at which the model is refitted in the resamples of the alternative (choice 2)
N_SEG, SEED_SEG = 300, 1                                             # resampling of segments and of holds: number and seed of 17_finalize_v2.py
N_SES, SEED_SES = 500, 7                                             # resampling of sessions: number and seed of 24_revision_analyses.py (part 2)
MIN_READINGS = 12                                                    # BMS readings a hold must have (18_innovation_checks.py F4)
QUIET_SPEED, ARMS_DOWN_W, MIN_STANDING_FRAMES, DEEP_ANKLE_RAD = 0.5, 3.0, 20, -0.2      # standing phases and stances as in 20_paper_figures.py (Figure 7)
Q = [0.025, 0.975]
LABEL = {"const": "P0 (W)", "N7520_14": "N7520-14.3", "N7520_22": "N7520-22.5", "ankle_pitch": "ankle pitch", "ankle_roll": "ankle roll", "waist_roll": "waist roll",
         "waist_pitch": "waist pitch", "N5020_arm": "N5020 arm", "W4010": "W4010", "mech_neg": "eta"}

def law_coefficient(temp): return 1.0 / (T_INF_CU + np.asarray(temp, float))          # temperature coefficient of copper referred to the temperature temp, per K
def save(table, name):
    table.to_csv(os.path.join(HERE, name), index=False, encoding="utf-8", lineterminator="\n", float_format="%.6g"); return name
def existing(*path):
    p = os.path.join(ROOT, *path); return pd.read_csv(p) if os.path.exists(p) else None

# ================================================================== data, regressors and rows of the fit
df = g.load(ROOT); tau, dq, T = g.arrays(df); t2 = tau ** 2
segv = df.segid.values; segi = df.groupby("segid", sort=False).cumcount().values; nd = (df.fsm != 1).values
T0 = pd.DataFrame(np.where((segi < 15)[:, None], T, np.nan)).groupby(segv).transform("mean").values       # temperature at the start of the segment (Section 2.6), as in g.features
TYPE = [n.replace("left_", "").replace("right_", "") for n in g.JN]; GROUPS = list(g.ACT_GROUPS)
JOF = {gn: [j for j, t in enumerate(TYPE) if t in g.ACT_GROUPS[gn]] for gn in GROUPS}                      # joints of every coefficient group
GRP_OF_JOINT = [next(gn for gn in GROUPS if t in g.ACT_GROUPS[gn]) for t in TYPE]
def group_sums(V): return np.column_stack([V[:, JOF[gn]].sum(axis=1) for gn in GROUPS])                    # per-joint values summed over the joints of each coefficient group

X0 = g.features(df, {**g.V2_SPEC, "alpha": 0.0}); X0.insert(0, "const", 1.0); X0 = g.tie_types(X0)        # regressors without the temperature factor
XP = g.features(df, g.V2_SPEC); XP.insert(0, "const", 1.0); XP = g.tie_types(XP)                           # regressors of the proposed model
BASE = list(X0.columns); CUC = ["cu_" + gn for gn in GROUPS]; ICU = [BASE.index(c) for c in CUC]; PAR = [c for c in BASE if c != "mech_pos"]
meta_all, Xcat = g.bms_align(df, pd.concat([X0, XP.add_suffix("@P")], axis=1)); keep = (meta_all.fsm != 1).values
meta = meta_all[keep]; POS = meta.index.values                                                             # rows of the fit and their frame numbers
A0 = Xcat[BASE].values[keep]; AP = Xcat[[c + "@P" for c in BASE]].values[keep]
def align(V): return sum(w * V[POS - lag] for lag, w in enumerate(g.BMS_FIR))                               # sensor response of Eq. (3) at the rows of the fit
assert np.allclose(align(X0.values), A0, rtol=1e-9, atol=1e-9) and np.allclose(align(XP.values), AP, rtol=1e-9, atol=1e-9)
y = meta.P_bms.values; segid = meta.segid.values; boots = meta.boot.values; acts = meta.action.values; tt = meta.t.values
gest = ~meta.action.isin(g.LOCO + ["stand still", "squat"]).values; loco = meta.action.isin(g.LOCO).values
CU0 = A0[:, ICU]; CUD = align(group_sums(t2 * (T - T0)))                                                   # linear factor: copper regressors = CU0 + a * CUD
assert np.allclose(CU0 + g.ALPHA_CU * CUD, AP[:, ICU], rtol=1e-9, atol=1e-9)
def design(cu):
    V = A0.copy(); V[:, ICU] = cu; return pd.DataFrame(V, columns=BASE, index=meta.index)
def cu_linear(a, ref=None): return CU0 + a * (CUD if ref is None else align(group_sums(t2 * (T - ref))))
def cu_law(a, ref=None):
    r = T0 if ref is None else ref; return align(group_sums(t2 * (1.0 + a * (T - T_NOMINAL)) / (1.0 + a * (r - T_NOMINAL))))
def loso(X): return g.lobo_cv(meta, X, y, boots, **KW)[0]                                                  # prediction of every row with its session withheld
def seg_abs(res, segments):
    e = pd.Series(res).groupby(segments).mean().abs(); return float(e.mean()), float(e.max())
sess = np.array(sorted(set(boots))); rows_of_ses = {b: np.where(boots == b)[0] for b in sess}
segs = np.array(sorted(set(segid))); rows_of_seg = {s: np.where(segid == s)[0] for s in segs}
print("rows of the fit: %d, segments %d, sessions %d" % (len(y), len(segs), len(sess)))

# ================================================================== holds and the resamples
arm_sp = np.abs(dq[:, g.ARM]).sum(1); after_mv = np.zeros(len(df), bool)
for _sid, _ii in df.groupby("segid", sort=False).indices.items():
    _mv = np.where(arm_sp[_ii] > 1.0)[0]
    if len(_mv): after_mv[_ii[_mv[0]:]] = True
hm = (df.arm_holding.fillna(False).astype(bool).values & (df.fsm != 1).values & after_mv)[POS]; hold_rows, W = [], []
for sid in pd.unique(segid[hm]):                                                                           # in order of time
    r = np.where(hm & (segid == sid))[0]
    if len(r) < MIN_READINGS: continue
    tc = tt[r] - tt[r].mean(); w = np.zeros(len(y)); w[r] = 10.0 * tc / (tc ** 2).sum(); W.append(w)       # least-squares slope of the rows of the hold against time, times 10 s
    hold_rows.append(dict(date=sid.split("|")[0], segment=sid.split("|")[1], session=int(boots[r[0]]) + 1, action=acts[r[0]], bms_readings_in_hold=len(r),
                          hold_duration_s=tt[r[-1]] - tt[r[0]], arm_start_temperature_C=T0[POS[r[0]]][g.ARM].mean(), segid=sid))
W = np.array(W); H = pd.DataFrame(hold_rows); NH = len(H); H_ses = H.session.values - 1
is_rej = (H.action == "reject").values; cooler = is_rej & (H.arm_start_temperature_C <= H.arm_start_temperature_C[is_rej].median()).values
SETS = {"reject": is_rej, "other gestures": ~is_rej, "all holds": np.ones(NH, bool), "reject (cooler half of the holds)": cooler, "reject (warmer half of the holds)": is_rej & ~cooler}
KEY = {"reject": "reject", "other gestures": "other_gestures", "all holds": "all_holds", "reject (cooler half of the holds)": "reject_cooler_half", "reject (warmer half of the holds)": "reject_warmer_half"}
H["half_of_the_reject_holds"] = np.where(cooler, "cooler", np.where(is_rej, "warmer", ""))
def hold_drift(p): return W @ (y - p)                                                                      # W per 10 s, one value per hold
def draws_of_holds(n):
    rng = np.random.default_rng(SEED_SEG); return np.array([rng.choice(n, n) for _ in range(N_SEG)])
HOLD_DRAWS = {name: draws_of_holds(int(m.sum())) for name, m in SETS.items()}
rng = np.random.default_rng(SEED_SES); SES_DRAWS = np.array([rng.choice(sess, len(sess)) for _ in range(N_SES)])      # as in 24_revision_analyses.py, part 2
SES_COUNTS = (SES_DRAWS[:, :, None] == sess).sum(axis=1)                                                  # how often each session is in each resample
SES_ROWS = [np.concatenate([rows_of_ses[b] for b in draw]) for draw in SES_DRAWS]                          # rows of the fit in each of these resamples
rng = np.random.default_rng(SEED_SEG); SEG_DRAWS = [rng.choice(segs, len(segs)) for _ in range(N_SEG)]     # the 300 resamples of the segments, as in 17_finalize_v2.py
SEG_ROWS = [np.concatenate([rows_of_seg[s] for s in draw]) for draw in SEG_DRAWS]
def all_resamples(k):
    """Every way of drawing k sessions out of k with replacement, as counts per session, with its probability (as in 40_error_trends.py)."""
    rows = []
    for bars in itertools.combinations(range(2 * k - 1), k - 1):
        b_ = (-1,) + bars + (2 * k - 1,); rows.append([b_[i + 1] - b_[i] - 1 for i in range(k)])
    logp = lgamma(k + 1) - np.array([sum(lgamma(c + 1) for c in r) for r in rows]) - k * log(k)
    return np.array(rows), np.exp(logp)
ALL_COUNTS, ALL_PROB = all_resamples(len(sess)); assert abs(ALL_PROB.sum() - 1.0) < 1e-9
def zero_crossing(C, grid):
    """Coefficient at which each row of C (drift on the grid) first changes sign, by linear interpolation; NaN where it does not."""
    C = np.atleast_2d(np.asarray(C, float)); a, b = C[:, :-1], C[:, 1:]
    with np.errstate(invalid="ignore"): ch = np.isfinite(a) & np.isfinite(b) & (a * b <= 0)
    has = ch.any(axis=1); i = ch.argmax(axis=1); r = np.arange(len(C)); a, b = C[r, i], C[r, i + 1]
    with np.errstate(divide="ignore", invalid="ignore"): z = grid[i] + (grid[i + 1] - grid[i]) * np.where(a != b, a / (a - b), 0.0)
    return np.where(has, z, np.nan)
def resampled_means(Dm, ses_of_hold, draws):
    """Mean over the holds of a set of the columns of Dm (one row per hold): holds resampled; sessions resampled (500 draws); every possible resample of the sessions."""
    S = np.array([Dm[ses_of_hold == b].sum(axis=0) for b in sess]); n = np.array([(ses_of_hold == b).sum() for b in sess], float)
    def by_sessions(C):
        den = C @ n; return np.where(den[:, None] > 0, (C @ S) / np.where(den > 0, den, 1.0)[:, None], np.nan)
    return Dm[draws].mean(axis=1), by_sessions(SES_COUNTS), by_sessions(ALL_COUNTS)
def percentiles_all(v):
    """2.5th and 97.5th percentile over all possible resamples of the sessions (smallest value at which the distribution function reaches the level; undefined resamples
       left out), and the probability of the undefined resamples."""
    ok = np.isfinite(v); o = np.argsort(v[ok]); cw = np.cumsum(ALL_PROB[ok][o]) / ALL_PROB[ok].sum()
    return [float(v[ok][o][min(np.searchsorted(cw, q), int(ok.sum()) - 1)]) for q in Q], float(ALL_PROB[~ok].sum())

# ================================================================== A. drift inside the holds against the coefficient of the factor
print("\n== A. Drift of measured minus model inside static holds against the coefficient of the temperature factor (session withheld) ==")
FAMILY = {"linear": ("linear factor: k = 1 + a (T - T0)", "start temperature of the segment", cu_linear),
          "law": ("resistance law: k = (1 + a (T - 20 degC)) / (1 + a (T0 - 20 degC))", "20 degC", cu_law)}
DRIFT = {f: np.zeros((NH, len(GRID))) for f in FAMILY}; ERR = {f: np.zeros((len(GRID), 2)) for f in FAMILY}
for f, (_, _, cu_of) in FAMILY.items():
    for i, a in enumerate(GRID):
        p = loso(design(cu_of(a))); DRIFT[f][:, i] = hold_drift(p); ERR[f][i] = seg_abs(p - y, segid)
curve_rows = []
for f, (form, refers, _) in FAMILY.items():
    for i, a in enumerate(GRID):
        r = dict(temperature_factor=form, coefficient_refers_to=refers, coefficient_per_K=a)
        for name, m in SETS.items(): r["drift_%s_W_per_10s" % KEY[name]] = DRIFT[f][m, i].mean()
        r.update(holds_reject=int(is_rej.sum()), holds_other_gestures=int((~is_rej).sum()), heldout_session_mean_abs_error_W=ERR[f][i, 0], heldout_session_largest_error_W=ERR[f][i, 1])
        curve_rows.append(r)
CURVE = pd.DataFrame(curve_rows); save(CURVE, "temperature_reference_drift_curve.csv")
show = CURVE[np.isclose(CURVE.coefficient_per_K * 1000, np.round(CURVE.coefficient_per_K * 1000)) | np.isclose(CURVE.coefficient_per_K, g.ALPHA_CU)]
for f, (form, refers, _) in FAMILY.items():
    print("  %s; a refers to the %s. Drift in W per 10 s:" % (form, refers) if f == "linear" else "  %s; a refers to %s. Drift in W per 10 s:" % (form, refers))
    print("     a (1/K)   reject (%d holds)   other gestures (%d)   all holds   reject cooler half   reject warmer half   held-out session error (W)" % (is_rej.sum(), (~is_rej).sum()))
    for r in show[show.temperature_factor == form].to_dict("records"):
        print("     %.4f    %+8.3f            %+8.3f             %+8.3f     %+8.3f             %+8.3f             %.3f" % tuple(
            [r["coefficient_per_K"]] + [r["drift_%s_W_per_10s" % KEY[n]] for n in SETS] + [r["heldout_session_mean_abs_error_W"]]))
f4 = existing("analysis", "f4_temperature_coefficient.csv")
if f4 is not None:
    x = f4[(f4.reference == "rise within segment") | (f4.alpha == 0)]; d = []
    for r in x.itertuples():
        i = int(np.argmin(np.abs(GRID - r.alpha)))
        if abs(GRID[i] - r.alpha) < 1e-9: d += [DRIFT["linear"][is_rej, i].mean() - r.reject_hold_slope_W_per_10s, DRIFT["linear"][~is_rej, i].mean() - r.other_hold_slope_W_per_10s, ERR["linear"][i, 0] - r.session_seg_mae]
    print("  check against f4_temperature_coefficient.csv (%d rows, four decimals): largest difference of a drift or of the held-out session error %.5f" % (len(x), np.abs(d).max()))

# alternative of choice 2: the model refitted in every resample (linear factor)
SET_M = np.array(list(SETS.values()), float); HOLD_SESSIONS = [b for b in sess if (H_ses == b).any()]
def refit_zero(rows, mult):
    """Zero-drift coefficient of every hold set in one resample. rows: rows of the fit in the resample; mult: how often each hold is in it. The session of each hold is withheld."""
    br, yr = boots[rows], y[rows]; curves = np.full((len(SETS), len(COARSE)), np.nan)
    for i, a in enumerate(COARSE):
        V = A0.copy(); V[:, ICU] = CU0 + a * CUD; Vr = V[rows]; d = np.zeros(NH); ok = np.zeros(NH, bool)
        for b in HOLD_SESSIONS:
            hb = H_ses == b; tr = br != b
            if not (mult[hb] > 0).any() or tr.sum() < len(BASE): continue
            c = g.fit_bounded(pd.DataFrame(Vr[tr], columns=BASE), yr[tr], **KW).values
            d[hb] = W[hb] @ (y - V @ c); ok[hb] = True
        w = SET_M * (mult * ok); den = w.sum(axis=1); curves[:, i] = np.where(den > 0, (w @ d) / np.where(den > 0, den, 1.0), np.nan)
    return zero_crossing(curves, COARSE)
Z_SEG = np.array([refit_zero(rows, H.segid.map(pd.Series(draw).value_counts()).fillna(0).values.astype(float)) for draw, rows in zip(SEG_DRAWS, SEG_ROWS)])
Z_SES = np.array([refit_zero(rows, SES_COUNTS[k][np.searchsorted(sess, H_ses)].astype(float)) for k, rows in enumerate(SES_ROWS)])

zero_rows = []
for f, (form, refers, _) in FAMILY.items():
    for k, (name, m) in enumerate(SETS.items()):
        D = DRIFT[f][m]; curve = D.mean(axis=0); z = float(zero_crossing(curve, GRID)[0]); i = min(max(int(np.searchsorted(GRID, z, side="right")) - 1, 0), len(GRID) - 2)
        bh, bs, ba = resampled_means(D, H_ses[m], HOLD_DRAWS[name]); zh, zs, za = zero_crossing(bh, GRID), zero_crossing(bs, GRID), zero_crossing(ba, GRID)
        (lo_a, hi_a), p_undef = percentiles_all(za); Tm = H.arm_start_temperature_C[m].mean()
        copper = ALPHA_20 if f == "law" else float(law_coefficient(Tm))
        r = {"temperature_factor": form, "coefficient_refers_to": refers, "hold_set": name, "holds": int(m.sum()), "sessions_with_holds": int(len(set(H_ses[m]))),
             "mean_arm_start_temperature_C": Tm, "drift_without_factor_W_per_10s": curve[0], "zero_drift_coefficient_per_K": z,
             "drift_change_W_per_10s_per_0.001_per_K": (curve[i + 1] - curve[i]) / (GRID[i + 1] - GRID[i]) * 0.001,
             "lo_holds_resampled": np.nanquantile(zh, Q[0]), "hi_holds_resampled": np.nanquantile(zh, Q[1]), "undefined_resamples_of_holds": int(np.isnan(zh).sum()),
             "lo_sessions_resampled": np.nanquantile(zs, Q[0]), "hi_sessions_resampled": np.nanquantile(zs, Q[1]), "undefined_resamples_of_sessions": int(np.isnan(zs).sum()),
             "lo_sessions_all_possible_resamples": lo_a, "hi_sessions_all_possible_resamples": hi_a, "probability_undefined_all_possible_resamples": p_undef,
             "copper_coefficient_in_this_form_per_K": copper, "copper_coefficient_refers_to": "20 degC" if f == "law" else "mean arm start temperature of the hold set",
             "zero_drift_coefficient_over_copper": z / copper}
        for key in ("holds_resampled", "sessions_resampled", "sessions_all_possible_resamples"): r["copper_inside_interval_" + key] = int(r["lo_" + key] <= copper <= r["hi_" + key])
        if f == "linear":
            r.update({"lo_segments_resampled_model_refitted": np.nanquantile(Z_SEG[:, k], Q[0]), "hi_segments_resampled_model_refitted": np.nanquantile(Z_SEG[:, k], Q[1]),
                      "undefined_resamples_of_segments_model_refitted": int(np.isnan(Z_SEG[:, k]).sum()),
                      "lo_sessions_resampled_model_refitted": np.nanquantile(Z_SES[:, k], Q[0]), "hi_sessions_resampled_model_refitted": np.nanquantile(Z_SES[:, k], Q[1]),
                      "undefined_resamples_of_sessions_model_refitted": int(np.isnan(Z_SES[:, k]).sum())})
        zero_rows.append(r)
    H["zero_drift_coefficient_per_K_" + ("linear_factor" if f == "linear" else "resistance_law_at_20degC")] = zero_crossing(DRIFT[f], GRID)       # of each hold taken alone
ZERO = pd.DataFrame(zero_rows); save(ZERO, "temperature_reference_zero_drift.csv")
print("\n  Coefficient at which the drift is zero (1/K), with 95%% intervals; copper: %.6f per K at 20 degC, 1 / (%.1f + T) at the temperature T" % (ALPHA_20, T_INF_CU))
for r in ZERO.to_dict("records"):
    print("  %s | %s (%d holds, %d sessions, arm start %.1f degC): zero at %.5f; holds resampled %.5f to %.5f; sessions resampled %.5f to %.5f (all possible resamples %.5f to %.5f)" % (
        r["temperature_factor"].split(":")[0], r["hold_set"], r["holds"], r["sessions_with_holds"], r["mean_arm_start_temperature_C"], r["zero_drift_coefficient_per_K"], r["lo_holds_resampled"],
        r["hi_holds_resampled"], r["lo_sessions_resampled"], r["hi_sessions_resampled"], r["lo_sessions_all_possible_resamples"], r["hi_sessions_all_possible_resamples"]))
    print("       copper in this form %.5f (zero-drift value is %.2f times copper; inside the intervals: holds %d, sessions %d, all possible resamples %d); drift changes by %+.3f W per 10 s per 0.001/K; undefined resamples %d / %d" % (
        r["copper_coefficient_in_this_form_per_K"], r["zero_drift_coefficient_over_copper"], r["copper_inside_interval_holds_resampled"], r["copper_inside_interval_sessions_resampled"],
        r["copper_inside_interval_sessions_all_possible_resamples"], r["drift_change_W_per_10s_per_0.001_per_K"], r["undefined_resamples_of_holds"], r["undefined_resamples_of_sessions"]))
    if not pd.isna(r.get("lo_segments_resampled_model_refitted", np.nan)):
        print("       model refitted in every resample: segments resampled %.5f to %.5f; sessions resampled %.5f to %.5f; undefined resamples %d / %d" % (
            r["lo_segments_resampled_model_refitted"], r["hi_segments_resampled_model_refitted"], r["lo_sessions_resampled_model_refitted"], r["hi_sessions_resampled_model_refitted"],
            r["undefined_resamples_of_segments_model_refitted"], r["undefined_resamples_of_sessions_model_refitted"]))

# ================================================================== B. the factor as the resistance law of copper referred to the start temperature
print("\n== B. Temperature factor as the resistance law of copper referred to the start temperature, k = (%.1f + T) / (%.1f + T0), against the proposed factor ==" % (T_INF_CU, T_INF_CU))
T_REJ = H.arm_start_temperature_C[is_rej].mean(); A_REJ = float(law_coefficient(T_REJ)); LEVEL = np.full_like(T, T_LEVEL)
VARIANTS = [("no temperature factor", "no_factor", "k = 1", np.nan, "", CU0),
            ("proposed model", "proposed_factor", "k = 1 + a (T - T0)", g.ALPHA_CU, "start temperature of the segment", cu_linear(g.ALPHA_CU)),
            ("resistance law of copper referred to the start temperature", "resistance_law", "k = (%.1f + T) / (%.1f + T0)" % (T_INF_CU, T_INF_CU), ALPHA_20, "20 degC", cu_law(ALPHA_20)),
            ("resistance law with the coefficient of the proposed model taken at 20 degC", "", "k = (1 + a (T - 20)) / (1 + a (T0 - 20))", g.ALPHA_CU, "20 degC", cu_law(g.ALPHA_CU)),
            ("linear factor with the coefficient of the law at the mean arm start temperature of the reject holds", "", "k = 1 + a (T - T0)", A_REJ, "start temperature of the segment", cu_linear(A_REJ)),
            ("linear in the temperature above a fixed %.0f degC" % T_LEVEL, "", "k = 1 + a (T - %.0f)" % T_LEVEL, g.ALPHA_CU, "%.0f degC" % T_LEVEL, cu_linear(g.ALPHA_CU, LEVEL)),
            ("resistance law of copper referred to a fixed %.0f degC" % T_LEVEL, "", "k = (%.1f + T) / (%.1f + %.0f)" % (T_INF_CU, T_INF_CU, T_LEVEL), ALPHA_20, "20 degC", cu_law(ALPHA_20, LEVEL))]
var_rows, COEF, DESIGN = [], {}, {}
for name, hold_key, formula, a, refers, cu in VARIANTS:
    X = design(cu); DESIGN[name] = X; p = loso(X); d = hold_drift(p); bias = pd.Series(p - y).groupby(boots).mean()
    r = {"variant": name, "factor": formula, "coefficient_a_per_K": a, "coefficient_refers_to": refers}
    for sname, m in SETS.items(): r["drift_%s_W_per_10s" % KEY[sname]] = d[m].mean()
    for sname in ("reject", "other gestures"):
        m = SETS[sname]; bh, bs, ba = resampled_means(d[m][:, None], H_ses[m], HOLD_DRAWS[sname]); (lo_a, hi_a), _ = percentiles_all(ba[:, 0]); k_ = "drift_" + KEY[sname]
        r.update({k_ + "_sd_between_holds": d[m].std(ddof=1), k_ + "_lo_holds_resampled": np.quantile(bh[:, 0], Q[0]), k_ + "_hi_holds_resampled": np.quantile(bh[:, 0], Q[1]),
                  k_ + "_lo_sessions_resampled": np.nanquantile(bs[:, 0], Q[0]), k_ + "_hi_sessions_resampled": np.nanquantile(bs[:, 0], Q[1]),
                  k_ + "_lo_sessions_all_possible_resamples": lo_a, k_ + "_hi_sessions_all_possible_resamples": hi_a})
    r["heldout_session_mean_abs_error_W"], r["heldout_session_largest_error_W"] = seg_abs(p - y, segid)
    pa, _ = g.lobo_cv(meta, X, y, acts, **KW); r["heldout_action_class_mean_abs_error_W"], r["heldout_action_class_largest_error_W"] = seg_abs(pa - y, segid)
    for key, te in (("no_gestures_to_gestures", gest), ("no_locomotion_to_locomotion", loco)):
        c = g.fit_bounded(X[~te], y[~te], **KW); r[key + "_mean_abs_error_W"], r[key + "_largest_error_W"] = seg_abs((X.values @ c.values - y)[te], segid[te])
    r["heldout_session_bias_lowest_W"], r["heldout_session_bias_highest_W"] = bias.min(), bias.max()
    var_rows.append(r); COEF[name] = g.fit_bounded(X, y, **KW)
    if hold_key: H["drift_%s_W_per_10s" % hold_key] = d
VAR = pd.DataFrame(var_rows); save(VAR, "temperature_reference_factor_variants.csv")
N0, NP, NL, NL2 = [v[0] for v in VARIANTS[:4]]
for r in VAR.to_dict("records"):
    print("  %s: %s%s" % (r["variant"], r["factor"], "" if pd.isna(r["coefficient_a_per_K"]) else ", a = %.6f per K referred to %s" % (r["coefficient_a_per_K"], r["coefficient_refers_to"])))
    print("       drift (W per 10 s): reject %+.3f (holds resampled %+.2f to %+.2f; sessions %+.2f to %+.2f; sd between holds %.2f), other gestures %+.3f (%+.2f to %+.2f; %+.2f to %+.2f; sd %.2f), all holds %+.3f" % (
        r["drift_reject_W_per_10s"], r["drift_reject_lo_holds_resampled"], r["drift_reject_hi_holds_resampled"], r["drift_reject_lo_sessions_resampled"], r["drift_reject_hi_sessions_resampled"],
        r["drift_reject_sd_between_holds"], r["drift_other_gestures_W_per_10s"], r["drift_other_gestures_lo_holds_resampled"], r["drift_other_gestures_hi_holds_resampled"],
        r["drift_other_gestures_lo_sessions_resampled"], r["drift_other_gestures_hi_sessions_resampled"], r["drift_other_gestures_sd_between_holds"], r["drift_all_holds_W_per_10s"]))
    print("       reject, cooler half %+.3f, warmer half %+.3f W per 10 s" % (r["drift_reject_cooler_half_W_per_10s"], r["drift_reject_warmer_half_W_per_10s"]))
    print("       segment-mean error, mean / largest (W): held-out session %.3f / %.2f, held-out action class %.3f / %.2f, no gestures -> gestures %.2f / %.1f, no locomotion -> locomotion %.2f / %.1f; session bias %+.2f to %+.2f W" % (
        r["heldout_session_mean_abs_error_W"], r["heldout_session_largest_error_W"], r["heldout_action_class_mean_abs_error_W"], r["heldout_action_class_largest_error_W"],
        r["no_gestures_to_gestures_mean_abs_error_W"], r["no_gestures_to_gestures_largest_error_W"], r["no_locomotion_to_locomotion_mean_abs_error_W"], r["no_locomotion_to_locomotion_largest_error_W"],
        r["heldout_session_bias_lowest_W"], r["heldout_session_bias_highest_W"]))
print("  mean arm start temperature of the reject holds: %.2f degC; coefficient of the law at this temperature: %.6f per K" % (T_REJ, A_REJ))

# coefficients, with the intervals of Table 3: model fitted again on the 300 resamples of the segments and on the 500 resamples of the sessions (the latter also used in part D)
BOOT = {name: pd.DataFrame([g.fit_bounded(DESIGN[name].iloc[rows], y[rows], **KW) for rows in SES_ROWS]) for name in (N0, NP, NL)}
BOOT_SEG = {name: pd.DataFrame([g.fit_bounded(DESIGN[name].iloc[rows], y[rows], **KW) for rows in SEG_ROWS]) for name in (NP, NL)}
CO = pd.DataFrame({"parameter": PAR, "label": ["b, " + LABEL[c[3:]] if c.startswith("cu_") else LABEL[c] for c in PAR]})
CO["proposed_model"] = COEF[NP][PAR].values; CO["resistance_law_referred_to_start_temperature"] = COEF[NL][PAR].values
CO["change_law_against_proposed_percent"] = 100 * (CO.resistance_law_referred_to_start_temperature / CO.proposed_model - 1)
CO["resistance_law_with_coefficient_of_proposed_model_at_20degC"] = COEF[NL2][PAR].values
CO["change_that_law_against_proposed_percent"] = 100 * (CO.resistance_law_with_coefficient_of_proposed_model_at_20degC / CO.proposed_model - 1)
CO["no_temperature_factor"] = COEF[N0][PAR].values; CO["change_no_factor_against_proposed_percent"] = 100 * (CO.no_temperature_factor / CO.proposed_model - 1)
for key, name in (("proposed_model", NP), ("resistance_law", NL)):
    CO[key + "_lo_segments_resampled"] = BOOT_SEG[name][PAR].quantile(Q[0]).values; CO[key + "_hi_segments_resampled"] = BOOT_SEG[name][PAR].quantile(Q[1]).values
    CO[key + "_lo_sessions_resampled"] = BOOT[name][PAR].quantile(Q[0]).values; CO[key + "_hi_sessions_resampled"] = BOOT[name][PAR].quantile(Q[1]).values
for kind in ("segments", "sessions"):
    CO["law_inside_%s_interval_of_proposed" % kind[:-1]] = ((CO.resistance_law_referred_to_start_temperature >= CO["proposed_model_lo_%s_resampled" % kind]) &
                                                            (CO.resistance_law_referred_to_start_temperature <= CO["proposed_model_hi_%s_resampled" % kind])).astype(int)
save(CO, "temperature_reference_coefficients.csv")
print("\n  Coefficients fitted on all data (copper-loss coefficients in W/(N m)^2)")
print(CO[["label", "proposed_model", "resistance_law_referred_to_start_temperature", "change_law_against_proposed_percent", "resistance_law_with_coefficient_of_proposed_model_at_20degC",
          "change_that_law_against_proposed_percent", "no_temperature_factor", "change_no_factor_against_proposed_percent"]].rename(columns={
              "proposed_model": "proposed", "resistance_law_referred_to_start_temperature": "law", "change_law_against_proposed_percent": "change_%", "resistance_law_with_coefficient_of_proposed_model_at_20degC": "law_a20=ALPHA_CU",
              "change_that_law_against_proposed_percent": "change_% ", "no_temperature_factor": "no_factor", "change_no_factor_against_proposed_percent": "change_%  "}).round(5).to_string(index=False))
print("  95%% intervals, model fitted again on every resample: %d resamples of the segments (seg) and %d resamples of the sessions (ses); inside: law value inside the interval of the proposed model" % (N_SEG, N_SES))
print(CO[["label"] + [c for c in CO.columns if c.endswith("_resampled") or c.startswith("law_inside")]].rename(columns=lambda c: c.replace("proposed_model", "proposed").replace("resistance_law", "law").replace(
    "_segments_resampled", "_seg").replace("_sessions_resampled", "_ses").replace("law_inside_segment_interval_of_proposed", "inside_seg").replace("law_inside_session_interval_of_proposed", "inside_ses")).round(5).to_string(index=False))
big = CO.change_law_against_proposed_percent.abs().idxmax()
print("  largest change of a coefficient, law against proposed: %+.2f%% (%s)" % (CO.change_law_against_proposed_percent[big], CO.label[big]))
ct = existing("analysis", "v2_coef_table.csv")
if ct is not None:
    ct = ct.set_index(ct.columns[0]).reindex(PAR)
    print("  check against v2_coef_table.csv (five decimals): largest difference of a coefficient of the proposed model %.6f, of an end of its segment-resampled interval %.6f" % (
        np.abs(CO.proposed_model.values - ct.coef.values).max(), max(np.abs(CO.proposed_model_lo_segments_resampled.values - ct.lo.values).max(), np.abs(CO.proposed_model_hi_segments_resampled.values - ct.hi.values).max())))
sb = existing("analysis", "rev_coef_session_bootstrap.csv")
if sb is not None:
    sb = sb.set_index(sb.columns[0]).reindex(PAR)
    print("  check against rev_coef_session_bootstrap.csv (five decimals): largest difference of an end of the session-resampled interval of the proposed model %.6f" % max(
        np.abs(CO.proposed_model_lo_sessions_resampled.values - sb.session_lo.values).max(), np.abs(CO.proposed_model_hi_sessions_resampled.values - sb.session_hi.values).max()))

# ================================================================== C. temperatures per coefficient group
print("\n== C. Reported motor temperature per coefficient group: at the start of a segment, and weighted with the squared torque ==")
bP = COEF[NP]; bj = np.array([bP["cu_" + gn] for gn in GRP_OF_JOINT])                                      # coefficient of the proposed model for every joint
PAIRS = [(g.JN.index(m + "_pitch"), g.JN.index(m + "_roll")) for m in ("left_ankle", "right_ankle", "waist")]      # the two indices of each parallel mechanism
PARTNER = {**{a: b for a, b in PAIRS}, **{b: a for a, b in PAIRS}}
def pair_mean(V):
    out = V.copy()
    for a, b in PAIRS: out[:, a] = out[:, b] = (V[:, a] + V[:, b]) / 2
    return out
TEMP = {"T": T, "T0": T0, "T_pair": pair_mean(T), "T0_pair": pair_mean(T0)}
Wj = align(bj * t2)                                                                                        # modelled copper loss of every joint at the rows of the fit, without the factor
WT = {k: align(bj * t2 * v) for k, v in TEMP.items()}
def wmean(key, js, counts=None):
    """Mean of the temperature TEMP[key] over the joints js and the rows of the fit, weighted with the modelled copper loss (within one group: with the squared torque).
       counts: how often each session enters, one row per resample."""
    if counts is None: return WT[key][:, js].sum() / Wj[:, js].sum()
    num = np.array([WT[key][rows_of_ses[b]][:, js].sum() for b in sess]); den = np.array([Wj[rows_of_ses[b]][:, js].sum() for b in sess]); return (counts @ num) / (counts @ den)
in_fit = np.isin(segv, segs); T0_seg = T0[(segi == 0) & in_fit]; used = nd & in_fit                        # start temperatures: one row per segment with rows in the fit
SETS_OF_MOTORS = [(LABEL[gn], "; ".join(t.replace("_", " ") for t in g.ACT_GROUPS[gn]), JOF[gn]) for gn in GROUPS] + [
    ("arm motors (N5020 arm and W4010)", "all joints of both arms", list(g.ARM)), ("ankle motors (ankle pitch and ankle roll)", "ankle pitch; ankle roll", JOF["ankle_pitch"] + JOF["ankle_roll"]),
    ("waist roll and pitch motors", "waist roll; waist pitch", JOF["waist_roll"] + JOF["waist_pitch"]), ("all 29 motors", "all joints", list(range(len(g.JN))))]
temp_rows = []
for label, types, js in SETS_OF_MOTORS:
    motors = sorted(set(js) | {PARTNER[j] for j in js if j in PARTNER}); x = T0_seg[:, motors]; wT0 = wmean("T0_pair", js)
    c_lo, c_mean, c_hi = float(law_coefficient(x.min())), float(law_coefficient(x.mean())), float(law_coefficient(x.max()))
    temp_rows.append({"group": label, "joint_types": types, "joints": len(js), "motors": len(motors), "contains_two_motor_mechanism": int(any(j in PARTNER for j in js)), "segments": len(x),
                      "start_temperature_lowest_C": x.min(), "start_temperature_mean_C": x.mean(), "start_temperature_highest_C": x.max(),
                      "temperature_lowest_C": T[used][:, motors].min(), "temperature_highest_C": T[used][:, motors].max(),
                      "start_temperature_weighted_with_squared_torque_C": wT0, "temperature_weighted_with_squared_torque_C": wmean("T_pair", js),
                      "start_temperature_weighted_own_index_channel_C": wmean("T0", js), "temperature_weighted_own_index_channel_C": wmean("T", js),
                      "temperature_weighted_all_frames_outside_damping_state_C": (bj[js] * t2[nd][:, js] * TEMP["T_pair"][nd][:, js]).sum() / (bj[js] * t2[nd][:, js]).sum(),
                      "copper_coefficient_at_lowest_start_temperature_per_K": c_lo, "copper_coefficient_at_mean_start_temperature_per_K": c_mean,
                      "copper_coefficient_at_highest_start_temperature_per_K": c_hi, "copper_coefficient_at_weighted_start_temperature_per_K": float(law_coefficient(wT0)),
                      "proposed_coefficient_above_copper_at_lowest_start_temperature_percent": 100 * (g.ALPHA_CU / c_lo - 1),
                      "proposed_coefficient_above_copper_at_mean_start_temperature_percent": 100 * (g.ALPHA_CU / c_mean - 1),
                      "proposed_coefficient_above_copper_at_highest_start_temperature_percent": 100 * (g.ALPHA_CU / c_hi - 1)})
TG = pd.DataFrame(temp_rows); save(TG, "temperature_reference_group_temperatures.csv")
print("  temperatures in degC over the %d segments with rows in the fit; for the two-motor mechanisms over both motors of a pair; (own): channel under the index of the joint itself" % len(T0_seg))
print("  the last three columns: by how much %.4f per K, the coefficient of the proposed model, exceeds the coefficient of copper referred to the lowest / mean / highest start temperature" % g.ALPHA_CU)
print("  group                                      motors  start: lowest   mean highest | data: lowest highest | weighted with squared torque: start   data (own: start   data) | copper (1e-3/K) at lowest / mean / highest start | proposed above copper")
for r in TG.to_dict("records"):
    print("  %-42s %3d         %6.1f %6.1f  %6.1f |       %6.1f  %6.1f |                              %6.1f %6.1f      %6.1f %6.1f  |          %.3f / %.3f / %.3f                   | %+5.1f%% / %+5.1f%% / %+5.1f%%" % (
        r["group"], r["motors"], r["start_temperature_lowest_C"], r["start_temperature_mean_C"], r["start_temperature_highest_C"], r["temperature_lowest_C"], r["temperature_highest_C"],
        r["start_temperature_weighted_with_squared_torque_C"], r["temperature_weighted_with_squared_torque_C"], r["start_temperature_weighted_own_index_channel_C"], r["temperature_weighted_own_index_channel_C"],
        1000 * r["copper_coefficient_at_lowest_start_temperature_per_K"], 1000 * r["copper_coefficient_at_mean_start_temperature_per_K"], 1000 * r["copper_coefficient_at_highest_start_temperature_per_K"],
        r["proposed_coefficient_above_copper_at_lowest_start_temperature_percent"], r["proposed_coefficient_above_copper_at_mean_start_temperature_percent"], r["proposed_coefficient_above_copper_at_highest_start_temperature_percent"]))
print("  largest difference between the weighted mean over the rows of the fit and over all frames outside the damping state: %.2f K" % (TG.temperature_weighted_with_squared_torque_C - TG.temperature_weighted_all_frames_outside_damping_state_C).abs().max())

# ================================================================== D. size of the effect of the absolute temperature; ratios at a common temperature
print("\n== D. Effect of the absolute temperature that the model leaves out: change of the copper loss for %.0f K, by the resistance law of copper ==" % DELTA_T)
LOSS = bj * t2                                                                                             # modelled copper loss per joint and frame, without the factor (as Supplementary Table S5)
seg_loss = pd.DataFrame(LOSS[used]).groupby(segv[used]).mean()                                             # mean loss per joint and segment, frames outside the damping state
standing = nd & (np.abs(dq).sum(axis=1) < QUIET_SPEED) & (LOSS[:, g.ARM].sum(axis=1) < ARMS_DOWN_W)
qa = df[["q%d" % j for j in g.TYPE_IDX["ankle_pitch"]]].values.astype(float).mean(axis=1)                  # mean ankle pitch angle of the two legs (rad); recorded on robot B only
st = pd.DataFrame(LOSS[standing]).groupby(segv[standing]).mean(); st_info = pd.DataFrame({"qa": qa[standing]}).groupby(segv[standing]).agg(n=("qa", "size"), qa=("qa", "mean"))
ok = ((st_info.n >= MIN_STANDING_FRAMES) & st_info.qa.notna()).values; st, st_info = st[ok], st_info[ok]; deep = (st_info.qa < DEEP_ANKLE_RAD).values
level_rows = []
for (label, types, js), tr in zip(SETS_OF_MOTORS, temp_rows):
    ref = tr["temperature_weighted_with_squared_torque_C"]; pct = 100 * DELTA_T / (T_INF_CU + ref); mean_loss = LOSS[nd][:, js].sum(axis=1).mean()
    largest = seg_loss[js].sum(axis=1).max(); shallow_loss, deep_loss = st.loc[~deep, js].sum(axis=1).mean(), st.loc[deep, js].sum(axis=1).mean()
    level_rows.append({"group": label, "reference_temperature_C": ref, "loss_change_per_K_percent": 100 / (T_INF_CU + ref), "loss_change_for_30K_percent": pct,
                       "loss_change_for_30K_percent_reference_mean_start_temperature": 100 * DELTA_T / (T_INF_CU + tr["start_temperature_mean_C"]),
                       "copper_loss_mean_W": mean_loss, "copper_loss_largest_segment_mean_W": largest, "copper_loss_standing_shallow_stance_W": shallow_loss, "copper_loss_standing_deep_stance_W": deep_loss,
                       "loss_change_for_30K_at_mean_loss_W": pct / 100 * mean_loss, "loss_change_for_30K_at_largest_segment_mean_W": pct / 100 * largest,
                       "loss_change_for_30K_standing_shallow_stance_W": pct / 100 * shallow_loss, "loss_change_for_30K_standing_deep_stance_W": pct / 100 * deep_loss,
                       "start_temperature_lowest_minus_reference_K": tr["start_temperature_lowest_C"] - ref, "start_temperature_highest_minus_reference_K": tr["start_temperature_highest_C"] - ref,
                       "loss_change_at_lowest_start_temperature_percent": 100 * (tr["start_temperature_lowest_C"] - ref) / (T_INF_CU + ref),
                       "loss_change_at_highest_start_temperature_percent": 100 * (tr["start_temperature_highest_C"] - ref) / (T_INF_CU + ref),
                       "temperature_lowest_minus_reference_K": tr["temperature_lowest_C"] - ref, "temperature_highest_minus_reference_K": tr["temperature_highest_C"] - ref})
LV = pd.DataFrame(level_rows); save(LV, "temperature_reference_level_effect.csv")
print("  standing phases (Figure 7): %d segments in the shallow stance, %d in the deep stance" % (int((~deep).sum()), int(deep.sum())))
print("  group                                      reference  change    | copper loss (W): mean  largest segment  shallow  deep | change for %.0f K (W): mean  largest segment  shallow  deep | relative to the reference (K): start temperatures (loss change); temperatures of the data" % DELTA_T)
for r in LV.to_dict("records"):
    print("  %-42s %5.1f degC  %5.2f%%   |                 %6.2f     %6.2f       %6.2f %6.2f |                      %5.2f      %5.2f       %5.2f %5.2f |   %+.1f to %+.1f (%+.1f%% to %+.1f%%); %+.1f to %+.1f" % (
        r["group"], r["reference_temperature_C"], r["loss_change_for_30K_percent"], r["copper_loss_mean_W"], r["copper_loss_largest_segment_mean_W"], r["copper_loss_standing_shallow_stance_W"],
        r["copper_loss_standing_deep_stance_W"], r["loss_change_for_30K_at_mean_loss_W"], r["loss_change_for_30K_at_largest_segment_mean_W"], r["loss_change_for_30K_standing_shallow_stance_W"],
        r["loss_change_for_30K_standing_deep_stance_W"], r["start_temperature_lowest_minus_reference_K"], r["start_temperature_highest_minus_reference_K"],
        r["loss_change_at_lowest_start_temperature_percent"], r["loss_change_at_highest_start_temperature_percent"], r["temperature_lowest_minus_reference_K"], r["temperature_highest_minus_reference_K"]))
ex = existing("analysis", "rev2_excitation.csv")
if ex is not None: print("  check against rev2_excitation.csv (three decimals): largest difference of the mean copper loss of a group %.4f W" % np.abs(LV.copper_loss_mean_W.values[:len(GROUPS)] - ex.set_index("group").copper_mean_W.reindex(GROUPS).values).max())
f7 = existing("analysis", "paper_fig7_stance_summary.csv")
if f7 is not None:
    f7 = f7.set_index("stance"); ank = LV.set_index("group").loc["ankle motors (ankle pitch and ankle roll)"]
    print("  check against paper_fig7_stance_summary.csv: segments shallow / deep %d / %d there; copper loss per ankle motor %.3f / %.3f W here, %.3f / %.3f W there" % (
        f7.n["shallow"], f7.n["deep"], ank.copper_loss_standing_shallow_stance_W / 4, ank.copper_loss_standing_deep_stance_W / 4, f7.ankW["shallow"], f7.ankW["deep"]))

print("\n  Ratios of the pitch and roll coefficients of the parallel mechanisms to the arm coefficient, as fitted and at a common temperature (intervals: %d resamples of the sessions)" % N_SES)
JARM = JOF["N5020_arm"]; ratio_rows = []
for set_label, name, kT in (("proposed model (coefficients refer to the start temperatures)", NP, "T0"), ("resistance law referred to the start temperature (coefficients refer to the start temperatures)", NL, "T0"),
                            ("no temperature factor (coefficients refer to the temperatures of the data)", N0, "T")):
    c, B = COEF[name], BOOT[name]
    for pair_label, sfx in (("mean of the two motors of the pair", "_pair"), ("channel under the index of the joint itself", "")):
        for mech in ("ankle", "waist"):
            for axis in ("pitch", "roll"):
                gn = mech + "_" + axis; js = JOF[gn]; Tj, Ta = wmean(kT + sfx, js), wmean(kT, JARM); ratio = c["cu_" + gn] / c["cu_N5020_arm"]; corr = (T_INF_CU + Ta) / (T_INF_CU + Tj)
                rb = (B["cu_" + gn] / B["cu_N5020_arm"]).values; cb = (T_INF_CU + wmean(kT, JARM, SES_COUNTS)) / (T_INF_CU + wmean(kT + sfx, js, SES_COUNTS))
                ratio_rows.append({"coefficient_set": set_label, "temperature_of_the_pair": pair_label, "mechanism": mech, "axis": axis, "b_joint": c["cu_" + gn], "b_arm": c["cu_N5020_arm"],
                                   "reference_temperature_joint_C": Tj, "reference_temperature_arm_C": Ta, "ratio_b_joint_to_b_arm": ratio, "ratio_lo_sessions_resampled": np.quantile(rb, Q[0]),
                                   "ratio_hi_sessions_resampled": np.quantile(rb, Q[1]), "ratio_at_common_temperature": ratio * corr, "ratio_at_common_temperature_lo_sessions_resampled": np.quantile(rb * cb, Q[0]),
                                   "ratio_at_common_temperature_hi_sessions_resampled": np.quantile(rb * cb, Q[1]), "change_of_ratio_percent": 100 * (corr - 1),
                                   "alpha": np.sqrt(ratio / 2), "alpha_at_common_temperature": np.sqrt(ratio * corr / 2), "change_of_alpha_percent": 100 * (np.sqrt(corr) - 1),
                                   "joint_torque_per_summed_motor_torque": 1 / (2 * np.sqrt(ratio / 2)), "joint_torque_per_summed_motor_torque_at_common_temperature": 1 / (2 * np.sqrt(ratio * corr / 2))})
RT = pd.DataFrame(ratio_rows); save(RT, "temperature_reference_parallel_ratios.csv")
for (cs, pl), x in RT.groupby(["coefficient_set", "temperature_of_the_pair"], sort=False):
    print("  %s; temperature of a pair: %s; arm reference %.1f degC" % (cs, pl, x.reference_temperature_arm_C.iloc[0]))
    for r in x.to_dict("records"):
        print("     %-5s %-5s at %.1f degC: b/b_arm %.4f (%.4f to %.4f) -> %.4f (%.4f to %.4f) at a common temperature (%+.1f%%); alpha %.4f -> %.4f (%+.1f%%); joint torque per summed motor torque %.3f -> %.3f" % (
            r["mechanism"], r["axis"], r["reference_temperature_joint_C"], r["ratio_b_joint_to_b_arm"], r["ratio_lo_sessions_resampled"], r["ratio_hi_sessions_resampled"], r["ratio_at_common_temperature"],
            r["ratio_at_common_temperature_lo_sessions_resampled"], r["ratio_at_common_temperature_hi_sessions_resampled"], r["change_of_ratio_percent"], r["alpha"], r["alpha_at_common_temperature"],
            r["change_of_alpha_percent"], r["joint_torque_per_summed_motor_torque"], r["joint_torque_per_summed_motor_torque_at_common_temperature"]))

# ================================================================== one row per hold
save(H.drop(columns=["segid"]), "temperature_reference_holds.csv")
print("\nwrote temperature_reference_drift_curve.csv (%d rows), temperature_reference_zero_drift.csv (%d), temperature_reference_factor_variants.csv (%d), temperature_reference_coefficients.csv (%d), "
      "temperature_reference_group_temperatures.csv (%d), temperature_reference_level_effect.csv (%d), temperature_reference_parallel_ratios.csv (%d), temperature_reference_holds.csv (%d)" % (
          len(CURVE), len(ZERO), len(VAR), len(CO), len(TG), len(LV), len(RT), len(H)))
