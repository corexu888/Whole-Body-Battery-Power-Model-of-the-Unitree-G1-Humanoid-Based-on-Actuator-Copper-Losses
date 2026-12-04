"""Structure variants of Supplementary Note S2 (summarised in Section 3.7): coefficients of the parallel joints that depend on the joint angle, and the coefficients of the friction and interaction terms.
This script was written after the analysis, to recompute from the released data the values of the article listed below; the scripts that produced the printed values were not kept.
Values of the article recomputed here (parts A and B are computed or stored by no other script of the package):
  - Supplementary Note S2, paragraph "Dependence of the parallel-joint coefficients on the joint angle": all values (part A);
  - Supplementary Note S2, paragraph "Friction and interaction terms", and the sentence on these terms in Section 3.7: number of added terms
    estimated as zero, contribution of the viscous term of wrist yaw and held-out error (part B);
  - as checks of the rows, bounds and splits: Supplementary Table S4, row "Proposed, Eq. (2)", with the column "Value" of Table 3 (check row); Table 8, rows 3 and 4, with the two
    values of eta given in Section 3.4 (rows of part B without added terms).
Result files: analysis/structure_variants.csv (one row per variant) and analysis/structure_variants_coefficients.csv (every coefficient of every variant).
Scripts that must have run before, in this order: analysis/01_load.py, analysis/03_sessions_offsets.py (they write the caches analysis/frames.pkl and analysis/boot.pkl). No result file
of another script is read.
Usage: python analysis/42_structure_variants.py <package folder>
The ends of the session-resampled intervals of part A differ from the printed ones: see "Values that differ from the print" at the end of this description.

A  Paragraph "Dependence of the parallel-joint coefficients on the joint angle" (all values of the paragraph).
   Model: the proposed model, Eq. (2), in which the copper-loss coefficients of ankle pitch and of waist pitch vary linearly with the pitch angle
   q_j of the joint, b(q_j) = b0 + b1 (q_j - q_ref). The two added regressors, sum_j tau_j^2 k_j (q_j - q_ref) over the joints of the group, are
   formed frame by frame and passed through the sensor response of Eq. (1) as in Eq. (3) like every other regressor; their coefficients b1 are free in sign and
   both are fitted together. Data: robot B (sessions 2 to 9), the only robot with recorded joint positions; rows, bounds and hold-out splits as
   in 17_finalize_v2.py and 37_fit_model_variants.py.
   Written: the error of the segment mean on held-out sessions with and without the angle terms; the change of each coefficient per 10 degrees
   in per cent of its value at the mean angle of the data; the interval of this change from resampling whole sessions (500 replicates as in
   Section 2.8, percentiles 2.5 and 97.5, seed fixed below); and the range of the angles (percentiles 1 and 99, extremes and mean over the frames
   of robot B outside the damping state).
   The paragraph gives values for two angles q_ref from which the pitch angle is measured. For the ankles, whose mean angles differ by about
   5 degrees between left and right, the two are different models, and both are written, one row each:
   - angle of each joint measured from its own mean angle over the frames of robot B outside the damping state ("measured from its own mean"),
     so that each ankle has the coefficient b0 at its own mean posture and the two ankles have different coefficients at the same angle.
     The paragraph gives the change for ankle pitch, the two intervals and the held-out error of this row;
   - angle measured from the joint zero, so that both ankles follow one dependence on the angle, as for a coefficient set by the linkage at the
     given angle (Section 2.4). The sentence "With the angle measured from the joint zero, ..." gives the change for ankle pitch and the
     held-out error of this row. Its column "..._at_zero_angle" expresses the change in per cent of the coefficient at zero angle instead of
     at the mean angle; for ankle pitch both round to the printed change.
   Robot B has eight sessions, so the resampling has only 6435 distinct outcomes and an interval from 500 random replicates depends on the seed
   (strongly so for the upper end of the waist interval). The columns "..._lo_exact" and "..._hi_exact" therefore give the same percentiles of
   the exact resampling distribution, obtained by fitting every multiset of the eight sessions once with its multinomial probability.
B  Paragraph "Friction and interaction terms": Coulomb terms sum |dq_j|, viscous terms sum dq_j^2 for each of the seven arm joint types and the 21
   pairwise products |dq_i||dq_j| within an arm, as in [19], added to the whole-body copper terms in the net-power framing of Section 3.4
   (74 gesture segments, power relative to the standing phase before the motion, no constant term, session of the segment withheld).
   14_paper_model_comparison.py (part 2, models W2 to W4) stores the held-out errors of these models but neither prints nor stores the coefficients
   of the added terms; this script writes them, with the number of terms estimated as non-zero and their contribution in watts.
   Two sets of copper terms are used: one coefficient per joint type (the structure of script 14 and of row 3 of Table 8), to which the values
   of the paragraph belong, and coefficients shared by actuator with the temperature factor (row 4 of Table 8, as in
   analysis_supplementary/35_review4_checks.py, part C), for which the article gives no values of the added terms.
Check row: the proposed model on all nine sessions with the four hold-out errors and the coefficients of the row "Proposed, Eq. (2)" of Table S4
   (the same coefficients as in the column "Value" of Table 3), which 17_finalize_v2.py also gives. The rows of part B without added terms repeat
   rows 3 and 4 of Table 8 and the two values of eta given in Section 3.4.

The other paragraphs of Note S2 are computed by existing scripts and are not repeated here: 22_mech_coefficient_check.py (free coefficient of the
driving mechanical power), 26_review2_checks.py part E (braking applied to the summed joint power, cross terms of the parallel joints, terms linear
in torque, bus resistance), 16_v2_dual_sensor_thermal.py (main-board signal as a second target, accumulated squared torque) and 17_finalize_v2.py
part 4 (offset calibration at the start of a session).

Values that differ from the print (every other recomputed value agrees with the print at the printed precision)
1  Ends of the session-resampled intervals (Note S2, joint-angle paragraph; angle of each joint measured from its own mean, row 3 of
   structure_variants.csv). Article: ankle pitch 0% to +13%, waist pitch -56% to +20%. Script (500 replicates, seed of this script): -0.9% to
   +14.0%, each end one unit of the last printed digit away, and -58.7% to +16.0%, three and four units away. The upper bound of the last
   sentence of the paragraph (13% per 10 deg) is this upper end, 14.0% here.
   Why: robot B has eight sessions, so an interval from 500 random replicates depends on the seed, and the seed of the script that was not kept
   is not known. The seed of this script is fixed and was not chosen by its result. The exact percentiles over all 6435 multisets of the sessions,
   which need no seed, are -1.1% to +13.2% for ankle pitch and -58.0% to +18.9% for waist pitch (columns "..._lo_exact", "..._hi_exact").
Stated in the article as computed here, so no difference (value of the script in brackets):
   - Note S2 names the angle from which the pitch angle is measured (the mean of each joint) and gives the change for ankle pitch and the error for the joint zero as well [+3.8%, 1.550 W].
   - Note S2 gives the range of the angles as the 1st to 99th percentile, for ankle pitch from the joint zero [-21.3 to -2.6 deg; waist pitch span 10.0 deg].
   - Note S2 gives 34 of the 35 added terms as estimated as zero and the viscous term of wrist yaw as 0.01 W on average, with one coefficient per joint type [34 of 35; 0.014 W]."""
