"""Actuator-level summary of the proposed power model: the fitted coefficients in the terms of the single actuator, with the thermal, load, standing and zero-torque
quantities that belong to them. Existing data only.

What the script computes, and the result file of each part (all written into the folder of this script, CSV, UTF-8 without byte-order mark, line feed):
A actuator_coefficients.csv      One row per coefficient set and coefficient group of Table 1 / Table 3: actuator model, gear ratio n, the fitted coefficient b with its two
                                 95% intervals (whole segments resampled, whole sessions resampled), and for the four groups with one actuator per joint the motor-side
                                 value b n^2 (the quantity R/Kt^2 if b is read as the loss of a winding with resistance R behind the torque constant Kt), the motor
                                 constant Km = 1/(n sqrt(b)) and the joint torque at which one joint dissipates 1 W, 1/sqrt(b). Three coefficient sets: the proposed model
                                 with all coefficients free (Table 3), and the two sets with the ratio of the N7520-14.3 to the N7520-22.5 coefficient fixed
                                 (model_variants/, Supplementary Table S4), for which the two intervals are computed here in the same way.
B parallel_mechanism_coefficients.csv   The ankle and the waist roll/pitch mechanism (two N5020-16 actuators per joint pair), with what Sections 2.4 and 3.1 define: the two
                                 joint-space coefficients b_p and b_r; the coefficient b_m of a single motor, which Section 3.1 takes from the arm joints, with its
                                 motor-side value and motor constant; the linkage ratios alpha = sqrt(b / (2 b_m)) and the joint torque per unit of summed motor torque
                                 1/(2 alpha), in pitch and in roll; the coefficient 2 sqrt(b_p b_r) of the loss difference between the two motors. The ratio
                                 alpha_r/alpha_p = sqrt(b_r/b_p) is added because it follows from the two fitted coefficients alone. No other definition is used.
C actuator_heating_coefficients.csv, actuator_heating_ratios.csv, actuator_temperatures.csv   Heating coefficient a of Eq. (5) per actuator group with its two 95% intervals
                                 (whole segments resampled, whole sessions resampled), its inverse 1/a (J/K), R2 and the number of joint-segments, for each of the three
                                 coefficient sets; for the two waist motors also with the loss of the single motor (product term of Section 2.4 with a free coefficient).
                                 Two ratios, each with both intervals: the heating slope per unit of mean squared torque of the N7520-14.3 group over that of the
                                 N7520-22.5 group (Eq. (5) with the mean squared torque in place of the modelled loss, as part B of 41_thermal_statistics.py; it does
                                 not depend on the coefficient set), and the heating coefficient of the single waist motors over that of the arm joints, for each
                                 coefficient set; with the median over the session resamples and, for the first ratio, the share of the session resamples in which it
                                 lies below the ratio of the two N7520 coefficients b of the proposed model and below the ratio of the first fixed-ratio set.
                                 Per group of motors: the highest reported temperature in the data with the joint and the segment in which it is first reached, the
                                 number of segments in which it is reached and their sessions, the highest mean temperature of a segment, and the range of the
                                 temperatures at the start of a segment (mean over the first 15 frames, the reference of Section 2.6).
D actuator_load.csv              Per coefficient group, over all frames outside the damping state as in Supplementary Table S5: root-mean-square, 99th percentile and
                                 largest absolute joint torque, root-mean-square and 99th percentile of the velocity, mean and 99th percentile of the copper loss of the
                                 group, and the copper loss of one joint at the root-mean-square torque and at the 99th percentile of the torque (b tau^2), for each
                                 coefficient set, with the interval ends of b carried through.
E ankle_motor_loss_division.csv  The two motors of an ankle: pitch and roll torque (mean and root-mean-square), the pitch term, the roll term and the product term of the
                                 loss, the loss of each motor, the loss per motor under an equal split and without the roll torque, the constant pitch and roll torque
                                 that give the same division, and the torque of each motor if b_m is that of the arm joints. First set of segments: those of Section 3.5
                                 in which a motor of the left ankle is above 80 degC on average (whole segments, as there). Further sets: the standing phases of the deep
                                 and of the shallow stance of Section 3.6. Coefficients of the proposed model.
F standing_loss_by_group.csv, standing_segments_by_session.csv   Standing with the arms down, robot B, the two stances of Section 3.6: modelled copper loss by group (ankle
                                 mechanisms, hip roll and knee, hip pitch with hip yaw and waist yaw, waist mechanism, arm joints, wrists), mechanical term, constant
                                 term, model total, measured power and what the model leaves, for each coefficient set; the difference between the stances with the
                                 interval that follows from the bootstrap coefficient sets, and its share of the measured difference. The second file gives the segments
                                 of each stance by session with measured and modelled power.
G zero_torque_budget.csv         Zero-torque tests of Supplementary Note S1 (robot B): power reported by the battery management system (BMS) and by the main board in the
                                 zero-torque state, their difference, the part of the constant term P0 that passes the main-board sensor (in W, in per cent of P0 and
                                 per actuator), the response of both sensors to the load of the onboard computer, and, from the recording sessions, the damping state of
                                 robot A and the constant term minus the observed offset of each session.

Scripts that must have run before:
  analysis/01_load.py and analysis/03_sessions_offsets.py (they write the caches analysis/frames.pkl and analysis/boot.pkl);
  analysis/17_finalize_v2.py (g1_power_model_v2.json) and analysis/37_fit_model_variants.py (the two fixed-ratio files in model_variants/, from which the two ratios are read);
  analysis_supplementary/28_orin_load_test.py, 29_cold_restart_test.py and 30_battery_and_voltage_tests.py (the four tables of the zero-torque tests, part G).
  All of these result files are part of the package, so with the released package the two cache scripts are enough.
  Read for printed checks or for extra rows only, where they exist: analysis/v2_coef_table.csv (script 17), analysis/rev_coef_session_bootstrap.csv (24),
  analysis/f2_thermal_fit.csv (18, F2), analysis/heating_rate_fits.csv and analysis/n7520_heating_ratio.csv (41), analysis/rev2_excitation.csv (26),
  analysis/paper_fig7_stance_summary.csv (20) and analysis/session_offsets.csv (43; last rows of part G).
Run from the package folder: python analysis/44_actuator_summary.py .

Conventions. They are those of the existing scripts; where there was a choice it is stated here.
- Rows of the fit, bounds and coefficient groups as in 17_finalize_v2.py (g1power.bms_align, frames in the damping state left out). The three coefficient sets are refitted here
  and compared on the console with the stored files; the fixed-ratio sets are fitted as in 37_fit_model_variants.py, with the ratio read from the stored file.
- Intervals of b: 300 resamples of whole segments with the generator of 17_finalize_v2.py (seed 1) and 500 resamples of whole sessions with that of 24_revision_analyses.py
  (seed 7), 2.5% and 97.5% quantiles; for the proposed model these are the intervals of Table 3. For each fixed-ratio set the generators are started again with the same
  seeds, so all three sets use the same resampled segments and sessions.
- Interval ends of b n^2, of Km, of 1/sqrt(b) and of the loss at a given torque are the interval ends of b carried through the formula (all are monotonic in b). Interval ends
  of the quantities of part B that combine two coefficients, and of the differences of part F, are quantiles over the same bootstrap coefficient sets.
- Gear ratios and actuator models are those of Table 1 (the number after the hyphen of the model name). They are specifications and are entered in ACTUATOR below.
- Eq. (5) as in 18_innovation_checks.py (F2): segments with at least 120 frames; heating rate from the means of the first and the last 20 frames; loss = b times the mean squared
  torque; the two motors of a parallel pair get half of the loss of the pair; interval from 200 resamples of whole segments, one generator with seed 0 through the groups in
  the order of F2. For the proposed model this reproduces analysis/f2_thermal_fit.csv. Single motors of the waist as in 41_thermal_statistics.py (part A), generator with
  seed 0, 200 resamples. The interval ends of 1/a are the inverted interval ends of a. For the fixed-ratio sets only the modelled loss changes.
- Second interval of a, whole sessions resampled: the sessions of the segments of Eq. (5) are drawn with replacement and every segment of a drawn session is kept; 500 resamples
  from one generator with seed 7, 2.5% and 97.5% quantiles, as for the intervals of b (where these segments come from all sessions of the fit, which the console states,
  resample k holds the sessions of resample k of b). The resamples are drawn once and serve every group, every coefficient set and both ratios. As with segments resampled,
  only the regression of Eq. (5) is repeated: b is that of the fit on all data and, for the single waist motors, the sign of the product term is that found on all segments.
  A resample in which the regression of a group cannot be fitted (fewer rows than coefficients, or regressors that are not independent) is left out for that group and counted
  in the column session_resamples_without_fit. The ends of 1/a are the inverted ends of a; where the lower end of a is zero or negative, 1/a has no upper end and the field
  is left empty.
- Ratios of part C. Ratio of the N7520 slopes as defined in 41_thermal_statistics.py (part B): slope of the heating rate on the mean squared torque in Eq. (5), the mean
  temperature and the constant kept, joints of a group pooled, 14.3 over 22.5; segments resampled as there (generator with seed 0, 200 resamples, the same resampled segments
  for both groups), which reproduces analysis/n7520_heating_ratio.csv. Ratio of the heating coefficients, single waist motors over arm joints: the same 200 resampled segments
  for both regressions; they are those of the interval of the single waist motors. Sessions resampled: the 500 resamples of the previous paragraph, the same for numerator and
  denominator. In a resample in which the denominator is zero or negative the ratio is not bounded: the resample is counted as lying above every value (the quotient is
  negative or undefined there and does not stand for a small ratio), the columns that end in _not_bounded give the number of such resamples, and a quantile that reaches
  them is left empty.
  Where the denominator is positive in every resample, the quantiles are those of the quotient, as in 41_thermal_statistics.py. A share "below" a value is given in per cent
  of the session resamples with a fit; the two values are computed here (ratio of the two N7520 coefficients b of the proposed model, and the ratio of the first fixed-ratio
  set as read from its file).
- Temperatures: all frames of all segments (the damping state included). The parallel pairs are listed as motors, because the two reported temperatures belong to the two motors;
  a "channel" is the joint name under which a temperature is reported, and for a parallel pair it names one of the two motors and not a joint coordinate. The segment named
  for the highest temperature of a group is the first in time in which it is reported; the number of segments counts every segment in which a channel of the group reports
  this temperature in at least one frame, and the sessions of these segments are listed in ascending order, each session once.
- Columns that end in _lo_segments, _hi_segments, _lo_sessions and _hi_sessions hold the ends of the 95% interval with segments and with sessions resampled. In
  actuator_heating_coefficients.csv the columns heating_coefficient_lo, heating_coefficient_hi, heat_capacity_lo and heat_capacity_hi, without such an ending, hold the
  interval with segments resampled.
- Part D: frames, torque and copper loss as in part G of 26_review2_checks.py (no temperature factor). "One joint" of a parallel group is one joint-space coordinate, that is
  the two motors together.
- Part E: the motor that gets the plus sign of the product term is found from the data as in 41_thermal_statistics.py (slope of the temperature difference of the two motors
  against the product term, robot B without locomotion, segments with at least 120 frames), one sign per ankle. The "constant torques that give the same division" solve
  b_p tau_p^2 + b_r tau_r^2 = sum and 2 sqrt(b_p b_r) |tau_p tau_r| = difference of the two mean losses (of the two solutions, the one in which the larger of the two
  terms is the one that is larger in the data); they differ from the measured means because the torques vary within and between the segments. The loss without roll
  torque is given both ways: half the pitch term of the data, and half of b_p times the squared constant pitch torque.
- Part F: standing frames, segments and stances as in the last block of 20_paper_figures.py (sum of the absolute joint velocities below 0.5 rad/s, not in the damping state,
  arm copper loss of the proposed model below 3 W, at least 20 such frames in the segment, deep stance if the mean ankle pitch angle is below -0.2 rad; a stance value is the
  mean over the segments of the segment means). The frames are selected once, with the coefficients of the proposed model, for all three coefficient sets. Main columns: copper
  loss b tau^2 without the temperature factor (k_j = 1), as in Section 3.6; the columns that end in "_with_temperature_factor" include k_j of Eq. (2). The measured power is
  the BMS reading of the frame and the model is evaluated at the frame, without the sensor response.
- Part G: tables of scripts 28 to 30 (means of each recording after the first 5 s). A recording is in the shifted power-on state when the main-board voltage reads less than
  0.06 V below the BMS voltage, as in 33_offset_model_and_power_model_check.py. Main values: the recordings made with the battery pack of test (iv) in the normal power-on
  state; test (ii) used the same pack, and of test (iii) the recording with that pack is taken. The main-board power is the product of the main-board voltage and current.
  "Passes the main-board sensor" means: is contained in the main-board power. What is supplied through that sensor besides the drives of the actuators is not documented.
No result of the article is entered in the code: the constants below are the gear ratios of the actuators and the selection rules and seeds of the existing scripts.
Random numbers come from generators with fixed seeds only, so two runs write identical files."""
import sys, os, json
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g1power as g
ROOT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(ROOT, "analysis"); SUP = os.path.join(ROOT, "analysis_supplementary")
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)

