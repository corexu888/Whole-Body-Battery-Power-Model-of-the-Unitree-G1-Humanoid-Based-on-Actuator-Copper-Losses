"""The least constrained coefficient of the proposed model, that of the N7520-14.3 group (hip pitch, hip yaw, waist yaw).
This script was written after the analysis, to recompute from the released data the values of the article listed below, for which the package held no script.
It is not the script that produced the printed values. Every value is computed from the data; where a bootstrap is involved the last digit can differ, and the
paragraph "Values that differ from the print" below states where the result is not the printed one.
Items of the article: Section 2.5 (coefficients of the reference structure that are not identified); Section 3.4 (waist and legs of the two-arm gestures with the
  ratio of the N7520 coefficients fixed); Section 3.5 (ratio of the two N7520 coefficients in the power fit); Supplementary Note S2, paragraph "Ratio of the two
  N7520 coefficients" and the paragraph before Table S4; Supplementary Table S4, rows "N7520-14.3 coefficient fixed at zero" and "fixed at 0.066"; Supplementary
  Table S6, rows "Ratio of the N7520 coefficients fixed at 2.48" and "fixed at 1.55".
Result files, written into the folder of this script: n7520_fixed_coefficient.csv (part A), n7520_gesture_shares.csv (part B), n7520_squat_loss.csv (part C),
  reference_structure_session_bootstrap.csv (part D; intervals with segments resampled and with sessions resampled).
Scripts that must have run before, in this order: analysis/01_load.py (writes the cache analysis/frames.pkl), analysis/03_sessions_offsets.py (writes the cache
  analysis/boot.pkl). Result files of other scripts are not needed; where they exist they are read for the printed checks only.
A Supplementary Table S4 and Note S2, paragraph "Ratio of the two N7520 coefficients": the coefficient fixed at zero, 0.011, ... 0.066 with all other parameters
  refitted. Rows "N7520-14.3 coefficient fixed at zero" and "fixed at 0.066" of Table S4 (error on the four held-out splits of Section 2.9, three coefficients);
  range of the in-sample root-mean-square error and of the error on held-out sessions over the seven values; change of the waist pitch and N7520-22.5 coefficients
  per step of 0.011; ratio of the two N7520 coefficients in the free fit (Note S2 and Section 3.5). The row of the proposed model and the two rows with the ratio
  fixed at 2.48 and at 1.55 (quoted in Section 3.7) are fitted again as a check; their sources are analysis/17_finalize_v2.py and
  analysis/37_fit_model_variants.py.                                                                                              -> n7520_fixed_coefficient.csv
B Supplementary Table S6, rows "Ratio of the N7520 coefficients fixed at 2.48" and "fixed at 1.55" (quoted in Section 3.4 and at the end of the same paragraph
  of Note S2): net power of the 57 two-arm gesture segments assigned to arms, waist and legs, with the method of part B of 34_review3_analyses.py. The row of the
  proposed model is repeated as a check.                                                                                          -> n7520_gesture_shares.csv
C Note S2, paragraph before Table S4: largest hip pitch torque in the squat segment, and the copper loss of the N7520-14.3 group in that segment with the
  coefficient of the proposed model and of the two fits with the ratio fixed. The segment contains a phase in the damping state (zero torque): 102 of the 270
  frames, the 38% of Note S2 (columns frames and frames_outside_damping_state). Both averages of Note S2 are written: over all frames of the segment (column
  loss_all_frames_W) and over the frames outside the damping state, the frames used for Supplementary Table S5 (column loss_frames_outside_damping_state_W).
  The loss is b times the sum of tau^2 over the five joints, as in Table S5 (analysis/26_review2_checks.py, part G);
  the columns "with_temperature_factor" include the factor k_j of Eq. (2).                                                        -> n7520_squat_loss.csv
D Section 2.5 and Note S2, last sentence before Table S4: reference structure (one coefficient per joint type, no temperature factor). 95% interval of every
  coefficient with segments resampled (300 replicates, seed and code of analysis/09_diagnostics.py, which wrote analysis/coef_table.csv) and with whole sessions
  resampled (500 replicates, seed and code of part 2 of analysis/24_revision_analyses.py, which does this for the proposed model), and the number of the 16
  copper-loss coefficients that are not identified under each scheme by the criterion of Section 2.8 (lower end of the interval above 2% of the value;
  columns identified_segment and identified_session).                                                                             -> reference_structure_session_bootstrap.csv
Values that differ from the print (numbers of this script with the released data)
1 Hip pitch coefficient of the reference structure, Note S2. The article prints a session-resampled interval of 0 to 0.023. The script gives 0 to 0.0239 (column
  session_hi), which prints as 0.024: one unit of the last digit. The upper end depends on the draws of the bootstrap; the script keeps the seed, the number of
  replicates and the order of the draws of 24_revision_analyses.py and does not look for a seed that gives the printed value.
No other value differs at the printed precision. Where two readings are possible, the article states them and the script gives the same numbers:
- Squat segment: Note S2 gives both averages, 2.6, 4.5 and 6.3 W over all frames (38% of them in the damping state) and 4.2, 7.2 and 10.0 W outside that state.
- Coefficients of the reference structure that are not identified: Section 2.5 gives both counts, four with segments resampled and six with sessions resampled.
- Hip yaw and waist yaw: Note S2 names the scheme: neither is identified with sessions resampled; with segments resampled waist yaw is identified, hip yaw not.
Usage: python 32_n7520_coefficient.py <project root>"""
import sys, os, json
import numpy as np, pandas as pd
ROOT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
import g1power as g
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)
df = g.load(ROOT)
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})                     # bounds of Section 2.8: driving coefficient one, braking coefficient at most one, copper-loss coefficients not negative
TYPE = [n.replace("left_", "").replace("right_", "") for n in g.JN]; gnames = list(g.ACT_GROUPS); GRP_OF = {t: gn for gn, types in g.ACT_GROUPS.items() for t in types}
XT16 = g.features(df, g.V2_SPEC); XT16.insert(0, "const", 1.0)                  # regressors of the proposed model before the coefficients are shared
X16 = g.features(df, dict(cu="type", mech="split")); X16.insert(0, "const", 1.0)  # reference structure: one coefficient per joint type, no temperature factor
meta_all, Xcat = g.bms_align(df, pd.concat([XT16, X16.add_suffix("@16")], axis=1)); k = (meta_all.fsm != 1).values; meta = meta_all[k]; Xc = Xcat[k]
Xf = g.tie_types(Xc[list(XT16.columns)]); Xf16 = Xc[[c + "@16" for c in X16.columns]].rename(columns=lambda c: c[:-3])
y = meta.P_bms.values; segid = meta.segid.values; boots = meta.boot.values; acts = meta.action.values
sess = np.array(sorted(set(boots))); rows_b = {b: np.where(boots == b)[0] for b in sess}
loco = meta.action.isin(g.LOCO).values; gest = ~meta.action.isin(g.LOCO + ["stand still", "squat"]).values
print("rows of the fit: %d, segments %d, sessions %d" % (len(y), meta.segid.nunique(), len(sess)))
def largest_difference(a, b): return float(np.max(np.abs(np.asarray(a, float) - np.asarray(b, float))))
def read_json(*path):
    f = os.path.join(ROOT, *path); return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else None