import sys, os, itertools, math
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})          # bounds of Section 2.8: driving coefficient fixed at one, braking coefficient at most one, copper terms non-negative
FREE = -np.inf                                                       # lower bound of a coefficient that may take either sign
N_BOOT, SEED = 500, 42                                               # session resampling: number of replicates (Section 2.8) and seed of this script
TOL = 1e-9                                                           # a bounded coefficient counts as estimated as zero below this value
df = g.load(ROOT)
tau, dq, T = g.arrays(df)
segv = df.segid.values; segi = df.groupby("segid", sort=False).cumcount().values
T0 = pd.DataFrame(np.where((segi < 15)[:, None], T, np.nan)).groupby(segv).transform("mean").values      # temperature at the start of the segment (Section 2.6), as in g.features
t2k = tau ** 2 * (1.0 + g.ALPHA_CU * (T - T0))                                                           # tau_j^2 k_j
X = g.features(df, g.V2_SPEC); X.insert(0, "const", 1.0); X = g.tie_types(X); BASE = list(X.columns)    # regressors of the proposed model
GROUPS = list(g.ACT_GROUPS)
JOINTS = {"ankle_pitch": g.TYPE_IDX["ankle_pitch"], "waist_pitch": g.TYPE_IDX["waist_pitch"]}
assert all(np.allclose(t2k[:, js].sum(axis=1), X["cu_" + j].values) for j, js in JOINTS.items())
rows, coef_rows = [], []