# ---------------------------------------------------------------- inputs that are specifications or conventions of the existing scripts, not results
ACTUATOR = {"N7520_14": ("N7520-14.3", 14.3), "N7520_22": ("N7520-22.5", 22.5), "ankle_pitch": ("N5020-16", 16.0), "ankle_roll": ("N5020-16", 16.0), "waist_roll": ("N5020-16", 16.0),
            "waist_pitch": ("N5020-16", 16.0), "N5020_arm": ("N5020-16", 16.0), "W4010": ("W4010-25", 25.0)}                # actuator model and gear ratio of each coefficient group (Table 1)
LABEL = {"N7520_14": "N7520-14.3", "N7520_22": "N7520-22.5", "ankle_pitch": "ankle pitch", "ankle_roll": "ankle roll", "waist_roll": "waist roll", "waist_pitch": "waist pitch",
         "N5020_arm": "N5020 arm", "W4010": "W4010"}                                                                         # names of the groups as in Table 3
MECHANISMS = {"ankle": ("ankle_pitch", "ankle_roll"), "waist": ("waist_pitch", "waist_roll")}                                 # parallel mechanisms: (pitch group, roll group)
SINGLE_MOTOR_GROUP = "N5020_arm"                                 # Section 3.1 takes the coefficient of a single motor of the parallel mechanisms from the arm joints (same actuator model)
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})      # bounds of Section 2.8
N_SEG, SEED_SEG, N_SES, SEED_SES = 300, 1, 500, 7                # resampling of segments (17_finalize_v2.py) and of sessions (24_revision_analyses.py); the sessions also for Eq. (5), part C
N_HEAT, SEED_HEAT, MIN_FRAMES, WINDOW = 200, 0, 120, 20          # Eq. (5) as in 18_innovation_checks.py (F2)
T_HOT = 80.0                                                     # degC; the segments of Section 3.5 in which an ankle motor is above this on average (as 41_thermal_statistics.py)
QUIET_SPEED, ARM_LOSS_MAX, MIN_QUIET, DEEP_BELOW = 0.5, 3.0, 20, -0.2      # standing phases and stance as in 20_paper_figures.py (rad/s, W, frames, rad)
SHIFTED_BELOW = 0.06                                             # V; power-on state of the main-board reading as in 33_offset_model_and_power_model_check.py
Q = [.025, .975]

def save(tab, name):
    tab.to_csv(os.path.join(HERE, name), index=False, encoding="utf-8", lineterminator="\n", float_format="%.6g"); return tab
def read_csv(folder, name, **kw):
    f = os.path.join(folder, name); return pd.read_csv(f, **kw) if os.path.exists(f) else None
def read_json(*path):
    return json.load(open(os.path.join(ROOT, *path), encoding="utf-8"))
def largest_difference(a, b): return float(np.nanmax(np.abs(np.asarray(a, float) - np.asarray(b, float))))
def heading(text): print("\n" + "=" * 150 + "\n" + text + "\n" + "=" * 150)

# ---------------------------------------------------------------- data, rows of the fit, the three coefficient sets with their bootstrap sets
df = g.load(ROOT)
tau, dq, T = g.arrays(df)
TYPE = [n.replace("left_", "").replace("right_", "") for n in g.JN]; GN = list(g.ACT_GROUPS); CU = ["cu_" + gn for gn in GN]
JOINTS_OF = {gn: [j for j, t in enumerate(TYPE) if t in types] for gn, types in g.ACT_GROUPS.items()}
GRP_OF = {t: gn for gn, types in g.ACT_GROUPS.items() for t in types}
segv = df.segid.values; segi = df.groupby("segid", sort=False).cumcount().values
T0 = pd.DataFrame(np.where((segi < 15)[:, None], T, np.nan)).groupby(segv).transform("mean").values          # temperature at the start of the segment (reference of Section 2.6)
KJ = 1.0 + g.ALPHA_CU * (T - T0)                                                                             # temperature factor of Eq. (2)
X = g.features(df, g.V2_SPEC); X.insert(0, "const", 1.0); X = g.tie_types(X)
meta_all, Xf_all = g.bms_align(df, X); keep = (meta_all.fsm != 1).values
meta = meta_all[keep]; Xf = Xf_all[keep].reset_index(drop=True); y = meta.P_bms.values; segid = meta.segid.values; boots = meta.boot.values
print("rows of the fit: %d, segments: %d, sessions: %d" % (len(y), meta.segid.nunique(), meta.boot.nunique()))

def design(ratio):
    """Regressors of Eq. (2); with a ratio, b(N7520-14.3) = ratio * b(N7520-22.5) and the two columns are merged (as 37_fit_model_variants.py)."""
    if ratio is None: return Xf
    D = Xf.copy(); D["cu_N7520_22"] += ratio * D.pop("cu_N7520_14"); return D
def complete(c, ratio):
    """Coefficient of the N7520-14.3 group of a fixed-ratio fit; c is one coefficient set or a table of sets."""
    if ratio is not None: c = c.copy(); c["cu_N7520_14"] = ratio * c["cu_N7520_22"]
    return c[list(Xf.columns)]
def resample(D, units, seed, n):
    """Coefficient sets from n resamples of whole units (segments or sessions), as in 17_finalize_v2.py and 24_revision_analyses.py."""
    rng = np.random.default_rng(seed); pool = np.array(sorted(set(units))); rows = {u: np.where(units == u)[0] for u in pool}; out = []
    for _ in range(n):
        idx = np.concatenate([rows[u] for u in rng.choice(pool, len(pool))]); out.append(g.fit_bounded(D.iloc[idx], y[idx], **KW))
    return pd.DataFrame(out)

M = read_json("g1_power_model_v2.json")
VARIANT_FILES = [("ratio_2p48", "g1_power_model_n7520_ratio_2p48.json"), ("ratio_1p55", "g1_power_model_n7520_ratio_1p55.json")]
SETS = {"free": dict(label="proposed model, all coefficients free (Table 3)", ratio=None, stored=M)}
for key, fname in VARIANT_FILES:
    V = read_json("model_variants", fname); r = float(V["fixed_ratio_b_N7520_14_over_22"])
    SETS[key] = dict(label="ratio of the N7520-14.3 to the N7520-22.5 coefficient fixed at %.4g" % r, ratio=r, stored=V)
heading("Coefficient sets: fit on all data, %d resamples of segments (seed %d), %d resamples of sessions (seed %d)" % (N_SEG, SEED_SEG, N_SES, SEED_SES))
for key, S in SETS.items():
    D = design(S["ratio"])
    S["coef"] = complete(g.fit_bounded(D, y, **KW), S["ratio"])
    S["seg"] = complete(resample(D, segid, SEED_SEG, N_SEG), S["ratio"]); S["ses"] = complete(resample(D, boots, SEED_SES, N_SES), S["ratio"])
    S["lo_seg"], S["hi_seg"] = S["seg"].quantile(Q[0]), S["seg"].quantile(Q[1]); S["lo_ses"], S["hi_ses"] = S["ses"].quantile(Q[0]), S["ses"].quantile(Q[1])
    S["bj"] = np.array([S["coef"]["cu_" + GRP_OF[t]] for t in TYPE])                                          # coefficient of every joint
    st = pd.Series({"const": S["stored"]["P0"], **{"cu_" + gn: S["stored"]["b_group"][gn] for gn in GN}, "mech_neg": S["stored"]["eta_regen"]})
    print("%-11s %s" % (key, S["label"]))
    print("            P0 %.2f W, braking coefficient %.3f; refit against the stored coefficient file: largest relative difference %.1e" % (
        S["coef"]["const"], S["coef"]["mech_neg"], float((S["coef"][st.index] / st - 1).abs().max())))
F = SETS["free"]
ct = read_csv(A, "v2_coef_table.csv", index_col=0); sb = read_csv(A, "rev_coef_session_bootstrap.csv", index_col=0); par = ["const"] + CU + ["mech_neg"]
if ct is not None: print("check, proposed model: interval ends with segments resampled against analysis/v2_coef_table.csv (five decimals): largest difference %.1e" % max(
    largest_difference(F["lo_seg"][par], ct.lo[par]), largest_difference(F["hi_seg"][par], ct.hi[par])))