# ================================================================== A. coefficient of the N7520-14.3 group fixed (Supplementary Table S4, Note S2)
print("\n== A. N7520-14.3 coefficient fixed at a value or at a ratio to the N7520-22.5 coefficient, the other parameters refitted (Supplementary Table S4, Note S2) ==")
GEAR_RATIO_SQUARED = (22.5 / 14.3) ** 2                                         # one motor behind the two gear ratios; displayed as 2.48 (as in 37_fit_model_variants.py)
HEATING_RATE_RATIO = 1.55                                                       # ratio from the heating rates, Section 3.5: an input that defines the variant (entered as in 37_fit_model_variants.py), not recomputed here
STEP = 0.011; FIXED_VALUES = [round(STEP * i, 3) for i in range(7)]             # the values of Note S2: zero to 0.066 in steps of 0.011
def segment_error(resid, seg):
    e = pd.Series(resid).groupby(seg).mean().abs(); return float(e.mean()), float(e.max()), len(e)
def held_out_errors(design, kw):
    """Error of the segment-mean power on the four splits of Section 2.9 (mean absolute error, largest error, segments), as in 37_fit_model_variants.py"""
    out = {}
    for name, grp in (("held_out_session", boots), ("held_out_action_class", acts)):
        p, _ = g.lobo_cv(meta, design, y, grp, **kw); out[name] = segment_error(p - y, segid)
    for name, test in (("no_gestures_to_gestures", gest), ("no_locomotion_to_locomotion", loco)):
        c = g.fit_bounded(design[~test], y[~test], **kw); out[name] = segment_error(design[test].values @ c.values - y[test], segid[test])
    return out