def seg_abs(res, segs):
    e = pd.Series(res).groupby(segs).mean().abs(); return float(e.mean()), float(e.max())
def heldout(meta, Xs, y, kw):
    """Segment-mean errors (W; mean absolute, largest) on the four hold-out splits of Table S4, defined as in 37_fit_model_variants.py."""
    out = {}
    for name, col in (("session", "boot"), ("class", "action")):
        p, _ = g.lobo_cv(meta, Xs, y, meta[col].values, **kw); out[name + "_mae_W"], out[name + "_max_W"] = seg_abs(p - y, meta.segid.values)
    loco = meta.action.isin(g.LOCO).values; gest = ~meta.action.isin(g.LOCO + ["stand still", "squat"]).values
    for name, te in (("no_gestures", gest), ("no_locomotion", loco)):
        c = g.fit_bounded(Xs[~te], y[~te], **kw); out[name + "_mae_W"], out[name + "_max_W"] = seg_abs((Xs.values @ c.values - y)[te], meta.segid.values[te])
    return out
def model_coefs(c):
    return {"P0": c["const"], **{"b_" + gn: c["cu_" + gn] for gn in GROUPS}, "eta": c["mech_neg"]}
def store_coefs(variant, c, lo=None, hi=None, kind=""):
    for name in c.index:
        coef_rows.append(dict(variant=variant, coefficient=name, value=c[name], interval_lo=np.nan if lo is None else lo[name], interval_hi=np.nan if hi is None else hi[name], interval_kind=kind))
def robots_of(m):
    """Robots of the rows m, read from the data, for the column "data" of the result file."""
    r = sorted(m.robot.unique()); return ("robots " if len(r) > 1 else "robot ") + " and ".join(r)
def sessions_of(m):
    """Sessions of the rows m, read from the data, in the numbering of the article (boot + 1, see g1power.load)."""
    s = sorted(int(b) + 1 for b in m.boot.unique())
    if len(s) > 1 and s == list(range(s[0], s[-1] + 1)): return "sessions %d to %d" % (s[0], s[-1])
    return ("sessions " if len(s) > 1 else "session ") + ", ".join(str(v) for v in s)

# ================================================================== A. coefficients of ankle pitch and waist pitch linear in the pitch angle
PAR_A = "Dependence of the parallel-joint coefficients on the joint angle"
q = np.degrees(df[[f"q{j}" for j in range(29)]].values.astype(float))          # joint positions (degrees); not recorded on robot A
fr = (df.robot == "B").values & (df.fsm != 1).values                          # frames of robot B outside the damping state
QM = q[fr].mean(axis=0)                                                       # mean angle of every joint over these frames
SL = pd.DataFrame(index=df.index)                                             # angles in units of 10 degrees, so that b1 is the change of the coefficient per 10 degrees
for j, js in JOINTS.items():
    SL["slopem_" + j] = (t2k[:, js] * (q[:, js] - QM[js]) / 10.0).sum(axis=1)  # angle of each joint measured from its own mean
    SL["slope0_" + j] = (t2k[:, js] * q[:, js] / 10.0).sum(axis=1)             # angle measured from the joint zero
meta_all, Xcat = g.bms_align(df, pd.concat([X, SL], axis=1)); keep = (meta_all.fsm != 1).values
meta = meta_all[keep]; Xc = Xcat[keep].reset_index(drop=True); y = meta.P_bms.values

c_all = g.fit_bounded(Xc[BASE], y, **KW)
rows.append(dict(variant="proposed model, Eq. (2), all data (check row: Table S4, first row)", paragraph="check", data=robots_of(meta) + ", " + sessions_of(meta), target="BMS power",
                 rows=len(y), segments=meta.segid.nunique(), sessions=meta.boot.nunique(), **heldout(meta, Xc[BASE], y, KW), **model_coefs(c_all)))
store_coefs(rows[-1]["variant"], c_all)