if sb is not None: print("check, proposed model: interval ends with sessions resampled against analysis/rev_coef_session_bootstrap.csv (five decimals): largest difference %.1e" % max(
    largest_difference(F["lo_ses"][par], sb.session_lo[par]), largest_difference(F["hi_ses"][par], sb.session_hi[par])))

# ================================================================== A. coefficients per actuator model
heading("A. Coefficient b, motor-side value b n^2 and motor constant Km = 1/(n sqrt(b)) per coefficient group        -> actuator_coefficients.csv")
PARALLEL_GROUPS = [gn for pr in MECHANISMS.values() for gn in pr]
rows = []
for key, S in SETS.items():
    for gn in GN:
        c = "cu_" + gn; model, n = ACTUATOR[gn]; b = S["coef"][c]; ends = dict(lo_segments=S["lo_seg"][c], hi_segments=S["hi_seg"][c], lo_sessions=S["lo_ses"][c], hi_sessions=S["hi_ses"][c])
        r = dict(coefficient_set=S["label"], group=LABEL[gn], actuator_model=model, gear_ratio=n,
                 drive="two actuators per joint pair, parallel linkage" if gn in PARALLEL_GROUPS else "one actuator per joint",
                 joint_types=", ".join(t.replace("_", " ") for t in g.ACT_GROUPS[gn]), joints=len(JOINTS_OF[gn]), b_W_per_N2m2=b, **{"b_" + k_: v for k_, v in ends.items()})
        single = gn not in PARALLEL_GROUPS                                                                    # b n^2 and Km are properties of one actuator; not defined for a joint-space coefficient
        r["b_times_gear_ratio_squared_W_per_N2m2"] = b * n ** 2 if single else np.nan
        for k_, v in ends.items(): r["b_times_gear_ratio_squared_" + k_] = v * n ** 2 if single else np.nan
        r["motor_constant_Km_Nm_per_sqrtW"] = 1 / (n * np.sqrt(b)) if single else np.nan
        for k_, v in ends.items():                                                                           # Km falls when b rises: the lower end of Km belongs to the upper end of b
            r["motor_constant_Km_" + k_.replace("lo_", "LOW").replace("hi_", "lo_").replace("LOW", "hi_")] = 1 / (n * np.sqrt(v)) if single else np.nan
        r["joint_torque_at_1_W_Nm"] = 1 / np.sqrt(b)
        for k_, v in ends.items(): r["joint_torque_at_1_W_" + k_.replace("lo_", "LOW").replace("hi_", "lo_").replace("LOW", "hi_")] = 1 / np.sqrt(v)
        rows.append(r)
AC = pd.DataFrame(rows)
order = ["coefficient_set", "group", "actuator_model", "gear_ratio", "drive", "joint_types", "joints", "b_W_per_N2m2", "b_lo_segments", "b_hi_segments", "b_lo_sessions", "b_hi_sessions"]
for q in ["b_times_gear_ratio_squared", "motor_constant_Km", "joint_torque_at_1_W"]:
    order += [c for c in AC.columns if c.startswith(q) and "_lo_" not in c and "_hi_" not in c] + [q + s for s in ["_lo_segments", "_hi_segments", "_lo_sessions", "_hi_sessions"]]
AC = save(AC[order], "actuator_coefficients.csv")
print("b in W N^-2 m^-2 at the joint; b n^2 in W N^-2 m^-2 at the motor shaft (= R/Kt^2 in ohm A^2 N^-2 m^-2 for a winding loss); Km in N m per square root of watt.")
print("Intervals: [segments resampled] and {sessions resampled}. b n^2 and Km are given for the groups with one actuator per joint.")
for key, S in SETS.items():
    print("\n  " + S["label"]); x = AC[AC.coefficient_set == S["label"]]
    print("  %-12s %-11s %5s  %-38s %-31s %-38s" % ("group", "actuator", "n", "b", "b n^2", "Km"))
    for r in x.itertuples():
        s_b = "%.4f [%.4f-%.4f] {%.4f-%.4f}" % (r.b_W_per_N2m2, r.b_lo_segments, r.b_hi_segments, r.b_lo_sessions, r.b_hi_sessions)
        if np.isnan(r.motor_constant_Km_Nm_per_sqrtW): s_n = s_k = "(joint-space coefficient, see part B)"
        else:
            s_n = "%.4g [%.3g-%.3g] {%.3g-%.3g}" % (r.b_times_gear_ratio_squared_W_per_N2m2, r.b_times_gear_ratio_squared_lo_segments, r.b_times_gear_ratio_squared_hi_segments,
                                                   r.b_times_gear_ratio_squared_lo_sessions, r.b_times_gear_ratio_squared_hi_sessions)
            s_k = "%.4f [%.4f-%.4f] {%.4f-%.4f}" % (r.motor_constant_Km_Nm_per_sqrtW, r.motor_constant_Km_lo_segments, r.motor_constant_Km_hi_segments, r.motor_constant_Km_lo_sessions, r.motor_constant_Km_hi_sessions)
        print("  %-12s %-11s %5.1f  %-38s %-31s %-38s" % (r.group, r.actuator_model, r.gear_ratio, s_b, s_n, s_k))
    c = S["coef"]; n14, n22 = ACTUATOR["N7520_14"][1], ACTUATOR["N7520_22"][1]
    print("  the two N7520 variants: ratio of b %.3f; ratio of the motor-side values b n^2 (14.3 over 22.5) %.3f; ratio of Km (14.3 over 22.5) %.3f" % (
        c["cu_N7520_14"] / c["cu_N7520_22"], c["cu_N7520_14"] * n14 ** 2 / (c["cu_N7520_22"] * n22 ** 2), n22 * np.sqrt(c["cu_N7520_22"]) / (n14 * np.sqrt(c["cu_N7520_14"]))))

# ================================================================== B. parallel mechanisms
heading("B. Parallel mechanisms (two N5020-16 per joint pair): quantities defined in Sections 2.4 and 3.1                -> parallel_mechanism_coefficients.csv")
def mechanism_quantities(c, gp, gr):
    """c: one coefficient set or a table of sets. Returns (name, unit, definition, value) for the relations of Sections 2.4 and 3.1."""
    bp, br, bm = c["cu_" + gp], c["cu_" + gr], c["cu_" + SINGLE_MOTOR_GROUP]; n = ACTUATOR[SINGLE_MOTOR_GROUP][1]; ap, ar = np.sqrt(bp / (2 * bm)), np.sqrt(br / (2 * bm))
    return [("joint-space coefficient, pitch", "W N^-2 m^-2", "b_p of Eq. (2) and Table 3", bp),
            ("joint-space coefficient, roll", "W N^-2 m^-2", "b_r of Eq. (2) and Table 3", br),
            ("coefficient of a single motor", "W N^-2 m^-2", "b_m, taken as the coefficient of the arm joints, which have the same actuator model (Section 3.1); not fitted for the mechanism", bm),
            ("motor-side value of the single-motor coefficient", "W N^-2 m^-2", "b_m n^2 with the gear ratio n of the actuator", bm * n ** 2),
            ("motor constant of the single motor", "N m W^-1/2", "Km = 1/(n sqrt(b_m))", 1 / (n * np.sqrt(bm))),
            ("pitch coefficient relative to the single-motor coefficient", "", "b_p / b_m", bp / bm),
            ("roll coefficient relative to the single-motor coefficient", "", "b_r / b_m", br / bm),
            ("linkage ratio, pitch", "", "alpha_p = sqrt(b_p / (2 b_m)): motor torque per unit of pitch torque (Sections 2.4 and 3.1)", ap),
            ("linkage ratio, roll", "", "alpha_r = sqrt(b_r / (2 b_m)): motor torque per unit of roll torque (Sections 2.4 and 3.1)", ar),
            ("joint torque per unit of summed motor torque, pitch", "", "1 / (2 alpha_p) (Section 3.1)", 1 / (2 * ap)),
            ("joint torque per unit of summed motor torque, roll", "", "1 / (2 alpha_r) (Section 3.1)", 1 / (2 * ar)),
            ("ratio of the roll to the pitch linkage ratio", "", "alpha_r / alpha_p = sqrt(b_r / b_p); follows from the two fitted coefficients without b_m", np.sqrt(br / bp)),
            ("coefficient of the loss difference between the two motors", "W N^-2 m^-2", "2 sqrt(b_p b_r): loss of one motor minus loss of the other, per unit of tau_p tau_r (Section 2.4); needs no b_m", 2 * np.sqrt(bp * br))]
rows = []
for key, S in SETS.items():
    for mech, (gp, gr) in MECHANISMS.items():
        val = mechanism_quantities(S["coef"], gp, gr); seg = mechanism_quantities(S["seg"], gp, gr); ses = mechanism_quantities(S["ses"], gp, gr)
        for (nm, unit, definition, v), (_, _, _, a_), (_, _, _, b_) in zip(val, seg, ses):
            rows.append(dict(coefficient_set=S["label"], mechanism=mech, quantity=nm, value=v, lo_segments=a_.quantile(Q[0]), hi_segments=a_.quantile(Q[1]),
                             lo_sessions=b_.quantile(Q[0]), hi_sessions=b_.quantile(Q[1]), unit=unit, definition=definition))
PM = save(pd.DataFrame(rows), "parallel_mechanism_coefficients.csv")
for key, S in SETS.items():
    print("\n  " + S["label"] + "   (value [segments resampled] {sessions resampled})"); x = PM[PM.coefficient_set == S["label"]]
    for nm in x.quantity.unique():
        z = x[x.quantity == nm].set_index("mechanism")
        print("  %-62s %s  %s" % (nm, "   ".join("%s %.4g [%.4g-%.4g] {%.4g-%.4g}" % (m_, z.value[m_], z.lo_segments[m_], z.hi_segments[m_], z.lo_sessions[m_], z.hi_sessions[m_]) for m_ in MECHANISMS), z.unit.iloc[0]))

# ================================================================== C. heating coefficients of Eq. (5) and temperatures
heading("C. Heating coefficient a of Eq. (5) per actuator group, heat capacity 1/a, two heating ratios, and temperatures    -> actuator_heating_coefficients.csv, actuator_heating_ratios.csv, actuator_temperatures.csv")
info, RATE, TAU2, TAUM, TM, PROD = [], [], [], [], [], []
PAIRS = {m: (g.JN.index(m + "_pitch"), g.JN.index(m + "_roll")) for m in ["waist", "left_ankle", "right_ankle"]}       # parallel pairs: (channel under the pitch index, channel under the roll index)
for sid, idx in df.groupby("segid", sort=False).indices.items():
    if len(idx) < MIN_FRAMES: continue
    t = df.t.values[idx]; a_, b_ = idx[:WINDOW], idx[-WINDOW:]
    info.append(dict(segid=sid, robot=df.robot.values[idx[0]], action=df.action.values[idx[0]], session=int(df.boot.values[idx[0]]) + 1))
    RATE.append((T[b_].mean(0) - T[a_].mean(0)) / (t[-WINDOW:].mean() - t[:WINDOW].mean())); TAU2.append((tau[idx] ** 2).mean(0)); TAUM.append(tau[idx].mean(0)); TM.append(T[idx].mean(0))
    PROD.append([(tau[idx, p] * tau[idx, r]).mean() for p, r in PAIRS.values()])