rows, COEF = [], {}
def fit_variant(key, label, ratio=None, value=None):
    design, kw = Xf, KW
    if ratio is not None:                                                       # b14 = ratio * b22: one coefficient for the two groups (as in 37_fit_model_variants.py)
        design = Xf.copy(); design["cu_N7520_22"] = design["cu_N7520_22"] + ratio * design.pop("cu_N7520_14")
    if value is not None: kw = dict(fixed={"mech_pos": 1.0, "cu_N7520_14": value}, upper={"mech_neg": 1.0})
    c = g.fit_bounded(design, y, **kw); rmse = float(np.sqrt(np.mean((design.values @ c.values - y) ** 2)))
    if ratio is not None: c["cu_N7520_14"] = ratio * c["cu_N7520_22"]
    c = c.reindex(Xf.columns); COEF[key] = c; r = dict(variant=label, fixed_ratio_b_N7520_14_over_22=ratio, fixed_b_N7520_14=value)
    for name, (mae, mx, n) in held_out_errors(design, kw).items(): r[name + "_mae_W"] = mae; r[name + "_max_W"] = mx; r[name + "_segments"] = n
    r.update(b_N7520_14=c["cu_N7520_14"], b_N7520_22=c["cu_N7520_22"], b_waist_pitch=c["cu_waist_pitch"], ratio_b_N7520_14_over_22=c["cu_N7520_14"] / c["cu_N7520_22"], in_sample_rmse_W=rmse,
             P0_W=c["const"], braking_coefficient=c["mech_neg"], **{"b_" + gn: c["cu_" + gn] for gn in gnames if gn not in ("N7520_14", "N7520_22", "waist_pitch")})
    rows.append(r)
fit_variant("proposed", "proposed model, Eq. (2): coefficient free")
fit_variant("ratio_2p48", "ratio of the N7520 coefficients fixed at (22.5/14.3)^2 = %.4f" % GEAR_RATIO_SQUARED, ratio=GEAR_RATIO_SQUARED)
fit_variant("ratio_1p55", "ratio of the N7520 coefficients fixed at %.2f" % HEATING_RATE_RATIO, ratio=HEATING_RATE_RATIO)
for v in FIXED_VALUES: fit_variant("value_%.3f" % v, "N7520-14.3 coefficient fixed at %.3f" % v, value=v)
A = pd.DataFrame(rows); sw = A.fixed_b_N7520_14.notna()
A.loc[sw, "change_b_waist_pitch_from_previous_value"] = A.b_waist_pitch[sw].diff(); A.loc[sw, "change_b_N7520_22_from_previous_value"] = A.b_N7520_22[sw].diff()
short = {"held_out_session": "session", "held_out_action_class": "action class", "no_gestures_to_gestures": "no gestures", "no_locomotion_to_locomotion": "no locomotion"}
show = pd.DataFrame({"variant": A.variant, **{s: ["%.2f / %.1f" % v for v in zip(A[n + "_mae_W"], A[n + "_max_W"])] for n, s in short.items()},
                     "b N7520-14.3": A.b_N7520_14.round(4), "b N7520-22.5": A.b_N7520_22.round(4), "b waist pitch": A.b_waist_pitch.round(4), "RMSE in-sample": A.in_sample_rmse_W.round(3)})