isB = (meta.robot == "B").values
mB = meta[isB]; XB = Xc[isB].reset_index(drop=True); yB = y[isB]; bootsB = mB.boot.values
DATA_B = robots_of(mB) + ", " + sessions_of(mB)                               # label of the data of part A, built from its rows
assert np.isfinite(XB.values).all()
ANG = {}
for j, js in JOINTS.items():
    v = q[fr][:, js].ravel(); ANG[j] = dict(p1=np.percentile(v, 1), p99=np.percentile(v, 99), min=v.min(), max=v.max(), mean=v.mean())
# resampling of whole sessions: random replicates as in 24_revision_analyses.py (part 2), and every multiset of the sessions with its probability
rng = np.random.default_rng(SEED)
sessB = np.array(sorted(set(bootsB))); nS = len(sessB); rows_b = {b: np.where(bootsB == b)[0] for b in sessB}; pos_b = np.searchsorted(sessB, bootsB)
PICKS = [np.concatenate([rows_b[b] for b in rng.choice(sessB, nS)]) for _ in range(N_BOOT)]              # the same resamples of the sessions for both angle references
MULTISETS = [np.bincount(m_, minlength=nS) for m_ in itertools.combinations_with_replacement(range(nS), nS)]
PROB = np.array([math.factorial(nS) / np.prod([math.factorial(int(c_)) for c_ in cnt]) / nS ** nS for cnt in MULTISETS])
assert abs(PROB.sum() - 1.0) < 1e-9

def rel_slope(b0, b1, qref):
    """Change of the coefficient per 10 degrees in per cent of its value at the angle qref (units of 10 degrees, in the angle coordinate of the fit); NaN where that value is not positive."""
    b0, b1 = np.asarray(b0, float), np.asarray(b1, float); bref = b0 + b1 * qref
    with np.errstate(divide="ignore", invalid="ignore"): return np.where(bref > 0, 100.0 * b1 / bref, np.nan)
def exact_percentiles(v, prob, p=(0.025, 0.975)):
    """Percentiles of a discrete distribution (values v with probabilities prob): smallest value at which the distribution function reaches p. Undefined values are left out."""
    ok = np.isfinite(v); v, w = v[ok], prob[ok] / prob[ok].sum(); o = np.argsort(v); cw = np.cumsum(w[o])
    return [float(v[o][min(np.searchsorted(cw, x), len(v) - 1)]) for x in p]
def angle_variant(label, prefix, reference):
    slopes = [prefix + j for j in JOINTS]; cols = BASE + slopes; kw = dict(lower={s: FREE for s in slopes}, **KW); Xs = XB[cols]
    c = g.fit_bounded(Xs, yB, **kw)
    R = pd.DataFrame([g.fit_bounded(Xs.iloc[ii], yB[ii], **kw) for ii in PICKS])                         # random resamples of the sessions
    RX = []                                                                                              # every multiset of the sessions: rows weighted by the number of times their session is drawn
    for cnt in MULTISETS:
        w = np.sqrt(cnt[pos_b].astype(float)); kp = w > 0; RX.append(g.fit_bounded(Xs[kp].mul(w[kp], axis=0), yB[kp] * w[kp], **kw))
    RX = pd.DataFrame(RX)
    r = dict(variant=label, paragraph=PAR_A, data=DATA_B, target="BMS power", rows=len(yB), segments=mB.segid.nunique(), sessions=nS,
             **heldout(mB, Xs, yB, kw), **model_coefs(c), angle_reference=reference)
    for j in JOINTS:
        qmean = ANG[j]["mean"] / 10.0 if prefix == "slope0_" else 0.0            # mean angle of the data in the angle coordinate of the fit
        r[f"b_{j}_at_mean_angle"] = c["cu_" + j] + c[prefix + j] * qmean; r[f"slope_{j}_per_10deg"] = c[prefix + j]
        for sfx, qref in [("", qmean)] + ([("_at_zero_angle", 0.0)] if prefix == "slope0_" else []):
            key = f"slope_{j}_pct_per_10deg{sfx}"; v = rel_slope(R["cu_" + j], R[prefix + j], qref); vx = rel_slope(RX["cu_" + j], RX[prefix + j], qref)
            r[key] = float(rel_slope(c["cu_" + j], c[prefix + j], qref)); r[key + "_lo"], r[key + "_hi"] = np.nanpercentile(v, [2.5, 97.5])
            r[key + "_lo_exact"], r[key + "_hi_exact"] = exact_percentiles(vx, PROB)
            if sfx == "": r[f"slope_{j}_replicates_undefined"] = int(np.isnan(v).sum()); r[f"slope_{j}_probability_undefined_exact"] = float(PROB[np.isnan(vx)].sum())
    ren = {prefix + j: "slope_" + j for j in JOINTS}
    store_coefs(label, c.rename(ren), R.quantile(.025).rename(ren), R.quantile(.975).rename(ren), f"{N_BOOT} resamples of the sessions, percentiles 2.5 and 97.5")
    return r