info = pd.DataFrame(info); RATE, TAU2, TAUM, TM = np.array(RATE), np.array(TAU2), np.array(TAUM), np.array(TM); PROD = pd.DataFrame(PROD, columns=list(PAIRS)); NSEG = len(info)
ANKLE_MOTORS = [j for m in ["left_ankle", "right_ankle"] for j in PAIRS[m]]; WAIST_MOTORS = sorted(PAIRS["waist"])
HEAT_GROUPS = [("N5020_arm", "N5020 arm", JOINTS_OF["N5020_arm"], False), ("N7520_14", "N7520-14.3", JOINTS_OF["N7520_14"], False), ("N7520_22", "N7520-22.5", JOINTS_OF["N7520_22"], False),
               ("W4010", "W4010", JOINTS_OF["W4010"], False), ("ankle (2 motors)", "ankle motors (N5020-16, two per ankle), loss of the pair split equally", sorted(ANKLE_MOTORS), True),
               ("waist roll/pitch (2 motors)", "waist motors (N5020-16, two), loss of the pair split equally", WAIST_MOTORS, True)]      # order of the groups in 18_innovation_checks.py (F2)
PARTNER = {j: k_ for p, r in PAIRS.values() for j, k_ in ((p, r), (r, p))}
def eq5(loss, rate, Tm):
    """Eq. (5): rate = a * loss - c * Tm + d by least squares; loss may hold several columns. Returns the coefficients and R2."""
    Xd = np.column_stack([loss, Tm, np.ones(len(rate))]); c = np.linalg.lstsq(Xd, rate, rcond=None)[0]
    return c, 1 - ((rate - Xd @ c) ** 2).sum() / ((rate - rate.mean()) ** 2).sum()
def eq5_resampled(loss, rate, Tm):
    """Coefficients of Eq. (5) as in eq5; nan where the regression cannot be fitted to the rows of a resample (fewer rows than coefficients, or regressors that are not independent)."""
    Xd = np.column_stack([loss, Tm, np.ones(len(rate))]); c, _, rank, _ = np.linalg.lstsq(Xd, rate, rcond=None)
    return c if rank == Xd.shape[1] else np.full(Xd.shape[1], np.nan)
def session_interval(a):
    """a: heating coefficient in every session resample (nan: no fit). Returns the two ends of a over the resamples with a fit, the two ends of 1/a, the number of resamples without a fit."""
    lo, hi = np.quantile(a[~np.isnan(a)], Q); inverse = lambda v: 1 / v if v > 0 else np.nan                 # 1/a has an end only where that end of a is positive: no upper end if the lower end of a is not
    return lo, hi, inverse(hi), inverse(lo), int(np.isnan(a).sum())
def quotient(num, den):
    """Ratio in every resample: nan where one of the two regressions has no fit, inf (not bounded) where the denominator is zero or negative."""
    num, den = np.asarray(num, float), np.asarray(den, float); pos = den > 0
    return np.where(np.isnan(num) | np.isnan(den), np.nan, np.where(pos, num / np.where(pos, den, 1.0), np.inf))
def ratio_quantiles(r, qs):
    """Quantiles of a ratio over the resamples with a fit, computed as all other interval ends. The resamples in which the ratio is not bounded lie above every value; a quantile that reaches them is nan."""
    r = r[~np.isnan(r)]; bounded = np.isfinite(r)
    if not bounded.any(): return [np.nan] * len(qs)
    x = np.where(bounded, r, r[bounded].max())                                                                # the order is kept: the resamples without a bound stay at the top
    return [np.quantile(x, q) if np.ceil(q * (len(x) - 1)) < bounded.sum() else np.nan for q in qs]
def ratio_row(name, coefficient_set, value, r_seg, r_ses, definition, compared=()):
    """Row of actuator_heating_ratios.csv. r_seg, r_ses: the ratio in every resample of segments and of sessions (from quotient); compared: (name, value) pairs for the shares of the session resamples below a value."""
    row = dict(ratio=name, coefficient_set=coefficient_set, value=value); fitted = r_ses[~np.isnan(r_ses)]
    row["lo_segments"], row["hi_segments"] = ratio_quantiles(r_seg, Q); row["lo_sessions"], row["hi_sessions"], row["median_sessions"] = ratio_quantiles(r_ses, Q + [.5])
    for kind, r in (("segment", r_seg), ("session", r_ses)):
        row.update({kind + "_resamples": len(r), kind + "_resamples_without_fit": int(np.isnan(r).sum()), kind + "_resamples_not_bounded": int(np.isinf(r).sum())})
    for nm, v in compared: row["b_ratio_" + nm] = v; row["session_resamples_below_b_ratio_%s_percent" % nm] = 100 * (fitted < v).mean()
    row["definition"] = definition; return row
session_of = info.session.values; SESSIONS = np.array(sorted(set(session_of))); ALL = np.arange(NSEG)
rng = np.random.default_rng(SEED_SES)                            # whole sessions resampled, drawn as in resample() for the intervals of b; every segment of a drawn session is kept
SES_DRAWS = [np.concatenate([np.where(session_of == s)[0] for s in rng.choice(SESSIONS, len(SESSIONS))]) for _ in range(N_SES)]
rng = np.random.default_rng(SEED_HEAT); SEG_DRAWS = [rng.choice(NSEG, NSEG) for _ in range(N_HEAT)]          # whole segments resampled, generator started once: single motors of the waist and the two ratios
# ratio of the heating slopes of the two N7520 groups: Eq. (5) with the mean squared torque in place of the modelled loss (as 41_thermal_statistics.py, part B); no coefficient b enters
slope = lambda js, ii: eq5_resampled(TAU2[ii][:, js].ravel(), RATE[ii][:, js].ravel(), TM[ii][:, js].ravel())[0]
J14, J22 = JOINTS_OF["N7520_14"], JOINTS_OF["N7520_22"]; types_of = lambda gn: ", ".join(t.replace("_", " ") for t in g.ACT_GROUPS[gn]); FIXED = VARIANT_FILES[0][0]
COMPARED_SET = {"proposed_model": "free", FIXED.replace("ratio_", "fixed_"): FIXED}                           # the ratio of the slopes is compared with the ratio of the two N7520 coefficients b in these sets
COMPARED = [(nm, SETS[key]["coef"]["cu_N7520_14"] / SETS[key]["coef"]["cu_N7520_22"] if SETS[key]["ratio"] is None else SETS[key]["ratio"]) for nm, key in COMPARED_SET.items()]
ratio_rows = [ratio_row("heating slope per unit of mean squared torque, N7520-14.3 over N7520-22.5", "none (no coefficient b enters this ratio)", slope(J14, ALL) / slope(J22, ALL),
                        quotient([slope(J14, ii) for ii in SEG_DRAWS], [slope(J22, ii) for ii in SEG_DRAWS]), quotient([slope(J14, ii) for ii in SES_DRAWS], [slope(J22, ii) for ii in SES_DRAWS]),
                        "slope of the heating rate on the mean squared torque in Eq. (5), mean temperature and constant kept, joints of a group pooled: %s (%s) over %s (%s); b_ratio_ columns: ratio "
                        "of the two N7520 coefficients b of the proposed model and of the set with this ratio fixed at %.4g" % (LABEL["N7520_14"], types_of("N7520_14"), LABEL["N7520_22"], types_of("N7520_22"), SETS[FIXED]["ratio"]), COMPARED)]
rows = []; ARMJ = JOINTS_OF["N5020_arm"]
for key, S in SETS.items():
    LOSS = S["bj"] * TAU2; rng = np.random.default_rng(SEED_HEAT); a_ses = {}
    for f2name, label, js, paired in HEAT_GROUPS:
        L = np.column_stack([(LOSS[:, j] + LOSS[:, PARTNER[j]]) / 2 for j in js]) if paired else LOSS[:, js]
        c, r2 = eq5(L.ravel(), RATE[:, js].ravel(), TM[:, js].ravel())
        bs = np.array([eq5(L[ii].ravel(), RATE[ii][:, js].ravel(), TM[ii][:, js].ravel())[0][0] for ii in (rng.choice(NSEG, NSEG) for _ in range(N_HEAT))])
        lo, hi = np.quantile(bs, Q)
        a_ses[f2name] = np.array([eq5_resampled(L[ii].ravel(), RATE[ii][:, js].ravel(), TM[ii][:, js].ravel())[0] for ii in SES_DRAWS]); s_lo, s_hi, c_lo, c_hi, no_fit = session_interval(a_ses[f2name])
        rows.append(dict(coefficient_set=S["label"], group=label, name_in_f2_thermal_fit=f2name, motors=len(js), segments=NSEG, joint_segments=L.size, heating_coefficient_K_per_J=c[0],
                         heating_coefficient_lo=lo, heating_coefficient_hi=hi, heating_coefficient_lo_sessions=s_lo, heating_coefficient_hi_sessions=s_hi, heat_capacity_J_per_K=1 / c[0], heat_capacity_lo=1 / hi,
                         heat_capacity_hi=1 / lo, heat_capacity_lo_sessions=c_lo, heat_capacity_hi_sessions=c_hi, session_resamples_without_fit=no_fit, R2=r2,
                         largest_segment_mean_loss_per_motor_W=L.max(), largest_segment_mean_temperature_degC=TM[:, js].max()))
    # the two waist motors with the loss of the single motor: product term of Section 2.4 with a free coefficient (as 41_thermal_statistics.py, part A)
    ip, ir = PAIRS["waist"]; bj = S["bj"]; half = (LOSS[:, ip] + LOSS[:, ir]) / 2; prod = np.sqrt(bj[ip] * bj[ir]) * PROD["waist"].values
    sign_w = float(np.sign(np.polyfit(prod, RATE[:, ip] - RATE[:, ir], 1)[0])); cross = sign_w * prod
    Hw, Cw, Yw, Tw = np.column_stack([half, half]), np.column_stack([cross, -cross]), RATE[:, [ip, ir]], TM[:, [ip, ir]]
    def waist_free(ii):
        c, r2 = eq5(np.column_stack([Hw[ii].ravel(), Cw[ii].ravel()]), Yw[ii].ravel(), Tw[ii].ravel()); return c[0], c[1] / c[0], r2
    a_w, ratio_w, r2_w = waist_free(ALL)
    bs = np.array([waist_free(ii)[:2] for ii in SEG_DRAWS]); lo, hi = np.quantile(bs[:, 0], Q)
    w_ses = np.array([eq5_resampled(np.column_stack([Hw[ii].ravel(), Cw[ii].ravel()]), Yw[ii].ravel(), Tw[ii].ravel())[0] for ii in SES_DRAWS]); s_lo, s_hi, c_lo, c_hi, no_fit = session_interval(w_ses)
    rows.append(dict(coefficient_set=S["label"], group="waist motors (N5020-16, two), loss of the single motor (product term with a free coefficient)", name_in_f2_thermal_fit="", motors=2, segments=NSEG,
                     joint_segments=Yw.size, heating_coefficient_K_per_J=a_w, heating_coefficient_lo=lo, heating_coefficient_hi=hi, heating_coefficient_lo_sessions=s_lo, heating_coefficient_hi_sessions=s_hi,
                     heat_capacity_J_per_K=1 / a_w, heat_capacity_lo=1 / hi, heat_capacity_hi=1 / lo, heat_capacity_lo_sessions=c_lo, heat_capacity_hi_sessions=c_hi, session_resamples_without_fit=no_fit,
                     R2=r2_w, largest_segment_mean_loss_per_motor_W=(Hw + Cw).max(), largest_segment_mean_temperature_degC=Tw.max(),
                     product_term_relative_to_predicted_size=ratio_w, product_term_relative_lo=np.quantile(bs[:, 1], Q[0]), product_term_relative_hi=np.quantile(bs[:, 1], Q[1])))
    # heating coefficient of the single waist motors over that of the arm joints, both regressions on the same resampled segments and on the same resampled sessions
    arm = lambda ii: eq5_resampled(LOSS[ii][:, ARMJ].ravel(), RATE[ii][:, ARMJ].ravel(), TM[ii][:, ARMJ].ravel())[0]
    ratio_rows.append(ratio_row("heating coefficient of the single waist motors over that of the arm joints", S["label"], a_w / arm(ALL), quotient(bs[:, 0], [arm(ii) for ii in SEG_DRAWS]),
                                quotient(w_ses, a_ses["N5020_arm"]), "a of Eq. (5) for the two waist motors with the loss of the single motor (product term with a free coefficient) over a of the arm joints (%s)" % LABEL["N5020_arm"]))