print("segment-mean error on held-out data, mean absolute / largest (W); segments per split: %s" % ", ".join("%s %d" % (s, A[n + "_segments"].iloc[0]) for n, s in short.items())); print(show.to_string(index=False))
S = A[sw]; dw = S.change_b_waist_pitch_from_previous_value.dropna(); d22 = S.change_b_N7520_22_from_previous_value.dropna()
print("coefficient fixed at %.3f to %.3f: in-sample RMSE %.3f to %.3f W (free fit %.3f W); error on held-out sessions %.3f to %.3f W" % (
    S.fixed_b_N7520_14.min(), S.fixed_b_N7520_14.max(), S.in_sample_rmse_W.min(), S.in_sample_rmse_W.max(), A.in_sample_rmse_W.iloc[0], S.held_out_session_mae_W.min(), S.held_out_session_mae_W.max()))
print("change per step of %.3f: waist pitch coefficient %.5f (%.5f to %.5f over the six steps), N7520-22.5 coefficient %.5f (%.5f to %.5f)" % (STEP, dw.mean(), dw.min(), dw.max(), d22.mean(), d22.min(), d22.max()))
print("free fit: ratio of the N7520-14.3 to the N7520-22.5 coefficient %.3f" % A.ratio_b_N7520_14_over_22.iloc[0])
A.round(6).to_csv(os.path.join(HERE, "n7520_fixed_coefficient.csv"), index=False, encoding="utf-8-sig")
M = read_json("g1_power_model_v2.json")
if M: print("check: free fit against g1_power_model_v2.json, largest difference of a coefficient %.1e" % largest_difference([COEF["proposed"]["cu_" + gn] for gn in gnames], [M["b_group"][gn] for gn in gnames]))
for key, name in (("ratio_2p48", "g1_power_model_n7520_ratio_2p48.json"), ("ratio_1p55", "g1_power_model_n7520_ratio_1p55.json")):
    J = read_json("model_variants", name)
    if J:
        r = A.iloc[list(COEF).index(key)]; h = J["held_out_segment_mean_errors"]; pairs = (("held_out_session", "session"), ("held_out_action_class", "action_class"), ("no_gestures_to_gestures",) * 2, ("no_locomotion_to_locomotion",) * 2)
        print("check: %s against model_variants/%s, largest difference of a coefficient %.1e, of a held-out error %.1e W" % (key, name, largest_difference([COEF[key]["cu_" + gn] for gn in gnames], [J["b_group"][gn] for gn in gnames]),
              largest_difference([r[a + s] for a, _ in pairs for s in ("_mae_W", "_max_W")], [h[b_][s] for _, b_ in pairs for s in ("mae_W", "max_W")])))