cB = g.fit_bounded(XB[BASE], yB, **KW)
rows.append(dict(variant="proposed model, Eq. (2), fitted on robot B only", paragraph=PAR_A, data=DATA_B, target="BMS power", rows=len(yB), segments=mB.segid.nunique(),
                 sessions=nS, **heldout(mB, XB[BASE], yB, KW), **model_coefs(cB)))
store_coefs(rows[-1]["variant"], cB)
rows.append(angle_variant("ankle pitch and waist pitch coefficients linear in the pitch angle, angle of each joint measured from its own mean", "slopem_", "mean angle of each joint"))
rows.append(angle_variant("ankle pitch and waist pitch coefficients linear in the pitch angle, angle measured from the joint zero", "slope0_", "joint zero (one dependence on the angle for both ankles)"))
for r in rows[1:4]:
    for j in ANG: r.update({f"{j}_angle_{s}_deg": ANG[j][s] for s in ("p1", "p99", "min", "max", "mean")})
    r.update(left_ankle_pitch_angle_mean_deg=QM[JOINTS["ankle_pitch"][0]], right_ankle_pitch_angle_mean_deg=QM[JOINTS["ankle_pitch"][1]])

print("== check: proposed model on all data (Table S4, first row; W) ==")
r = rows[0]; print("   held-out session %.2f / %.1f, held-out action class %.2f / %.1f, no gestures %.1f / %.1f, no locomotion %.1f / %.1f; b N7520-14.3 %.4f, N7520-22.5 %.4f, waist pitch %.4f; eta %.2f" % (
    r["session_mae_W"], r["session_max_W"], r["class_mae_W"], r["class_max_W"], r["no_gestures_mae_W"], r["no_gestures_max_W"], r["no_locomotion_mae_W"], r["no_locomotion_max_W"],
    r["b_N7520_14"], r["b_N7520_22"], r["b_waist_pitch"], r["eta"]))
print("\n== A. coefficients of ankle pitch and waist pitch linear in the pitch angle (robot B: %d rows, %d segments, %d sessions) ==" % (len(yB), mB.segid.nunique(), nS))
for j in ANG: print("   %s angle over the frames outside the damping state: percentiles 1 and 99 %.1f and %.1f deg (span %.1f deg), extremes %.1f and %.1f deg, mean %.1f deg" % (
    j.replace("_", " "), ANG[j]["p1"], ANG[j]["p99"], ANG[j]["p99"] - ANG[j]["p1"], ANG[j]["min"], ANG[j]["max"], ANG[j]["mean"]))
print("   mean ankle pitch angle: left %.1f deg, right %.1f deg" % (rows[1]["left_ankle_pitch_angle_mean_deg"], rows[1]["right_ankle_pitch_angle_mean_deg"]))
for r in rows[1:4]:
    print("   %s\n      held-out session %.3f W (largest %.2f W); held-out action class %.2f W; no gestures %.1f W; no locomotion %.1f W" % (
        r["variant"], r["session_mae_W"], r["session_max_W"], r["class_mae_W"], r["no_gestures_mae_W"], r["no_locomotion_mae_W"]))
    for j in ANG:
        key = f"slope_{j}_pct_per_10deg"
        if key in r:
            print("      %s: %+.1f%% per 10 deg; sessions resampled, %d replicates: %+.1f%% to %+.1f%%; all %d multisets: %+.1f%% to %+.1f%%; coefficient at the mean angle %.4f, change %+.5f per 10 deg" % (
                j.replace("_", " "), r[key], N_BOOT, r[key + "_lo"], r[key + "_hi"], len(MULTISETS), r[key + "_lo_exact"], r[key + "_hi_exact"], r[f"b_{j}_at_mean_angle"], r[f"slope_{j}_per_10deg"]))
            if key + "_at_zero_angle" in r:
                print("         relative to the coefficient at zero angle: %+.1f%% (%+.1f%% to %+.1f%%; all multisets %+.1f%% to %+.1f%%)" % (
                    r[key + "_at_zero_angle"], r[key + "_at_zero_angle_lo"], r[key + "_at_zero_angle_hi"], r[key + "_at_zero_angle_lo_exact"], r[key + "_at_zero_angle_hi_exact"]))