HC = pd.DataFrame(rows); arm_a = HC[HC.name_in_f2_thermal_fit == "N5020_arm"].set_index("coefficient_set").heating_coefficient_K_per_J
HC.insert(HC.columns.get_loc("R2"), "heating_coefficient_relative_to_arm_joints", HC.heating_coefficient_K_per_J / HC.coefficient_set.map(arm_a).values)
HC = save(HC, "actuator_heating_coefficients.csv"); HRAT = save(pd.DataFrame(ratio_rows), "actuator_heating_ratios.csv")
print("%d segments with at least %d frames. Intervals: (%d resamples of segments) and {%d resamples of sessions}. a in K/J, 1/a in J/K; 1/a has no upper end where the lower end of a is not positive." % (
    NSEG, MIN_FRAMES, N_HEAT, N_SES))
print("These segments come from %d sessions, %s. Session resamples left out because a regression could not be fitted, all rows together: %d." % (
    len(SESSIONS), "the sessions of the fit, so that every resample holds the same sessions as the resample of b with the same number" if list(SESSIONS) == [u + 1 for u in sorted(set(boots))]
    else "which are not the sessions of the fit", HC.session_resamples_without_fit.sum()))
for key, S in SETS.items():
    print("\n  " + S["label"]); print("  %-98s %6s  %-42s %-34s %5s %8s" % ("group", "n", "a", "1/a", "R2", "a/a_arm"))
    for r in HC[HC.coefficient_set == S["label"]].itertuples():
        print("  %-98s %6d  %-42s %-34s %5.2f %8.2f" % (r.group, r.joint_segments, "%.4f (%.4f-%.4f) {%.4f-%.4f}" % (r.heating_coefficient_K_per_J, r.heating_coefficient_lo, r.heating_coefficient_hi,
              r.heating_coefficient_lo_sessions, r.heating_coefficient_hi_sessions), "%.1f (%.1f-%.1f) {%.1f-%s}" % (r.heat_capacity_J_per_K, r.heat_capacity_lo, r.heat_capacity_hi, r.heat_capacity_lo_sessions,
              "none" if np.isnan(r.heat_capacity_hi_sessions) else "%.1f" % r.heat_capacity_hi_sessions), r.R2, r.heating_coefficient_relative_to_arm_joints))
f2 = read_csv(A, "f2_thermal_fit.csv", index_col=0); x = HC[(HC.coefficient_set == F["label"]) & (HC.name_in_f2_thermal_fit != "")].set_index("name_in_f2_thermal_fit")
if f2 is not None: print("\ncheck, proposed model, against analysis/f2_thermal_fit.csv (five decimals): largest difference of a %.1e K/J, of its interval ends %.1e K/J" % (
    largest_difference(x.heating_coefficient_K_per_J, f2.heat_K_per_J[x.index]), max(largest_difference(x.heating_coefficient_lo, f2.heat_lo[x.index]), largest_difference(x.heating_coefficient_hi, f2.heat_hi[x.index]))))
hr = read_csv(A, "heating_rate_fits.csv")
if hr is not None:
    z = hr[hr.analysis.str.startswith("waist motors, Eq. (5) with the product term") & (hr.statistic == "heating coefficient")].iloc[0]; w = HC[(HC.coefficient_set == F["label"]) & (HC.name_in_f2_thermal_fit == "")].iloc[0]
    print("check, proposed model, single motors of the waist against analysis/heating_rate_fits.csv (six digits): largest difference of a and of its interval ends %.1e K/J" % largest_difference(
        [w.heating_coefficient_K_per_J, w.heating_coefficient_lo, w.heating_coefficient_hi], [z.value, z.ci_low, z.ci_high]))

print("\nRatios: value (segments resampled) {sessions resampled}. In a resample with a denominator that is zero or negative the ratio is not bounded and counts as above every value.")
end = lambda v: "none" if np.isnan(v) else "%.4g" % v
for r in HRAT.to_dict("records"):
    print("  %s | coefficient set: %s" % (r["ratio"], r["coefficient_set"]))
    print("     %.4g (%s-%s) {%s-%s}; median of the session resamples %s; not bounded in %d of %d resamples of segments and in %d of %d resamples of sessions (without a fit: %d and %d)" % (
        r["value"], end(r["lo_segments"]), end(r["hi_segments"]), end(r["lo_sessions"]), end(r["hi_sessions"]), end(r["median_sessions"]), r["segment_resamples_not_bounded"], r["segment_resamples"],
        r["session_resamples_not_bounded"], r["session_resamples"], r["segment_resamples_without_fit"], r["session_resamples_without_fit"]))
    for nm, v in COMPARED:
        if not np.isnan(r["b_ratio_" + nm]): print("     below %.4g, the ratio of the two N7520 coefficients b in the set \"%s\": %.1f%% of the session resamples" % (
            v, SETS[COMPARED_SET[nm]]["label"], r["session_resamples_below_b_ratio_%s_percent" % nm]))
nr = read_csv(A, "n7520_heating_ratio.csv")
if nr is not None:
    z = nr[nr.joints.str.startswith(LABEL["N7520_14"] + ":")].iloc[0]; w = HRAT.iloc[0]
    print("check, ratio of the N7520 slopes against analysis/n7520_heating_ratio.csv (six digits): largest difference of the ratio and of its interval ends with segments resampled %.1e" % largest_difference(
        [w.value, w.lo_segments, w.hi_segments], [z.ratio_to_N7520_22p5, z.ratio_ci_low, z.ratio_ci_high]))
if hr is not None:
    z = hr[hr.analysis.str.startswith("waist motors, Eq. (5) with the product term") & (hr.statistic == "heating coefficient relative to that of the arm joints")].iloc[0]
    print("check, proposed model, single waist motors over arm joints against analysis/heating_rate_fits.csv (six digits): difference of the ratio %.1e" % largest_difference(
        [HRAT[HRAT.coefficient_set == F["label"]].value.iloc[0]], [z.value]))

in_fit = np.isin(segv, np.unique(segid)); rows = []
TEMP_GROUPS = [(LABEL[gn], JOINTS_OF[gn]) for gn in ["N7520_14", "N7520_22", "N5020_arm", "W4010"]] + [("ankle motors (N5020-16, four)", sorted(ANKLE_MOTORS)), ("waist motors (N5020-16, two)", WAIST_MOTORS),
               ("all arm motors (N5020 arm and W4010)", g.ARM), ("all 29 motors", list(range(len(g.JN))))]
for label, js in TEMP_GROUPS:
    Tg = T[:, js]; i, jj = np.unravel_index(Tg.argmax(), Tg.shape); smean = pd.DataFrame(Tg).groupby(segv).mean()
    top = (Tg == Tg.max()).any(1)                                                                            # frames in which a channel of the group reports the highest temperature of the group
    rows.append(dict(group=label, motors=len(js), highest_reported_temperature_degC=Tg.max(), channel_with_the_highest_temperature=g.JN[js[jj]], segment_with_the_highest_temperature=segv[i],
                     session_of_that_segment=int(df.boot.values[i]) + 1, robot_of_that_segment=df.robot.values[i], temperature_of_that_channel_at_the_start_of_that_segment_degC=T0[i, js[jj]],
                     segments_in_which_the_highest_temperature_is_reached=len(np.unique(segv[top])), sessions_of_these_segments="; ".join(str(s) for s in sorted(set(df.boot.values[top] + 1))),
                     highest_segment_mean_temperature_degC=smean.values.max(), lowest_reported_temperature_degC=Tg.min(),
                     start_temperature_lowest_degC=T0[:, js].min(), start_temperature_highest_degC=T0[:, js].max(), start_temperature_mean_degC=pd.DataFrame(T0[:, js]).groupby(segv).first().values.mean(),
                     segments=len(np.unique(segv)), start_temperature_lowest_segments_with_rows_in_the_fit_degC=T0[in_fit][:, js].min(),
                     start_temperature_highest_segments_with_rows_in_the_fit_degC=T0[in_fit][:, js].max(), segments_with_rows_in_the_fit=len(np.unique(segid))))