# ================================================================== B. net power of the two-arm gestures with the ratio fixed (Supplementary Table S6, Section 3.4)
print("\n== B. net power of the two-arm gesture segments assigned to arms, waist and legs (Supplementary Table S6, rows with the ratio of the N7520 coefficients fixed) ==")
GEST = ["hands up", "heart", "high five", "hug", "reject", "shake hand", "xray"]
def phases(gg):
    """standing before the motion and static hold of a gesture segment: the rules of part B of 34_review3_analyses.py"""
    if len(gg) < 150 or (gg.fsm == 1).any(): return None, None
    dqa = gg[[f"dq{j}" for j in g.ARM]].abs().sum(axis=1).values; mv = np.where(dqa > 1.0)[0]; idx = np.arange(len(gg))
    if len(mv) == 0: return None, None
    hold = gg.arm_holding.fillna(False).astype(bool).values & (idx >= mv[0])
    if hold.sum() < 40: return None, None
    h0 = np.where(hold)[0][0]; h1 = np.where(hold)[0][-1]
    pre = (idx >= 8) & (idx < mv[0] - 5); hd = hold & (dqa < 0.6) & (idx >= h0 + 20) & (idx <= h1 - 3)
    if pre.sum() < 15 or hd.sum() < 20: return None, None
    return pre, hd
recs = []
for sid, gg in df[df.action.isin(GEST)].groupby("segid", sort=False):
    gg = gg.sort_values("t").reset_index(drop=True); pre, hd = phases(gg)
    if pre is None: continue
    Tg = gg[[f"T{j}" for j in range(29)]].values.astype(float); tq = gg[[f"tau{j}" for j in range(29)]].values.astype(float); t2T = tq ** 2 * (1.0 + g.ALPHA_CU * (Tg - Tg[:15].mean(0)))
    recs.append(dict(segid=sid, action=gg.action.iloc[0], meas=gg.P_bms.values[hd].mean() - gg.P_bms.values[pre].mean(), d=t2T[hd].mean(0) - t2T[pre].mean(0)))
P = pd.DataFrame(recs); D = np.array(P.d.tolist()); meas = P.meas.values
by_group = lambda c: np.array([c["cu_" + GRP_OF[t]] for t in TYPE])
bj = by_group(COEF["proposed"]); weak = pd.DataFrame({"a": P.action, "l": (D * bj)[:, 15:22].sum(1), "r": (D * bj)[:, 22:29].sum(1)}).groupby("a").mean()
weak = weak.min(axis=1) / weak.sum(axis=1); TWO = weak.index[weak >= 0.25].tolist(); two = P.action.isin(TWO).values      # two-arm gesture: the weaker arm carries at least a quarter of the copper loss of the arms (proposed model)
print("net-power set: %d segments; two-arm gestures %s: %d segments, measured net power %.1f W" % (len(P), TWO, int(two.sum()), meas[two].mean()))
def decomp(label, bvec):
    c = D[two] * bvec; a_, w_, l_ = c[:, g.ARM].sum(1), c[:, g.WAIST].sum(1), c[:, g.LEG].sum(1)
    return dict(variant=label, segments=int(two.sum()), arms=a_.mean(), waist=w_.mean(), legs=l_.mean(), model_total=(a_ + w_ + l_).mean(), measured=meas[two].mean(),
                share_of_measured=100 * (w_ + l_).sum() / meas[two].sum(), share_of_model_total=100 * (w_ + l_).sum() / (a_ + w_ + l_).sum())
B = pd.DataFrame([decomp("proposed model, all data", bj), decomp("ratio of the N7520 coefficients fixed at %.4f, all data" % GEAR_RATIO_SQUARED, by_group(COEF["ratio_2p48"])),
                  decomp("ratio of the N7520 coefficients fixed at %.2f, all data" % HEATING_RATE_RATIO, by_group(COEF["ratio_1p55"]))])
B["waist_minus_proposed"] = B.waist - B.waist.iloc[0]; B["legs_minus_proposed"] = B.legs - B.legs.iloc[0]
print(B.round(2).to_string(index=False)); B.round(3).to_csv(os.path.join(HERE, "n7520_gesture_shares.csv"), index=False, encoding="utf-8-sig")
f = os.path.join(HERE, "review3_share_variants.csv")
if os.path.exists(f):
    ref = pd.read_csv(f).iloc[0]; print("check: row of the proposed model against the first row of review3_share_variants.csv, largest difference %.4f W" % largest_difference(B.loc[0, ["arms", "waist", "legs", "measured"]], ref[["arms", "waist", "legs", "measured"]]))