# ================================================================== B. friction and interaction terms of [19] in the net-power framing of Section 3.4
# segments and phases as in 14_paper_model_comparison.py and 35_review4_checks.py (part C)
GEST = ["hands up", "heart", "high five", "hug", "reject", "shake hand", "xray"]
ARMT = g.TYPES[9:]; LARM = list(range(15, 22)); RARM = list(range(22, 29)); PAIRS = [(i, j) for i in range(7) for j in range(i + 1, 7)]
parts = []
for sid, gg in df[df.action.isin(GEST)].groupby("segid", sort=False):
    gg = gg.sort_values("t").reset_index(drop=True)
    if len(gg) < 150 or (gg.fsm == 1).any(): continue
    dqa = gg[[f"dq{j}" for j in g.ARM]].abs().sum(axis=1).values; mv = np.where(dqa > 1.0)[0]; idx = np.arange(len(gg))
    if len(mv) == 0: continue
    hold = gg.arm_holding.fillna(False).astype(bool).values & (idx >= mv[0])
    if hold.sum() < 40: continue
    h0 = np.where(hold)[0][0]; h1 = np.where(hold)[0][-1]
    gg["is_pre"] = (idx >= 8) & (idx < mv[0] - 5); gg["is_hold"] = hold & (dqa < 0.6) & (idx >= h0 + 20) & (idx <= h1 - 3)
    if gg.is_pre.sum() < 15 or gg.is_hold.sum() < 20: continue
    parts.append(gg)
dg = pd.concat(parts, ignore_index=True); tg, dqg, Tg = g.arrays(dg); sg = dg.segid.values; pre = dg.is_pre.values
T0g = pd.DataFrame(np.where((dg.groupby("segid", sort=False).cumcount().values < 15)[:, None], Tg, np.nan)).groupby(sg).transform("mean").values
def minus_pre(v): return v - pd.DataFrame(np.where(pre[:, None], v, np.nan)).groupby(sg).transform("mean").values      # relative to the standing phase before the motion
d2 = minus_pre(tg ** 2); d2T = minus_pre(tg ** 2 * (1.0 + g.ALPHA_CU * (Tg - T0g))); pmg = tg * dqg
dg["y_net"] = dg.P_bms.values - dg.P_bms.where(dg.is_pre).groupby(dg.segid).transform("mean").values
TYPE = [n.replace("left_", "").replace("right_", "") for n in g.JN]; GRP_OF = {t: gn for gn, types in g.ACT_GROUPS.items() for t in types}
Xn = pd.DataFrame(index=dg.index)
for t_, ix in g.TYPE_IDX.items(): Xn["dcu_" + t_] = d2[:, ix].sum(axis=1)
for gn in GROUPS: Xn["dcuT_" + gn] = d2T[:, [j for j, t_ in enumerate(TYPE) if GRP_OF[t_] == gn]].sum(axis=1)
Xn["mech_pos"] = np.clip(pmg, 0, None).sum(axis=1); Xn["mech_neg"] = np.clip(pmg, None, 0).sum(axis=1)
aL, aR = np.abs(dqg[:, LARM]), np.abs(dqg[:, RARM])
for k_, t_ in enumerate(ARMT):
    Xn["coulomb_" + t_] = aL[:, k_] + aR[:, k_]; Xn["viscous_" + t_] = aL[:, k_] ** 2 + aR[:, k_] ** 2