AT = save(pd.DataFrame(rows), "actuator_temperatures.csv")
print("\nReported motor temperature (degC), all frames of all %d segments; start = mean of the first 15 frames of a segment. For the parallel pairs the channel names the index under which the motor is reported." % AT.segments.iloc[0])
print("  %-40s %7s  %-76s %-24s %10s  %-18s" % ("group", "highest", "where first (channel | segment | session | start of that segment)", "in segments (sessions)", "seg. mean", "start, range (mean)"))
for r in AT.itertuples():
    print("  %-40s %7.0f  %-76s %-24s %10.1f  %.1f-%.1f (%.1f)" % (r.group, r.highest_reported_temperature_degC, "%s | %s | %d | %.0f degC" % (r.channel_with_the_highest_temperature,
          r.segment_with_the_highest_temperature.split("|")[1][:32], r.session_of_that_segment, r.temperature_of_that_channel_at_the_start_of_that_segment_degC),
          "%d (%s)" % (r.segments_in_which_the_highest_temperature_is_reached, r.sessions_of_these_segments),
          r.highest_segment_mean_temperature_degC, r.start_temperature_lowest_degC, r.start_temperature_highest_degC, r.start_temperature_mean_degC))

# ================================================================== D. load of each group
heading("D. Torque of each coefficient group over all frames outside the damping state, and the copper loss at that torque     -> actuator_load.csv")
nd = (df.fsm != 1).values; rows = []
for key, S in SETS.items():
    for gn in GN:
        js = JOINTS_OF[gn]; at = np.abs(tau[nd][:, js]); aq = np.abs(dq[nd][:, js]); c = "cu_" + gn; b = S["coef"][c]; rms, p99 = np.sqrt((at ** 2).mean()), np.percentile(at, 99); grp = b * (at ** 2).sum(1)
        r = dict(coefficient_set=S["label"], group=LABEL[gn], joints=len(js), frames=int(nd.sum()), torque_rms_Nm=rms, torque_99th_percentile_Nm=p99, torque_largest_Nm=at.max(),
                 velocity_rms_rad_per_s=np.sqrt((aq ** 2).mean()), velocity_99th_percentile_rad_per_s=np.percentile(aq, 99), copper_loss_of_the_group_mean_W=grp.mean(),
                 copper_loss_of_the_group_99th_percentile_W=np.percentile(grp, 99), b_W_per_N2m2=b)
        for nm, tq in [("rms_torque", rms), ("99th_percentile_torque", p99)]:
            r["loss_of_one_joint_at_%s_W" % nm] = b * tq ** 2
            for k_, v in [("lo_segments", S["lo_seg"][c]), ("hi_segments", S["hi_seg"][c]), ("lo_sessions", S["lo_ses"][c]), ("hi_sessions", S["hi_ses"][c])]: r["loss_of_one_joint_at_%s_%s" % (nm, k_)] = v * tq ** 2
        rows.append(r)
AL = save(pd.DataFrame(rows), "actuator_load.csv")
print("Torque: absolute joint torque pooled over the joints of the group (N m). Loss of one joint: b tau^2 (W), {interval of b with sessions resampled}.")
print("For a parallel group one joint is one joint-space coordinate, that is the two motors together.")
x = AL[AL.coefficient_set == F["label"]]
print("\n  %-12s %6s %8s %8s %8s   %-28s %-28s" % ("group", "joints", "rms", "99%", "largest", "loss at the rms torque", "loss at the 99% torque")); print("  " + F["label"])
for r in x.itertuples():
    print("  %-12s %6d %8.2f %8.2f %8.2f   %-28s %-28s" % (r.group, r.joints, r.torque_rms_Nm, r.torque_99th_percentile_Nm, r.torque_largest_Nm,
          "%.2f {%.2f-%.2f}" % (r.loss_of_one_joint_at_rms_torque_W, r.loss_of_one_joint_at_rms_torque_lo_sessions, r.loss_of_one_joint_at_rms_torque_hi_sessions),
          "%.1f {%.1f-%.1f}" % (r.loss_of_one_joint_at_99th_percentile_torque_W, r.loss_of_one_joint_at_99th_percentile_torque_lo_sessions, r.loss_of_one_joint_at_99th_percentile_torque_hi_sessions)))
for key in list(SETS)[1:]:
    z = AL[AL.coefficient_set == SETS[key]["label"]].set_index("group")
    print("  %s: loss at the 99%% torque %s W" % (SETS[key]["label"], ", ".join("%s %.1f" % (gn_, z.loss_of_one_joint_at_99th_percentile_torque_W[gn_]) for gn_ in z.index)))
ex = read_csv(A, "rev2_excitation.csv", index_col=0)
if ex is not None:
    z = x.set_index(pd.Index(GN)); print("check, proposed model, against analysis/rev2_excitation.csv (three decimals): largest difference of the torques %.1e N m, of the copper loss of the group %.1e W" % (
        max(largest_difference(z.torque_rms_Nm, ex.tau_rms[GN]), largest_difference(z.torque_99th_percentile_Nm, ex.tau_p99[GN])),
        max(largest_difference(z.copper_loss_of_the_group_mean_W, ex.copper_mean_W[GN]), largest_difference(z.copper_loss_of_the_group_99th_percentile_W, ex.copper_p99_W[GN]))))

# ================================================================== standing phases and stance (as 20_paper_figures.py), used in parts E and F
bj0 = F["bj"]; pm = tau * dq
standing = (np.abs(dq).sum(1) < QUIET_SPEED) & nd & ((bj0[g.ARM] * tau[:, g.ARM] ** 2).sum(1) < ARM_LOSS_MAX)
fr = {"P": df.P_bms.values, "ankle_pitch_angle_deg": np.degrees(df[["q%d" % PAIRS["left_ankle"][0], "q%d" % PAIRS["right_ankle"][0]]].values.astype(float).mean(1)),
      "mech_pos": np.clip(pm, 0, None).sum(1), "mech_neg": np.clip(pm, None, 0).sum(1), "ankle_motor_temperature": T[:, ANKLE_MOTORS].mean(1)}
for gn in GN:
    fr["t2_" + gn] = (tau[:, JOINTS_OF[gn]] ** 2).sum(1); fr["t2k_" + gn] = (tau[:, JOINTS_OF[gn]] ** 2 * KJ[:, JOINTS_OF[gn]]).sum(1)
for side in ["left_ankle", "right_ankle"]:
    p, r = PAIRS[side]
    fr.update({side + "|tp": tau[:, p], side + "|tr": tau[:, r], side + "|tp2": tau[:, p] ** 2, side + "|tr2": tau[:, r] ** 2, side + "|tptr": tau[:, p] * tau[:, r], side + "|T1": T[:, p], side + "|T2": T[:, r]})
fr = pd.DataFrame(fr)[standing]; grp = fr.groupby(segv[standing])
ST = grp.mean(); ST["frames"] = grp.size(); ST["session"] = pd.Series(df.boot.values[standing] + 1).groupby(segv[standing]).first(); ST["robot"] = pd.Series(df.robot.values[standing]).groupby(segv[standing]).first()
ST = ST[(ST.frames >= MIN_QUIET) & ST.ankle_pitch_angle_deg.notna()].copy(); ST["stance"] = np.where(ST.ankle_pitch_angle_deg < np.degrees(DEEP_BELOW), "deep", "shallow")
STANCES = ["shallow", "deep"]; NST = ST.stance.value_counts()

# ================================================================== E. division of the loss between the two motors of an ankle
heading("E. Loss of the two motors of an ankle and the torques that go with it (coefficients of the proposed model)          -> ankle_motor_loss_division.csv")
bm = F["coef"]["cu_" + SINGLE_MOTOR_GROUP]; nonloco = ((info.robot == "B") & ~info.action.isin(g.LOCO)).values; rows = []
def division(side, label, n, sessions, v, hotter_is_roll, extra):
    """v: means over the segments of the set (pitch and roll torque, their squares and product, the two temperatures); the loss of each motor follows Section 2.4."""
    p, r = PAIRS[side]; bp, br = bj0[p], bj0[r]; pitch, roll, x = bp * v["tp2"], br * v["tr2"], SIGN[side] * np.sqrt(bp * br) * v["tptr"]; l1, l2 = (pitch + roll) / 2 + x, (pitch + roll) / 2 - x
    big, small = max(l1, l2), min(l1, l2); u, w = (np.sqrt(2 * big) + np.sqrt(2 * small)) / 2, (np.sqrt(2 * big) - np.sqrt(2 * small)) / 2      # u^2 + w^2 = sum, 2 u w = difference of the two losses
    tp_c, tr_c = (u / np.sqrt(bp), w / np.sqrt(br)) if pitch >= roll else (w / np.sqrt(bp), u / np.sqrt(br))                                    # of the two solutions, the one with the larger term of the data
    return dict(segment_set=label, ankle=side.split("_")[0], segments=n, sessions=sessions, **extra, pitch_torque_mean_Nm=v["tp"], roll_torque_mean_Nm=v["tr"], pitch_torque_rms_Nm=np.sqrt(v["tp2"]),
                roll_torque_rms_Nm=np.sqrt(v["tr2"]), mean_product_of_pitch_and_roll_torque_N2m2=v["tptr"], loss_pitch_term_W=pitch, loss_roll_term_W=roll,
                loss_product_term_for_the_motor_under_the_pitch_index_W=x, loss_of_the_pair_W=pitch + roll, loss_motor_under_the_pitch_index_W=l1, loss_motor_under_the_roll_index_W=l2,
                larger_loss_over_smaller_loss=big / small, loss_per_motor_equal_split_W=(pitch + roll) / 2, loss_per_motor_without_roll_torque_W=pitch / 2,
                temperature_motor_under_the_pitch_index_degC=v["T1"], temperature_motor_under_the_roll_index_degC=v["T2"], segments_in_which_the_motor_under_the_roll_index_is_the_hotter=hotter_is_roll,
                constant_pitch_torque_with_the_same_division_Nm=tp_c, constant_roll_torque_with_the_same_division_Nm=tr_c, loss_per_motor_at_that_pitch_torque_without_roll_torque_W=bp * tp_c ** 2 / 2,
                rms_torque_of_the_motor_under_the_pitch_index_Nm=np.sqrt(l1 / bm), rms_torque_of_the_motor_under_the_roll_index_Nm=np.sqrt(l2 / bm),
                sign_of_the_product_term_for_the_motor_under_the_pitch_index=SIGN[side])
SIGN = {}
for side in ["left_ankle", "right_ankle"]:                                                                   # sign of the product term from the temperatures, as 41_thermal_statistics.py
    p, r = PAIRS[side]; SIGN[side] = float(np.sign(np.polyfit((np.sqrt(bj0[p] * bj0[r]) * PROD[side].values)[nonloco], (TM[:, p] - TM[:, r])[nonloco], 1)[0]))