# ================================================================== C. squat segment (Note S2, paragraph before Table S4)
print("\n== C. copper loss of the N7520-14.3 group in the squat segment (Note S2) ==")
tau, dq, T = g.arrays(df); segi = df.groupby("segid", sort=False).cumcount().values
T0 = pd.DataFrame(np.where((segi < 15)[:, None], T, np.nan)).groupby(df.segid.values).transform("mean").values      # temperature reference of Section 2.6, as in g1power.features
J14 = [j for j, t in enumerate(TYPE) if GRP_OF[t] == "N7520_14"]; idx_of = lambda t: [j for j, tt in enumerate(TYPE) if tt == t]
t2 = (tau[:, J14] ** 2).sum(1); t2k = (tau[:, J14] ** 2 * (1.0 + g.ALPHA_CU * (T[:, J14] - T0[:, J14]))).sum(1)
rows = []
for sid in pd.unique(df.segid[df.action == "squat"]):
    m = (df.segid == sid).values; drv = m & (df.fsm != 1).values
    info = dict(segment=sid, frames=int(m.sum()), frames_outside_damping_state=int(drv.sum()), duration_s=float(df.t.values[m].max() - df.t.values[m].min()),
                **{"largest_abs_torque_%s_Nm" % t: float(np.abs(tau[m][:, idx_of(t)]).max()) for t in g.ACT_GROUPS["N7520_14"]})
    print("%s: %d frames over %.1f s, %d outside the damping state; largest torque: %s" % (sid, info["frames"], info["duration_s"], info["frames_outside_damping_state"],
          ", ".join("%s %.1f N*m" % (t.replace("_", " "), info["largest_abs_torque_%s_Nm" % t]) for t in g.ACT_GROUPS["N7520_14"])))
    for key, label in (("proposed", "proposed model (coefficient free)"), ("ratio_1p55", "ratio fixed at %.2f" % HEATING_RATE_RATIO), ("ratio_2p48", "ratio fixed at %.4f" % GEAR_RATIO_SQUARED)):
        b = COEF[key]["cu_N7520_14"]
        rows.append(dict(coefficient_set=label, b_N7520_14=b, loss_all_frames_W=b * t2[m].mean(), loss_frames_outside_damping_state_W=b * t2[drv].mean(), loss_all_frames_with_temperature_factor_W=b * t2k[m].mean(),
                         loss_frames_outside_damping_state_with_temperature_factor_W=b * t2k[drv].mean(), largest_loss_of_a_frame_W=b * t2[m].max(), **info))
Cq = pd.DataFrame(rows); print(Cq[["coefficient_set", "b_N7520_14", "loss_all_frames_W", "loss_frames_outside_damping_state_W", "loss_all_frames_with_temperature_factor_W", "largest_loss_of_a_frame_W"]].round(4).to_string(index=False))
Cq.round({c: 6 if c == "b_N7520_14" else 4 for c in Cq.columns}).to_csv(os.path.join(HERE, "n7520_squat_loss.csv"), index=False, encoding="utf-8-sig")      # the coefficient with six decimals, as in n7520_fixed_coefficient.csv

# ================================================================== D. reference structure: intervals with segments and with sessions resampled (Section 2.5, Note S2)
print("\n== D. reference structure (one coefficient per joint type): 95% intervals with segments resampled (300) and with whole sessions resampled (500) ==")
def segment_bootstrap(Xsrc, n=300, seed=0):
    """resampling of whole segments: replicates, seed and order of the draws of 09_diagnostics.py (part 1), which wrote analysis/coef_table.csv"""
    rng = np.random.default_rng(seed); useg = pd.unique(segid); idx_by = {s: np.where(segid == s)[0] for s in useg}; out = []
    for _ in range(n):
        ii = np.concatenate([idx_by[s] for s in rng.choice(useg, len(useg), replace=True)]); out.append(g.fit_bounded(Xsrc.iloc[ii], y[ii], **KW))
    return pd.DataFrame(out)