for (i, j) in PAIRS: Xn[f"product_{ARMT[i]}_x_{ARMT[j]}"] = aL[:, i] * aL[:, j] + aR[:, i] * aR[:, j]
mn, Xnf = g.bms_align(dg, Xn); yn = mn.y_net.values; hn = mn.is_hold.values; bn = mn.boot.values; sn = mn.segid.values
MP = ["mech_pos", "mech_neg"]; CD = ["coulomb_" + t_ for t_ in ARMT] + ["viscous_" + t_ for t_ in ARMT]; EE = [f"product_{ARMT[i]}_x_{ARMT[j]}" for (i, j) in PAIRS]
COPPER = {"one coefficient per joint type": ["dcu_" + t_ for t_ in g.TYPES], "coefficients shared by actuator, with temperature factor": ["dcuT_" + gn for gn in GROUPS]}
ADDED = {"no added terms": [], "with Coulomb and viscous terms per arm joint": CD, "with Coulomb, viscous and pairwise velocity-product terms": CD + EE}
print("\n== B. friction and interaction terms in the net-power framing (%d gesture segments, %d rows, %d sessions; hold phase, session withheld; W) ==" % (mn.segid.nunique(), len(yn), mn.boot.nunique()))
for cu_label, cu_cols in COPPER.items():
    for add_label, add in ADDED.items():
        cols = cu_cols + add + MP; label = f"net power, whole-body copper terms ({cu_label}), {add_label}"
        p, C = g.lobo_cv(mn, Xnf[cols], yn, bn, **KW); e = pd.Series((p - yn)[hn]).groupby(sn[hn]).mean()
        c = g.fit_bounded(Xnf[cols], yn, **KW)
        r = dict(variant=label, paragraph="Friction and interaction terms", data="%d gesture segments, %s" % (mn.segid.nunique(), robots_of(mn)), target="BMS power relative to the standing phase before the motion",
                 rows=len(yn), segments=mn.segid.nunique(), sessions=mn.boot.nunique(), net_hold_bias_W=e.mean(), net_hold_mae_W=e.abs().mean(), net_hold_max_W=e.abs().max(),
                 net_rmse_all_rows_W=np.sqrt(((p - yn) ** 2).mean()), eta=c["mech_neg"], added_terms=len(add))
        if cu_label.startswith("coefficients shared"): r.update({"b_" + gn: c["dcuT_" + gn] for gn in GROUPS})
        if add:
            nz = [a for a in add if c[a] > TOL]; contrib = Xnf[add].values @ c[add].values
            r.update(added_terms_nonzero=len(nz), nonzero_terms="; ".join("%s = %.4f" % (a, c[a]) for a in nz), added_terms_mean_W=contrib.mean(), added_terms_largest_W=contrib.max(),
                     folds_with_nonzero_added_terms=int((C.loc[add] > TOL).any(axis=0).sum()))
            print("   %s\n      hold: bias %+.2f, mean absolute error %.3f, largest %.2f; added terms: %d, of which non-zero on all gesture data: %d%s; their contribution: mean %.3f W, largest %.2f W; folds with a non-zero added term: %d of %d" % (
                label, r["net_hold_bias_W"], r["net_hold_mae_W"], r["net_hold_max_W"], len(add), len(nz), (" (" + r["nonzero_terms"] + ")") if nz else "", contrib.mean(), contrib.max(),
                r["folds_with_nonzero_added_terms"], C.shape[1]))
        else: print("   %s\n      hold: bias %+.2f, mean absolute error %.3f, largest %.2f" % (label, r["net_hold_bias_W"], r["net_hold_mae_W"], r["net_hold_max_W"]))
        rows.append(r); store_coefs(label, c, C.min(axis=1), C.max(axis=1), "smallest and largest value over the fits that leave out one session")

# ================================================================== result files
R = pd.DataFrame(rows); CT = pd.DataFrame(coef_rows)
for tab, nd in ((R, 5), (CT, 6)):
    num = tab.select_dtypes("number").columns; tab[num] = tab[num].round(nd) + 0.0          # + 0.0 turns -0.0 into 0.0
R.to_csv(os.path.join(HERE, "structure_variants.csv"), index=False, encoding="utf-8-sig")
CT.to_csv(os.path.join(HERE, "structure_variants_coefficients.csv"), index=False, encoding="utf-8-sig")
print("\nwrote structure_variants.csv (%d variants, %d columns) and structure_variants_coefficients.csv (%d rows)" % (len(R), R.shape[1], len(CT)))