p, r = PAIRS["left_ankle"]; hot = nonloco & ((TM[:, p] > T_HOT) | (TM[:, r] > T_HOT)); hot_stance = ST.stance.reindex(info.segid.values[hot])
label = "segments with a motor of the left ankle above %.0f degC on average (robot B without locomotion, whole segments; Section 3.5)" % T_HOT
for side in ["left_ankle", "right_ankle"]:
    p, r = PAIRS[side]; v = dict(tp=TAUM[hot, p].mean(), tr=TAUM[hot, r].mean(), tp2=TAU2[hot, p].mean(), tr2=TAU2[hot, r].mean(), tptr=PROD[side].values[hot].mean(), T1=TM[hot, p].mean(), T2=TM[hot, r].mean())
    rows.append(division(side, label, int(hot.sum()), "; ".join(str(s) for s in sorted(info.session[hot].unique())), v, int((TM[hot, r] > TM[hot, p]).sum()),
                         dict(segments_in_the_deep_stance=int((hot_stance == "deep").sum()), segments_in_the_shallow_stance=int((hot_stance == "shallow").sum()))))
for stance in ["deep", "shallow"]:
    x = ST[ST.stance == stance]; label = "%s stance, standing phase with the arms down (robot B; Section 3.6)" % stance
    for side in ["left_ankle", "right_ankle"]:
        v = {k_: x[side + "|" + k_].mean() for k_ in ["tp", "tr", "tp2", "tr2", "tptr", "T1", "T2"]}
        rows.append(division(side, label, len(x), "; ".join(str(s) for s in sorted(x.session.unique())), v, int((x[side + "|T2"] > x[side + "|T1"]).sum()),
                             dict(segments_in_the_deep_stance=int(stance == "deep") * len(x), segments_in_the_shallow_stance=int(stance == "shallow") * len(x))))
AD = save(pd.DataFrame(rows), "ankle_motor_loss_division.csv")
print("Motor 1 is reported under the pitch index, motor 2 under the roll index. Loss of a motor = (pitch term + roll term)/2 +/- product term (Section 2.4).")
print("The torque of a motor is sqrt(loss / b_m) with b_m = %.4f W N^-2 m^-2 of the arm joints: a root-mean-square torque at the output of one N5020-16." % bm)
for r in AD.itertuples():
    print("\n  %s ankle | %s" % (r.ankle, r.segment_set))
    print("     %d segments (sessions %s; deep stance %d, shallow %d); motor 2 is the hotter in %d of them; temperatures %.1f degC (motor 1) and %.1f degC (motor 2)" % (
        r.segments, r.sessions, r.segments_in_the_deep_stance, r.segments_in_the_shallow_stance, r.segments_in_which_the_motor_under_the_roll_index_is_the_hotter,
        r.temperature_motor_under_the_pitch_index_degC, r.temperature_motor_under_the_roll_index_degC))
    print("     pitch torque: mean %+.2f N m, rms %.2f N m; roll torque: mean %+.2f N m, rms %.2f N m" % (r.pitch_torque_mean_Nm, r.pitch_torque_rms_Nm, r.roll_torque_mean_Nm, r.roll_torque_rms_Nm))
    print("     pitch term %.2f W, roll term %.2f W, product term %+.2f W -> motor 1 %.2f W, motor 2 %.2f W (ratio %.1f); equal split %.2f W each; without roll torque %.2f W each" % (
        r.loss_pitch_term_W, r.loss_roll_term_W, r.loss_product_term_for_the_motor_under_the_pitch_index_W, r.loss_motor_under_the_pitch_index_W, r.loss_motor_under_the_roll_index_W,
        r.larger_loss_over_smaller_loss, r.loss_per_motor_equal_split_W, r.loss_per_motor_without_roll_torque_W))
    print("     constant torques with the same division: pitch %.2f N m, roll %.2f N m (then %.2f W each without roll torque); torque of motor 1 %.2f N m, of motor 2 %.2f N m" % (
        r.constant_pitch_torque_with_the_same_division_Nm, r.constant_roll_torque_with_the_same_division_Nm, r.loss_per_motor_at_that_pitch_torque_without_roll_torque_W,
        r.rms_torque_of_the_motor_under_the_pitch_index_Nm, r.rms_torque_of_the_motor_under_the_roll_index_Nm))

# ================================================================== F. standing: modelled loss by group for the two stances
heading("F. Standing with the arms down, robot B: modelled loss by group in the two stances against the measured difference   -> standing_loss_by_group.csv, standing_segments_by_session.csv")
TERMS = [("ankle mechanisms (ankle pitch and ankle roll, both legs; four N5020-16)", ["ankle_pitch", "ankle_roll"], "copper loss"),
         ("   of which pitch term", ["ankle_pitch"], "part of the row above"), ("   of which roll term", ["ankle_roll"], "part of the row above"),
         ("hip roll and knee (N7520-22.5)", ["N7520_22"], "copper loss"), ("hip pitch, hip yaw and waist yaw (N7520-14.3)", ["N7520_14"], "copper loss"),
         ("waist mechanism (waist roll and waist pitch; two N5020-16)", ["waist_roll", "waist_pitch"], "copper loss"), ("arm joints (N5020 arm)", ["N5020_arm"], "copper loss"),
         ("wrists (W4010)", ["W4010"], "copper loss"), ("all copper losses", GN, "sum")]
mean_of = {s: ST[ST.stance == s].mean(numeric_only=True) for s in STANCES}
def stance_values(c, s, sfx):
    """Terms of Eq. (2) in stance s for the coefficient set(s) c; sfx 't2_' without, 't2k_' with the temperature factor."""
    out = {nm: sum(c["cu_" + gn] * mean_of[s][sfx + gn] for gn in gs) for nm, gs, _ in TERMS}
    out["mechanical terms of Eq. (2)"] = mean_of[s]["mech_pos"] + c["mech_neg"] * mean_of[s]["mech_neg"]; out["constant term P0"] = c["const"]
    out["model, Eq. (2)"] = out["all copper losses"] + out["mechanical terms of Eq. (2)"] + out["constant term P0"]; return out
rows = []; meas = {s: mean_of[s]["P"] for s in STANCES}; dmeas = meas["deep"] - meas["shallow"]
for key, S in SETS.items():
    val = {(s, sfx): stance_values(S["coef"], s, sfx) for s in STANCES for sfx in ("t2_", "t2k_")}
    bsd = {u: {nm: stance_values(S[u], "deep", "t2_")[nm] - stance_values(S[u], "shallow", "t2_")[nm] for nm in val[("deep", "t2_")]} for u in ("seg", "ses")}
    kinds = {nm: kd for nm, _, kd in TERMS}; kinds.update({"mechanical terms of Eq. (2)": "mechanical", "constant term P0": "constant", "model, Eq. (2)": "sum"})
    for nm in val[("deep", "t2_")]:
        d = val[("deep", "t2_")][nm] - val[("shallow", "t2_")][nm]
        rows.append(dict(coefficient_set=S["label"], term=nm.strip(), kind=kinds[nm], shallow_stance_W=val[("shallow", "t2_")][nm], deep_stance_W=val[("deep", "t2_")][nm], deep_minus_shallow_W=d,
                         difference_lo_segments=np.quantile(bsd["seg"][nm], Q[0]), difference_hi_segments=np.quantile(bsd["seg"][nm], Q[1]), difference_lo_sessions=np.quantile(bsd["ses"][nm], Q[0]),
                         difference_hi_sessions=np.quantile(bsd["ses"][nm], Q[1]), share_of_the_measured_difference_percent=100 * d / dmeas,
                         shallow_stance_with_temperature_factor_W=val[("shallow", "t2k_")][nm], deep_stance_with_temperature_factor_W=val[("deep", "t2k_")][nm],
                         deep_minus_shallow_with_temperature_factor_W=val[("deep", "t2k_")][nm] - val[("shallow", "t2k_")][nm]))
    mod = {(s, sfx): val[(s, sfx)]["model, Eq. (2)"] for s in STANCES for sfx in ("t2_", "t2k_")}
    rows.append(dict(coefficient_set=S["label"], term="measured power (BMS)", kind="measured", shallow_stance_W=meas["shallow"], deep_stance_W=meas["deep"], deep_minus_shallow_W=dmeas, share_of_the_measured_difference_percent=100.0,
                     shallow_stance_with_temperature_factor_W=meas["shallow"], deep_stance_with_temperature_factor_W=meas["deep"], deep_minus_shallow_with_temperature_factor_W=dmeas))
    rows.append(dict(coefficient_set=S["label"], term="measured minus model", kind="residual", shallow_stance_W=meas["shallow"] - mod[("shallow", "t2_")], deep_stance_W=meas["deep"] - mod[("deep", "t2_")],
                     deep_minus_shallow_W=dmeas - (mod[("deep", "t2_")] - mod[("shallow", "t2_")]), share_of_the_measured_difference_percent=100 * (1 - (mod[("deep", "t2_")] - mod[("shallow", "t2_")]) / dmeas),
                     shallow_stance_with_temperature_factor_W=meas["shallow"] - mod[("shallow", "t2k_")], deep_stance_with_temperature_factor_W=meas["deep"] - mod[("deep", "t2k_")],
                     deep_minus_shallow_with_temperature_factor_W=dmeas - (mod[("deep", "t2k_")] - mod[("shallow", "t2k_")])))
SL = pd.DataFrame(rows); SL.insert(3, "segments_shallow_stance", int(NST["shallow"])); SL.insert(4, "segments_deep_stance", int(NST["deep"]))
SL = save(SL, "standing_loss_by_group.csv")
print("%d segments of robot B with a standing phase: shallow stance %d, deep stance %d (ankle pitch angle %.1f deg and %.1f deg; mean temperature of the four ankle motors %.1f and %.1f degC)." % (
    len(ST), NST["shallow"], NST["deep"], mean_of["shallow"]["ankle_pitch_angle_deg"], mean_of["deep"]["ankle_pitch_angle_deg"], mean_of["shallow"]["ankle_motor_temperature"], mean_of["deep"]["ankle_motor_temperature"]))
print("Measured power: shallow %.2f W (sd %.2f), deep %.2f W (sd %.2f), difference %.2f W. Loss without the temperature factor; {interval of the difference, sessions resampled}." % (
    meas["shallow"], ST.P[ST.stance == "shallow"].std(), meas["deep"], ST.P[ST.stance == "deep"].std(), dmeas))
for key, S in SETS.items():
    print("\n  " + S["label"]); print("  %-74s %9s %9s %9s  %-18s %7s" % ("term (W)", "shallow", "deep", "deep-sh.", "{interval}", "share"))
    for r in SL[SL.coefficient_set == S["label"]].itertuples():
        iv = "" if np.isnan(r.difference_lo_sessions) else "{%+.2f to %+.2f}" % (r.difference_lo_sessions, r.difference_hi_sessions)
        print("  %-74s %9.2f %9.2f %+9.2f  %-18s %6.0f%%" % (("   " if r.kind == "part of the row above" else "") + r.term, r.shallow_stance_W, r.deep_stance_W, r.deep_minus_shallow_W, iv, r.share_of_the_measured_difference_percent))
    z = SL[(SL.coefficient_set == S["label"])].set_index("term")
    print("  with the temperature factor k_j: model %.2f W (shallow) and %.2f W (deep), difference %+.2f W" % (z.shallow_stance_with_temperature_factor_W["model, Eq. (2)"],
          z.deep_stance_with_temperature_factor_W["model, Eq. (2)"], z.deep_minus_shallow_with_temperature_factor_W["model, Eq. (2)"]))