def session_bootstrap(Xsrc, n=500, seed=7):
    """resampling of whole sessions: replicates, seed and order of the draws of 24_revision_analyses.py (part 2)"""
    rng = np.random.default_rng(seed); Xr = Xsrc.reset_index(drop=True); out = []
    for _ in range(n):
        ii = np.concatenate([rows_b[b] for b in rng.choice(sess, len(sess))]); out.append(g.fit_bounded(Xr.iloc[ii], y[ii], **KW))
    return pd.DataFrame(out)
def identified(c, lo): return bool(c > 0 and lo > 0.02 * c)                     # Section 2.8; the rule of conf() in 11_finalize.py and 17_finalize_v2.py
c16 = g.fit_bounded(Xf16, y, **KW); Bseg = segment_bootstrap(Xf16); Bses = session_bootstrap(Xf16); CU16 = [c for c in Xf16.columns if c.startswith("cu_")]
R = pd.DataFrame({"coef": c16, "segment_lo": Bseg.quantile(.025), "segment_hi": Bseg.quantile(.975), "session_lo": Bses.quantile(.025), "session_hi": Bses.quantile(.975)})
R["width_ratio"] = (R.session_hi - R.session_lo) / (R.segment_hi - R.segment_lo).replace(0, np.nan)
R["segment_share_of_replicates_at_zero"] = (Bseg <= 0).mean(); R["session_share_of_replicates_at_zero"] = (Bses <= 0).mean()
for scheme in ("segment", "session"): R["identified_" + scheme] = pd.Series({c: identified(R.coef[c], R[scheme + "_lo"][c]) for c in CU16 + ["mech_neg"]})
R.loc[["const", "mech_pos"], ["segment_share_of_replicates_at_zero", "session_share_of_replicates_at_zero"]] = np.nan
R.index.name = "coefficient"; print(R.round(5).to_string()); R.round(5).to_csv(os.path.join(HERE, "reference_structure_session_bootstrap.csv"), encoding="utf-8-sig")
for scheme in ("segment", "session"):
    nid = [c[3:] for c in CU16 if not R["identified_" + scheme][c]]; print("%ss resampled: %d of the %d copper-loss coefficients not identified (%s)" % (scheme, len(nid), len(CU16), ", ".join(nid)))
for t in g.ACT_GROUPS["N7520_14"]:
    r = R.loc["cu_" + t]; print("%-9s coefficient %.4f; segments resampled %.4f to %.4f; sessions resampled %.4f to %.4f" % (t.replace("_", " "), r.coef, r.segment_lo, r.segment_hi, r.session_lo, r.session_hi))
f = os.path.join(ROOT, "analysis", "coef_table.csv")
if os.path.exists(f):
    ct = pd.read_csv(f, index_col=0).reindex(R.index); print("check: against analysis/coef_table.csv (09_diagnostics.py), largest difference: coefficient %.1e, ends of the segment-resampled interval %.1e" % (
        largest_difference(R.coef, ct.coef), max(largest_difference(R.segment_lo, ct["bs_2.5%"]), largest_difference(R.segment_hi, ct["bs_97.5%"]))))
f = os.path.join(ROOT, "analysis", "rev_coef_session_bootstrap.csv")
if os.path.exists(f):
    rc = pd.read_csv(f, index_col=0); B10 = session_bootstrap(Xf)
    print("check: the same session resampling applied to the proposed model against analysis/rev_coef_session_bootstrap.csv (24_revision_analyses.py, five decimals), largest difference of an interval end: %.1e" % max(
        largest_difference(B10.quantile(.025).reindex(rc.index), rc.session_lo), largest_difference(B10.quantile(.975).reindex(rc.index), rc.session_hi)))