c = F["coef"]; ST["model"] = c["const"] + sum(c["cu_" + gn] * ST["t2_" + gn] for gn in GN) + ST.mech_pos + c["mech_neg"] * ST.mech_neg
SS = ST.groupby(["stance", "session"]).agg(segments=("P", "size"), ankle_pitch_angle_deg=("ankle_pitch_angle_deg", "mean"), measured_power_W=("P", "mean"), model_W=("model", "mean"),
                                           ankle_motor_temperature_degC=("ankle_motor_temperature", "mean")).reset_index()
SS["measured_minus_model_W"] = SS.measured_power_W - SS.model_W; SS = save(SS.sort_values(["stance", "session"], ascending=[False, True]), "standing_segments_by_session.csv")
print("\n  Segments of each stance by session (proposed model, without the temperature factor):"); print("  " + SS.round(2).to_string(index=False).replace("\n", "\n  "))
f7 = read_csv(A, "paper_fig7_stance_summary.csv", index_col=0)
if f7 is not None:
    am = SL[(SL.coefficient_set == F["label"]) & SL.term.str.startswith("ankle mechanisms")].iloc[0]
    print("check against analysis/paper_fig7_stance_summary.csv (three decimals): largest difference of the measured power %.1e W, of the copper loss per ankle motor %.1e W" % (
        largest_difference([meas[s] for s in STANCES], f7.P[STANCES]), largest_difference([am.shallow_stance_W / len(ANKLE_MOTORS), am.deep_stance_W / len(ANKLE_MOTORS)], f7.ankW[STANCES])))

# ================================================================== G. zero-torque budget
heading("G. Zero-torque state: BMS power, main-board power and the part of the constant term that passes the main-board sensor   -> zero_torque_budget.csv")
ZT = []
def put(quantity, value, unit, lowest=np.nan, highest=np.nan, interval=(np.nan, np.nan), n=np.nan, definition=""):
    ZT.append(dict(quantity=quantity, value=value, lowest=lowest, highest=highest, interval_low=interval[0], interval_high=interval[1], recordings=n, unit=unit, definition=definition))
def line(x, yv):
    """Least-squares line with the 95% intervals of slope and intercept (Student t), as in 33_offset_model_and_power_model_check.py."""
    r = stats.linregress(x, yv); h = stats.t.ppf(0.975, len(x) - 2)
    return r.slope, (r.slope - h * r.stderr, r.slope + h * r.stderr), r.intercept, (r.intercept - h * r.intercept_stderr, r.intercept + h * r.intercept_stderr)
T1, T2, T3, T4 = (read_csv(SUP, f) for f in ["orin_load_test_phases.csv", "cold_restart_test.csv", "battery_swap_test.csv", "voltage_scan_test.csv"])
P0 = float(F["coef"]["const"]); NACT = len(g.JN)
if any(t is None for t in (T1, T2, T3, T4)): print("tables of the zero-torque tests not found in analysis_supplementary/ (scripts 28 to 30): part G is left out")
else:
    main_pack = float(T4.soh.iloc[0])                            # state of health of the pack of test (iv); test (ii) was made with the same pack (its table has no such column; as in script 33)
    T2 = T2.assign(state=np.where(T2.bms_minus_MV0 < SHIFTED_BELOW, "shifted", "normal"), pack=main_pack, test="(ii) cold restarts")
    T3 = T3.assign(state=np.where(T3.bms_minus_MV0 < SHIFTED_BELOW, "shifted", "normal"), pack=T3.soh.astype(float), test="(iii) battery packs")
    T4 = T4.assign(state=np.where(T4.bms_minus_MV0 < SHIFTED_BELOW, "shifted", "normal"), pack=T4.soh.astype(float), test="(iv) pack voltage")
    Z = pd.concat([t[["test", "pack", "state", "V_bms", "P_bms", "P_mb", "dP"]] for t in (T2, T3, T4)], ignore_index=True)
    zp = Z[Z.pack == main_pack]; zn = zp[zp.state == "normal"]; zs = Z[Z.state == "shifted"]; rng_ = lambda s: dict(lowest=s.min(), highest=s.max(), n=len(s))
    where = "recordings of tests (ii), (iii) and (iv) with the pack of %.0f%% state of health" % main_pack
    put("BMS power at zero torque", zp.P_bms.mean(), "W", **rng_(zp.P_bms), definition="mean over the " + where)
    put("BMS power at zero torque, normal power-on state", zn.P_bms.mean(), "W", **rng_(zn.P_bms), definition="the same without the recordings in the shifted power-on state of the main-board reading")
    put("main-board power at zero torque, normal power-on state", zn.P_mb.mean(), "W", **rng_(zn.P_mb), definition="mean over the " + where + ", normal power-on state of the main-board reading")
    put("pack voltage of these recordings", zn.V_bms.mean(), "V", **rng_(zn.V_bms), definition="BMS voltage")
    sl, ci, ic, ici = line(T4.V_bms.values, T4.P_mb.values)
    put("main-board power per volt of pack voltage", sl, "W/V", interval=ci, n=len(T4), definition="slope over the recordings of test (iv); the main-board current does not follow the pack voltage (Note S1)")
    put("BMS power minus main-board power at zero torque, normal power-on state", zn.dP.mean(), "W", **rng_(zn.dP), definition="offset between the two sensors, " + where)
    if len(zs): put("main-board power at zero torque, shifted power-on state", zs.P_mb.mean(), "W", **rng_(zs.P_mb), definition="recordings in which the main-board voltage reads less than %.2f V below the BMS voltage" % SHIFTED_BELOW)
    put("constant term P0 of the proposed model", P0, "W", interval=(F["lo_ses"]["const"], F["hi_ses"]["const"]), definition="fitted on all data (Table 3); interval with sessions resampled")
    put("part of the constant term that passes the main-board sensor", zn.P_mb.mean(), "W", **rng_(zn.P_mb), definition="main-board power at zero torque, normal power-on state (row 3)")
    put("part of the constant term that passes the main-board sensor, share of P0", 100 * zn.P_mb.mean() / P0, "%", lowest=100 * zn.P_mb.min() / P0, highest=100 * zn.P_mb.max() / P0, n=len(zn),
        definition="main-board power at zero torque divided by P0")
    put("main-board power at zero torque as a share of the BMS power at zero torque", 100 * zn.P_mb.mean() / zn.P_bms.mean(), "%", **rng_(100 * zn.P_mb / zn.P_bms), definition="same recordings for both; the range is that of the single recordings")
    put("main-board power at zero torque per actuator", zn.P_mb.mean() / NACT, "W", lowest=zn.P_mb.min() / NACT, highest=zn.P_mb.max() / NACT, n=len(zn),
        definition="divided by the %d actuators; an upper bound for the standby power of one drive, because other loads may be supplied through the same sensor" % NACT)
    put("part of the constant term that does not pass the main-board sensor", P0 - zn.P_mb.mean(), "W", lowest=P0 - zn.P_mb.max(), highest=P0 - zn.P_mb.min(), n=len(zn), definition="P0 minus the main-board power at zero torque")
    xc = T1.orin_VDD_IN_stated.values; sl, ci, ic, ici = line(xc, T1.P_bms.values)
    put("BMS power per watt of computer input power", sl, "W/W", interval=ci, n=len(T1), definition="test (i), four phase means; the input power of the computer was read by the operator and is not in the telemetry")
    put("BMS power extrapolated to zero computer input power", ic, "W", interval=ici, n=len(T1), definition="intercept of the same line")
    sl, ci, _, _ = line(xc, T1.P_mb.values)
    put("main-board power per watt of computer input power", sl, "W/W", interval=ci, n=len(T1), definition="test (i), four phase means")
    put("main-board power at zero torque in test (i)", T1.P_mb.mean(), "W", **rng_(T1.P_mb), definition="mean of the four phases of test (i)")
    sl, ci, ic, ici = line(xc, T1.dP.values)
    put("BMS power minus main-board power extrapolated to zero computer input power", ic, "W", interval=ici, n=len(T1),
        definition="intercept of the offset of test (i) against the computer input power: the part of the offset that is not the computer")
    put("stated computer input power in test (i)", xc.mean(), "W", lowest=xc.min(), highest=xc.max(), n=len(T1), definition="as entered in orin_load_test_phases.csv")
dA = (df.fsm == 1).values & (df.robot == "A").values
if dA.any():
    put("robot A, damping state inside a recording session: BMS power", df.P_bms.values[dA].mean(), "W", n=int(df.segid[dA].nunique()), definition="%d frames (%.1f s) in the damping state of session %s; not a zero-torque test" % (
        dA.sum(), df.t.values[dA].max() - df.t.values[dA].min(), "; ".join(str(s + 1) for s in sorted(df.boot[dA].unique()))))
    put("robot A, damping state inside a recording session: main-board power", df.P_mb.values[dA].mean(), "W", n=int(df.segid[dA].nunique()), definition="the same frames")
    put("robot A, damping state inside a recording session: main-board power as a share of the BMS power", 100 * df.P_mb.values[dA].mean() / df.P_bms.values[dA].mean(), "%", n=int(df.segid[dA].nunique()), definition="the same frames")
so = read_csv(A, "session_offsets.csv")
if so is not None:
    for r in so.itertuples():
        put("session %d (robot %s): constant term minus the observed offset between the two sensors" % (r.session, r.robot), P0 - r.offset_W, "W",
            definition="P0 minus column offset_W of analysis/session_offsets.csv (%.1f W; standing and moving data, BMS power minus main-board power passed through the sensor response)" % r.offset_W)
ZB = save(pd.DataFrame(ZT), "zero_torque_budget.csv")
for r in ZB.itertuples():
    extra = ("  (lowest %.2f, highest %.2f, %d recordings)" % (r.lowest, r.highest, r.recordings) if not np.isnan(r.lowest) else "") + ("  (95%% interval %.2f to %.2f)" % (r.interval_low, r.interval_high) if not np.isnan(r.interval_low) else "")
    print("  %-88s %9.2f %-4s%s" % (r.quantity, r.value, r.unit, extra))

print("\nwritten to %s: actuator_coefficients.csv, parallel_mechanism_coefficients.csv, actuator_heating_coefficients.csv, actuator_heating_ratios.csv, actuator_temperatures.csv," % os.path.relpath(HERE, ROOT).replace(os.sep, "/"))
print("   actuator_load.csv, ankle_motor_loss_division.csv, standing_loss_by_group.csv, standing_segments_by_session.csv, zero_torque_budget.csv")
