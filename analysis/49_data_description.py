"""Description of the recorded data and of the way the scripts of the package process them, computed from the released telemetry.

Every number is computed from the telemetry (data/, supplementary_tests/), from the two caches, from the coefficient file of the proposed
model and from result tables of the package.
The thresholds of the processing rules are not entered here: they are read from the source text of the scripts that set them (part F)
and then applied, so that the tables describe what the package does. If a rule is no longer found in a script, this script stops.

A  Recorded data by action class: segments, duration, frames and rows of the fit (g1power.bms_align, frames in the damping state
   left out), for each of the twelve action classes and for the groups (arm gestures, locomotion, all). For locomotion: number and
   summed duration of the moving windows per motion, for all windows and for those with enough BMS readings for the energy table.
B  Postures of the arm gestures in numbers, robot B (robot A logged no joint positions): mean angle and mean torque of the three
   waist joints and of the fourteen arm joints during the static hold, per gesture, as the mean over the segments of the segment
   means, with the standard deviation between segments; the torques of the one segment of robot A are listed beside them. Per
   gesture also: the preset of the gesture controller that the robot reports, the duration of the hold flag and of the static hold,
   and the stance class (deep or shallow, from the ankle pitch angle) before the motion and during the hold.
   The static hold is delimited as in 14_paper_model_comparison.py. In one segment the hold flag is already set in the first frame,
   before the arms move; for the posture table the start of the flag is therefore counted from the first flag frame after the arms
   start to move. For all other segments this is the same hold. static_hold_check.csv lists the segments for which the two differ
   and what the difference does to the measured net power of the hold; gesture_postures.csv holds both versions.
   static_hold_check_tables.csv gives the same comparison for the model. For both holds it lists the net power of the hold that the
   proposed model predicts with the coefficients fitted to the total power of all motions without the session of the segment (the
   definition of script 35, part C, which fills hold_net_power_predicted_W of Supplementary Table S1), and the division of the net
   power into arms, waist and legs with the coefficients fitted to all data (the definition of script 24, part 4). Rows: the segment
   in which the two holds differ, its gesture, the two-arm gestures and all gestures; for each of them one row with the hold as
   delimited in the package, one with the flag counted from the arm motion and one with the values stored in result files of the
   package. Columns: measured and predicted net power; mean, mean absolute value and largest absolute value of predicted minus
   measured over the segments; parts of arms, waist and legs and their sum; share of waist and legs in the measured value; number
   of segments in which this share exceeds one half. The rows of the segment also say whether its hold enters the drift analysis
   of holds (script 24, part 5), with how many BMS readings, and how many of these lie before the arm motion.
C  Timing of the telemetry: interval between frames (mean, median, percentiles, share above the limit of g1power.bms_align) and
   frame rate, by day; what a frame holds about its own formation (time stamp of the logger, receive time and age of the low-level
   state message, uptime counter, ages of the BMS and main-board messages), as found; time between fresh BMS readings over all
   segments, with the shares of its lengths in frames, and inside the moving windows; number of BMS updates that repeat the
   previous raw current value and are therefore not counted as fresh.
   Such an update is recognised in two ways: a frame in which one of the two raw BMS voltages changes while the raw current does
   not, or an interval between two changes (of any of the three raw values) that contains no gap of the log and is about twice
   the regular interval. How many fresh readings the rules of the alignment drop is listed as well.
D  Fields of the files: every field of a telemetry frame, of an action-result line and of the two manifest files, with its type,
   the days on which it exists, the column under which 01_load.py loads it and what the scripts use it for; the values, by day, of
   every field that describes a state, a mode or a configuration of the robot, of the controller or of the logger; a search of all
   field names for version, firmware, software, sdk, model, serial, hardware, build, revision and variant; controller state and
   commands by action class; the resolution (smallest step) of the reported joint torque, velocity and position by joint type; and
   the resolution of motor temperature, BMS current, BMS voltage, main-board current and main-board voltage. The name of a group
   of fields that appears as a path of its own, because some lines hold null in place of the group, is marked and is not a field.
E  Zero-torque power by battery pack in the four tests of Supplementary Note S1: one row per recording with the state of health
   that the BMS reports in the telemetry of the test, and the mean per pack over the recordings with the computer at its default
   load (tests (ii) to (iv)); the pack (state of health) of each of the nine sessions with the held-out bias of the session.
F  The rules by which the scripts delimit segments, sessions, rows of the fit, the standing before a motion, the static hold, the
   moving window of locomotion and the stance classes: thresholds, script and line, and what each rule yields on the data.

Result files (written into the folder of this script; CSV, UTF-8 without byte-order mark, line feed):
   data_by_action_class.csv, locomotion_moving_windows.csv, gesture_postures.csv, gesture_posture_summary.csv, static_hold_check.csv,
   static_hold_check_tables.csv, telemetry_timing.csv, telemetry_fields.csv, controller_state_values.csv,
   controller_by_action_class.csv, joint_signal_resolution.csv, other_signal_resolution.csv, zero_torque_power_by_pack.csv,
   session_battery_pack.csv, processing_rules.csv.
Scripts that must have run before: analysis/01_load.py and then analysis/03_sessions_offsets.py (caches frames.pkl and boot.pkl).
   Files that are read and are part of the package: g1_power_model_v2.json (coefficients fitted to all data, for the division of
   the net power); README.md (the line that states the software versions, last row of processing_rules.csv); the result tables
   analysis_supplementary/orin_load_test_phases.csv, cold_restart_test.csv, battery_swap_test.csv and voltage_scan_test.csv
   (scripts 28 to 30) and analysis/rev_per_session.csv (24_revision_analyses.py).
   Read for printed checks and for the last column of processing_rules.csv, if they exist: Supplementary_Table_S1.csv,
   analysis/sensor_statistics.csv (43), analysis/paper_fig7_stance_summary.csv (20) and analysis/rev2_stance_paired.csv (26).
   Read for the rows "as stored in the package" of static_hold_check_tables.csv and for the printed checks on them; these rows
   are written only if all of the files exist: Supplementary_Table_S1.csv, analysis/rev_gesture_decomposition.csv and
   analysis/rev_temperature_holds.csv (24), analysis/rev2_gesture_decomposition_with_factor.csv (26),
   analysis_supplementary/review3_share_variants.csv (34), analysis_supplementary/review4_net_power_models.csv (35) and
   console_output/24_revision_analyses.txt (the number of segments of the two-arm gestures and the number of them with a share
   above one half, which no table holds).
   The telemetry in data/ and supplementary_tests/ is read directly for parts D and E.
Usage, from the package folder: python analysis/49_data_description.py .

Conventions chosen here:
 - Duration of a segment: time from its first to its last frame. Rows of the fit: fresh BMS readings that pass g1power.bms_align,
   outside the damping state.
 - Moving window, standing before the motion, static hold and stance class: the rules of the package, read from the code (part F).
 - Posture table: static hold with the hold flag counted from the first flag frame after the arms start to move (see B).
 - Lags and frame counts are converted to seconds with the mean interval between consecutive frames of a segment (intervals below
   the limit of g1power.bms_align).
 - An interval between two BMS updates counts as "about twice the regular interval" when it is longer than 1.5 times the median
   interval; the number of updates it hides is the interval divided by the mean regular interval, rounded, minus one.
 - A field counts as holding a state, a mode or a configuration if it is in the list STATE_FIELDS below or if its name matches
   the search words; values are listed for fields with at most 60 distinct values.
 - A name counts as the name of a group of fields, and not as a field, if other fields lie below it (name/...).
 - Net power of a hold from the model: the definitions of the package are repeated without change. The copper-loss terms with
   the temperature factor and the two mechanical terms are averaged over the frames of the hold and over the standing before the
   motion, and the difference is taken; the two-arm gestures, the share of waist and legs (sum of the two parts over the sum of
   the measured net power) and the limit of one half follow script 24 (part 4), from which the two thresholds are read.
 - Drift analysis of holds: its rows are the rows of the fit with the hold flag set. A row lies before the arm motion if its
   frame precedes the first frame in which the arms move; with the flag counted from the arm motion the rows are those from the
   first flag frame after the arms start to move.
 - The key of a segment (date|segment) in a table of the package is compared with the keys of this run after the path separator
   in the segment name has been written as a forward slash on both sides, so that the result does not depend on the system.
 - Frame rate: number of frame intervals divided by the summed duration of the segments, which is one over the mean interval.
 - Lengths of the interval between fresh BMS readings: the two regular lengths are the two most frequent lengths in frames over
   all segments. The shares of the shorter intervals, of the two regular lengths and of the longer intervals add up to 100%; the
   share of the intervals that exceed the longer regular length by two frames or more is listed beside them.
 - Resolution of a joint signal: the smallest difference between its distinct values. A difference counts as a whole multiple of
   this step if its ratio to the step lies within 0.02 of a whole number, and a joint type counts as quantised if more than 99% of
   the differences between neighbouring distinct torque values are whole multiples of the step.
 - For the quantised joint types the table also holds step x 256 (torque), (2 pi / 256) / step (velocity) and (2 pi / 32768) /
   step (position). The factors 256 and 32768 were chosen here so that the steps can be read as gear ratios. This reading is an
   interpretation: the files do not say how the signals are scaled, and the three numbers do not agree for every joint type.
 - Resolution of the other signals: the step of the grid on which the distinct values lie. Differences between neighbouring
   distinct values that are smaller than twice the smallest difference count as single steps; every difference is counted in
   steps, and the step is the slope of the least-squares line through the distinct values against their count of steps. Where
   a value is written with fewer digits than its grid needs, this step is not the smallest difference."""
import sys, os, re, json, glob, csv, inspect, collections
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]; SUPP = os.path.join(ROOT, "analysis_supplementary")
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 300, "display.max_colwidth", 70)
def write(table, name): table.to_csv(os.path.join(HERE, name), index=False, encoding="utf-8", lineterminator="\n", float_format="%.6g")

# ================================================================== F (first part). rules read from the code of the package
RULES = []
def ref(script, pattern):
    """First line of a script of the package that matches the pattern: (script, line number, match)."""
    with open(os.path.join(ROOT, script), encoding="utf-8") as fh: src = fh.read().split("\n")
    for no, line in enumerate(src, 1):
        m = re.search(pattern, line)
        if m: return script, no, m
    sys.exit("49_data_description.py: a rule was not found in %s (pattern %s)" % (script, pattern))
def rule(item, text, refs, applied=""):
    RULES.append(dict(item=item, rule=text, set_in="; ".join("%s, line %d" % (s, n) for s, n, _ in refs), code=" | ".join(m.group(0) for _, _, m in refs), applied_to_the_data=applied))
G1, S01, S03, S14, S18, S20, S24, S26, S30, S35 = ("analysis/g1power.py", "analysis/01_load.py", "analysis/03_sessions_offsets.py", "analysis/14_paper_model_comparison.py", "analysis/18_innovation_checks.py",
    "analysis/20_paper_figures.py", "analysis/24_revision_analyses.py", "analysis/26_review2_checks.py", "analysis_supplementary/30_battery_and_voltage_tests.py", "analysis_supplementary/35_review4_checks.py")
c_robot = ref(S01, r'robot = "A" if "robotA" in batch else "B"'); c_action = ref(S01, r"action=norm_action\(segname\)")
c_boot = ref(S03, r'df\["boot_t"\] = df\.t - df\.tick / ([0-9.]+)'); c_jump = ref(S03, r"jump = df\.boot_t\.diff\(\)\.abs\(\) > ([0-9.]+)")
c_damp = ref(S20, r"k = \(meta_all\.fsm != (\d+)\)\.values")
c_cur = ref(G1, r"I = g\.(\w+)\.values"); c_fresh = ref(G1, r"fresh = np\.r_\[False, np\.diff\(I\) != 0\]")
c_maxdt = ref(G1, r"def bms_align\(df, X, fir=BMS_FIR, max_dt=([0-9.]+)\):"); c_row = ref(G1, r"if i < K or not ok\[i - K:i \+ 1\]\.all\(\): continue")
c_tref = ref(G1, r"np\.where\(\(segi < (\d+)\)\[:, None\], T, np\.nan\)")
c_gseg = ref(S14, r"if len\(gg\) < (\d+) or \(gg\.fsm == (\d+)\)\.any\(\): continue"); c_amove = ref(S14, r"mv = np\.where\(dq > ([0-9.]+)\)\[0\]")
c_flag = ref(S14, r"if hold\.sum\(\) < (\d+): continue"); c_pre = ref(S14, r'gg\["is_pre"\] = \(idx >= (\d+)\) & \(idx < ms - (\d+)\)')
c_hold = ref(S14, r'gg\["is_hold"\] = hold & \(dq < ([0-9.]+)\) & \(idx >= h0 \+ (\d+)\) & \(idx <= h1 - (\d+)\)'); c_gmin = ref(S14, r"if gg\.is_pre\.sum\(\) < (\d+) or gg\.is_hold\.sum\(\) < (\d+): continue")
c_dflag = ref(S24, r"hold_fr = df\.arm_holding\.fillna\(False\)\.astype\(bool\)\.values & \(df\.fsm != (\d+)\)\.values & after_mv"); c_dmin = ref(S24, r"groupby\(segid\[hm\]\) if len\(x\) >= (\d+)\}")
c_roll = ref(S24, r"rolling\((\d+), center=True, min_periods=1\)\.mean\(\) > ([0-9.]+)\)"); c_mmin = ref(S24, r"if mvv\.sum\(\) >= (\d+):")
c_win = ref(S24, r"w0\[sid\] = gg\.t\.values\[i0 \+ (\d+)\] - gg\.t\.values\[0\]; w1\[sid\] = gg\.t\.values\[i1 - (\d+)\]"); c_read = ref(S35, r"if inw\.sum\(\) < (\d+):")
c_quiet = ref(S20, r"quiet = \(np\.abs\(dq\)\.sum\(1\) < ([0-9.]+)\) & \(df\.fsm != (\d+)\)\.values"); c_armcu = ref(S20, r"d = df\[quiet & \(armcu < ([0-9.]+)\)\]\.copy\(\)")
c_ank = ref(S20, r'd\["qa_deg"\] = np\.degrees\(df\[\["q(\d+)", "q(\d+)"\]\]\.values\[iq\]\.mean\(1\)\)'); c_qmin = ref(S20, r"per = per\[per\.n >= (\d+)\]")
c_stance = ref(S20, r'np\.where\(pq\.qa < np\.degrees\((-[0-9.]+)\), "deep", "shallow"\)')
c_pair = ref(S26, r"pre = quiet & \(idx >= (\d+)\) & \(idx < am\[0\] - (\d+)\); post = quiet & \(idx >= am\[-1\] \+ (\d+)\)"); c_pmin = ref(S26, r"Qp = Q\[\(Q\.n_pre >= (\d+)\) & \(Q\.n_post >= (\d+)\)\]")
c_heat = ref(S18, r"if len\(idx\) < (\d+): continue"); c_block = ref(S30, r"\(\(d\.tick\.diff\(\) < 0\) \| \(dt > (\d+)\)\)\.cumsum\(\)")
c_kw = ref(S35, r'KW = dict\(fixed=\{"mech_pos": ([0-9.]+)\}, upper=\{"mech_neg": ([0-9.]+)\}\)'); c_tnet = ref(S35, r"cumcount\(\)\.values < (\d+)\)\[:, None\], Tg, np\.nan\)"); c_tdec = ref(S24, r"\(Tg - Tg\[:(\d+)\]\.mean\(0\)\)")
c_two = ref(S24, r'kind="two-arm" if weak >= ([0-9.]+) else "one-arm"'); c_half = ref(S24, r"/ x\.meas > ([0-9.]+)\)\.sum\(\)")
ref(S35, r'pred\[s_\] = Dseg\.loc\[s_\]\.values @ bvec \+ dpos\[s_\] \+ c\["mech_neg"\] \* dneg\[s_\]'); ref(S24, r'P\["arms"\], P\["waist"\], P\["legs"\] = contrib\(bj\)')          # the two definitions that part B repeats (predicted net power of a hold, its division) are still in the scripts
num = lambda c, i=1: float(c[2].group(i))
DAMP = int(num(c_damp)); CUR = c_cur[2].group(1); MAX_DT = inspect.signature(g.bms_align).parameters["max_dt"].default; K = len(g.BMS_FIR) - 1; N_TREF = int(num(c_tref))
assert MAX_DT == num(c_maxdt) and DAMP == int(num(c_gseg, 2)) == int(num(c_dflag)) == int(num(c_quiet, 2))
MIN_FRAMES, V_ARM_MOVE, MIN_FLAG = int(num(c_gseg)), num(c_amove), int(num(c_flag)); PRE_A, PRE_B = int(num(c_pre)), int(num(c_pre, 2)); V_ARM_STILL, HOLD_A, HOLD_B = num(c_hold), int(num(c_hold, 2)), int(num(c_hold, 3))
MIN_PRE, MIN_HOLD = int(num(c_gmin)), int(num(c_gmin, 2)); W_ROLL, V_LEG, MIN_MOVE = int(num(c_roll)), num(c_roll, 2), int(num(c_mmin)); WIN_A, WIN_B, MIN_READ = int(num(c_win)), int(num(c_win, 2)), int(num(c_read))
ANK = [int(num(c_ank)), int(num(c_ank, 2))]; STANCE_RAD = num(c_stance); BLOCK_GAP = num(c_block); MIN_DRIFT = int(num(c_dmin))
KW = dict(fixed={"mech_pos": num(c_kw)}, upper={"mech_neg": num(c_kw, 2)}); TWO_ARM, HALF = num(c_two), num(c_half); assert N_TREF == int(num(c_tnet)) == int(num(c_tdec))

# ================================================================== data
df = g.load(ROOT); tau, dq, T = g.arrays(df); Q = df[[f"q{j}" for j in range(29)]].values.astype(float)
tt = df.t.values; FSM = df.fsm.values; SEG = df.groupby("segid", sort=False).indices                     # frames of every segment, in time order (g.load sorts by time)
HOLD = (df.arm_holding == True).values.astype(bool); ARMSP = np.abs(dq[:, g.ARM]).sum(1); LEGSP = np.abs(dq[:, g.LEG]).sum(1)
dtf = df.groupby("segid", sort=False).t.diff().values; DT = float(dtf[dtf < MAX_DT].mean())               # mean interval between consecutive frames (s)
sec = lambda n: "%d frames (%.2f s)" % (n, n * DT)
XM = g.features(df, g.V2_SPEC); XM.insert(0, "const", 1.0); XM = g.tie_types(XM)                         # regressors of the proposed model for every frame, built as in the fitting scripts of the package
meta_all, XF = g.bms_align(df, XM); XF = XF[(meta_all.fsm != DAMP).values]; meta = meta_all[meta_all.fsm != DAMP]; mt = meta.t.values; msid = meta.segid.values
GEST = ["hands up", "heart", "high five", "hug", "reject", "shake hand", "xray"]
ORDER = ["stand still"] + GEST + g.LOCO + ["squat"]
KIND = dict({a: "arm gesture" for a in GEST}, **{a: "locomotion" for a in g.LOCO}, **{"stand still": "standing", "squat": "squat"})
NAME = {"stand still": "standing", "xray": "x-ray", "walk forward": "walking forward", "step in place": "stepping in place", "turn around": "turning"}          # terms of the article (README, "Names used in the files")
segs = df.groupby("segid", sort=False).agg(date=("date", "first"), robot=("robot", "first"), boot=("boot", "first"), action=("action", "first"), frames=("t", "size"), t0=("t", "min"), t1=("t", "max"))
segs["session"] = segs.boot + 1; segs["duration_s"] = segs.t1 - segs.t0
segs["damping_frames"] = pd.Series(FSM == DAMP).groupby(df.segid.values).sum().reindex(segs.index).values
segs["rows"] = pd.Series(msid).value_counts().reindex(segs.index).fillna(0).astype(int).values
assert set(segs.action) == set(ORDER), sorted(set(segs.action))
DAYS = sorted(segs.date.unique()); NO = pd.Series(np.arange(1, len(segs) + 1), index=segs.sort_values("t0").index)          # number of the segment in Supplementary Table S1 (order of the start time)
SEP = lambda s: s.replace("\\", "/"); OWN = {SEP(s): s for s in segs.index}          # the names of some segments hold a path separator: the tables of the package were written with "\", the caches of a run hold the separator of its system
own = lambda keys: [OWN.get(SEP(k_), k_) for k_ in keys]                                                 # key (date|segment) of a table of the package -> key of the same segment in this run
def table(path): f = os.path.join(ROOT, *path.split("/")); return pd.read_csv(f) if os.path.exists(f) else None          # a result table of the package, None if it is not there
S1 = table("Supplementary_Table_S1.csv")
if S1 is not None: S1.index = own(S1.date + "|" + S1.segment)

# ================================================================== A. data by action class
def cls(x, row, label, kind):
    return dict(row=row, action_class=label, name_in_article=NAME.get(label, label), kind=kind, segments=len(x), segments_with_rows_of_the_fit=int((x.rows > 0).sum()), segments_robot_A=int((x.robot == "A").sum()),
                segments_robot_B=int((x.robot == "B").sum()), sessions=x.session.nunique(), recording_days=x.date.nunique(), duration_min=x.duration_s.sum() / 60, share_of_duration_pct=100 * x.duration_s.sum() / segs.duration_s.sum(),
                segment_duration_median_s=x.duration_s.median(), frames=int(x.frames.sum()), frames_in_damping_state=int(x.damping_frames.sum()), rows_of_the_fit=int(x.rows.sum()), share_of_rows_pct=100 * x.rows.sum() / segs.rows.sum())
rowsA = [cls(segs[segs.action == a], "action class", a, KIND[a]) for a in ORDER]
rowsA += [cls(segs[segs.action.isin(GEST)], "group", "all arm gestures", "arm gesture"), cls(segs[segs.action.isin(g.LOCO)], "group", "all locomotion", "locomotion"),
          cls(segs[~segs.action.isin(g.LOCO)], "group", "all without locomotion", "standing, arm gestures, squat"), cls(segs, "group", "all segments", "all")]
TA = pd.DataFrame(rowsA); write(TA, "data_by_action_class.csv")

win = []
for sid in segs.index[segs.action.isin(g.LOCO)]:                                                           # window as in 24_revision_analyses.py (part 7) and 35_review4_checks.py (part D)
    idx = SEG[sid]; t = tt[idx]; mv = (pd.Series(LEGSP[idx]).rolling(W_ROLL, center=True, min_periods=1).mean() > V_LEG).values
    r = dict(segid=sid, action=segs.action[sid], session=segs.session[sid], legs_moving_frames=int(mv.sum()), window=0, in_energy_table=0)
    if mv.sum() >= MIN_MOVE:
        i0, i1 = np.where(mv)[0][[0, -1]]; t0, t1 = t[i0 + WIN_A], t[i1 - WIN_B]; ts = mt[msid == sid]; inw = (ts >= t0) & (ts <= t1)
        r.update(window=1, legs_moving_s=t[i1] - t[i0], window_start_s=t0 - t[0], window_end_s=t1 - t[0], window_s=t1 - t0, readings=int(inw.sum()), in_energy_table=int(inw.sum() >= MIN_READ), t0=t0, t1=t1)
    win.append(r)
WIN = pd.DataFrame(win).set_index("segid")
def wsum(x, label):
    w = x[x.window == 1]; e = x[x.in_energy_table == 1]
    return dict(motion=label, name_in_article=NAME.get(label, label), segments=len(x), sessions=x.session.nunique(), moving_windows=len(w), legs_moving_duration_sum_s=w.legs_moving_s.sum(), window_duration_sum_s=w.window_s.sum(),
                window_duration_mean_s=w.window_s.mean(), window_duration_min_s=w.window_s.min(), window_duration_max_s=w.window_s.max(), bms_readings_in_windows=int(w.readings.sum()),
                windows_in_energy_table=len(e), their_duration_sum_s=e.window_s.sum(), their_duration_mean_s=e.window_s.mean(), their_bms_readings=int(e.readings.sum()),
                windows_left_out_of_energy_table=len(w) - len(e), their_durations_s="; ".join("%.2f" % v for v in sorted(w.window_s[w.in_energy_table == 0])))
TW = pd.DataFrame([wsum(WIN[WIN.action == a], a) for a in g.LOCO] + [wsum(WIN, "all locomotion")]); write(TW, "locomotion_moving_windows.csv")

# ================================================================== B. postures of the arm gestures
JPOS = g.WAIST + g.ARM; KNEE = [g.JN.index("left_knee"), g.JN.index("right_knee")]; HIPP = [g.JN.index("left_hip_pitch"), g.JN.index("right_hip_pitch")]
def phases(idx):
    """Standing before the motion and static hold of a gesture segment, rules of 14_paper_model_comparison.py; a text if the segment is not used."""
    n = len(idx); ix = np.arange(n); a = ARMSP[idx]; h = HOLD[idx]; mv = np.where(a > V_ARM_MOVE)[0]
    if n < MIN_FRAMES: return "fewer than %d frames" % MIN_FRAMES
    if (FSM[idx] == DAMP).any(): return "frames in the damping state"
    if len(mv) == 0 or h.sum() < MIN_FLAG: return "no arm motion, or hold flag set in fewer than %d frames" % MIN_FLAG
    ms = mv[0]; h_after = h & (ix >= ms)
    if h_after.sum() < MIN_FLAG: return "hold flag set in fewer than %d frames after arm motion" % MIN_FLAG
    h0m, h1 = np.where(h_after)[0][[0, -1]]; h0 = h0m; still = h_after & (a < V_ARM_STILL)
    pre = (ix >= PRE_A) & (ix < ms - PRE_B); hdm = still & (ix >= h0m + HOLD_A) & (ix <= h1 - HOLD_B); hd = hdm
    if pre.sum() < MIN_PRE: return "standing before the motion shorter than %d frames" % MIN_PRE
    if hdm.sum() < MIN_HOLD: return "static hold shorter than %d frames" % MIN_HOLD
    return dict(pre=pre, hold=hd, hold_m=hdm, ms=ms, h0=h0, h0m=h0m, h1=h1)
# net power of a hold from the proposed model: coefficients, and the terms of every joint in every frame
MODEL = json.load(open(os.path.join(ROOT, "g1_power_model_v2.json"), encoding="utf-8")); assert MODEL["groups"] == g.ACT_GROUPS
JT = [re.sub(r"^(left|right)_", "", n) for n in g.JN]; GRP_OF = {t_: gn for gn, ts in g.ACT_GROUPS.items() for t_ in ts}; BJ = np.array([MODEL["b"][t_] for t_ in JT])          # per joint: joint type, coefficient group, coefficient fitted to all data
LARM = [j for j in g.ARM if g.JN[j].startswith("left_")]; RARM = [j for j in g.ARM if g.JN[j].startswith("right_")]
_, COEF = g.lobo_cv(meta, XF, meta.P_bms.values, meta.boot.values, **KW)                                  # coefficients fitted to the total power of all motions without one session: one column per session left out
TREF = pd.DataFrame(np.where((df.groupby("segid", sort=False).cumcount().values < N_TREF)[:, None], T, np.nan)).groupby(df.segid.values).transform("mean").values
CUT = tau ** 2 * (1.0 + g.ALPHA_CU * (T - TREF)); PMJ = tau * dq; MPOS = np.clip(PMJ, 0, None).sum(1); MNEG = np.clip(PMJ, None, 0).sum(1)          # squared torque with the temperature factor per joint; driving and braking mechanical power
assert all(np.allclose(CUT[:, [j for j, t_ in enumerate(JT) if GRP_OF[t_] == gn]].sum(1), XM["cu_" + gn].values) for gn in g.ACT_GROUPS) and np.allclose(MPOS, XM.mech_pos.values) and np.allclose(MNEG, XM.mech_neg.values)          # they add up to the regressors of g1power.features
def model_net(idx, pre, hold, boot):
    """Net power of a hold from the proposed model: mean over the frames of the hold minus mean over the standing before the motion. pred: copper-loss and mechanical terms with the coefficients fitted
       without the session of the segment, as in script 35 (part C). arms, waist, legs, left and right arm: copper-loss terms with the coefficients fitted to all data, as in script 24 (part 4)."""
    dm = lambda v: v[idx][hold].mean(0) - v[idx][pre].mean(0); D = dm(CUT); c = COEF[boot]; part = D * BJ
    return dict(pred=D @ np.array([c["cu_" + GRP_OF[t_]] for t_ in JT]) + c["mech_pos"] * dm(MPOS) + c["mech_neg"] * dm(MNEG), arms=part[g.ARM].sum(), waist=part[g.WAIST].sum(), legs=part[g.LEG].sum(), left=part[LARM].sum(), right=part[RARM].sum())
MROW = meta.index.values; MFLAG = HOLD[MROW]                                                              # rows of the fit: frame, and whether the hold flag is set (the rows of the drift analysis of holds, script 24, part 5)
gest = []; not_used = {}
for sid in segs.index[segs.action.isin(GEST)]:
    idx = SEG[sid]; p = phases(idx)
    if isinstance(p, str): not_used[sid] = p; continue
    t = tt[idx]; P = df.P_bms.values[idx]; pre, hd, hm = p["pre"], p["hold"], p["hold_m"]; ix = np.arange(len(idx)); qa = Q[idx][:, ANK].mean(1)
    aid = df.arm_id.values[idx][hm]; anm = df.arm_name.values[idx][hm]
    r = dict(segid=sid, no=NO[sid], action=segs.action[sid], robot=segs.robot[sid], session=segs.session[sid], date=segs.date[sid], standing_s=t[pre][-1] - t[pre][0], standing_frames=int(pre.sum()),
             flag_s=t[p["h1"]] - t[p["h0m"]], hold_frames_package=int(hd.sum()), hold_frames_before_arm_motion=int((hd & (ix < p["ms"])).sum()), flag_frames_before_arm_motion=int(HOLD[idx][:p["ms"]].sum()),
             hold_frames=int(hm.sum()), hold_s=t[hm][-1] - t[hm][0], net_package=P[hd].mean() - P[pre].mean(), net=P[hm].mean() - P[pre].mean(),
             ankle_before=qa[pre].mean(), ankle_hold=qa[hm].mean(), ankle_hold_package=qa[hd].mean(), knee_hold=Q[idx][hm][:, KNEE].mean(), hip_pitch_hold=Q[idx][hm][:, HIPP].mean(),
             preset_id=pd.Series(aid).mode().iloc[0], preset_name=pd.Series(anm).mode().iloc[0])
    r["q"] = np.degrees(Q[idx][hm][:, JPOS].mean(0)); r["tq"] = tau[idx][hm][:, JPOS].mean(0); r["q_pkg"] = np.degrees(Q[idx][hd][:, JPOS].mean(0)); r["tq_pkg"] = tau[idx][hd][:, JPOS].mean(0)
    for sfx, m in [("_package", hd), ("", hm)]: r.update({k_ + sfx: v for k_, v in model_net(idx, pre, m, segs.boot[sid]).items()})
    fr = np.searchsorted(idx, MROW[(msid == sid) & MFLAG])                                                  # frames, counted in the segment, of the rows of the fit with the hold flag set
    r.update(flag_readings=len(fr), flag_readings_before_arm_motion=int((fr < p["ms"]).sum()), flag_readings_from_arm_motion=int((fr >= p["h0m"]).sum()))
    gest.append(r)
GS = pd.DataFrame(gest).set_index("segid"); GB = GS[GS.robot == "B"]; GA = GS[GS.robot == "A"]
st = lambda v: np.where(np.isnan(v), "", np.where(v < STANCE_RAD, "deep", "shallow"))
GS["stance_before"] = st(GS.ankle_before.values); GS["stance_hold"] = st(GS.ankle_hold.values); GS["stance_hold_package"] = st(GS.ankle_hold_package.values); GB = GS[GS.robot == "B"]
sd = lambda a: a.std(0, ddof=1) if len(a) > 1 else np.full(a.shape[1], np.nan)
rowsP = []
for a in GEST:
    b = GB[GB.action == a]; ra = GA[GA.action == a]; qb = np.array(b.q.tolist()); tb = np.array(b.tq.tolist()); qp = np.array(b.q_pkg.tolist()); tp = np.array(b.tq_pkg.tolist()); ta = np.array(ra.tq.tolist())
    for k, j in enumerate(JPOS):
        rowsP.append(dict(gesture=a, name_in_article=NAME.get(a, a), joint=g.JN[j], segments_robot_B=len(b), angle_mean_deg=qb[:, k].mean(), angle_sd_between_segments_deg=sd(qb)[k], angle_min_deg=qb[:, k].min(), angle_max_deg=qb[:, k].max(),
                          torque_mean_Nm=tb[:, k].mean(), torque_sd_between_segments_Nm=sd(tb)[k], segments_robot_A=len(ra), torque_robot_A_Nm=ta[:, k].mean() if len(ra) else np.nan,
                          angle_mean_deg_hold_as_in_package=qp[:, k].mean(), torque_mean_Nm_hold_as_in_package=tp[:, k].mean()))
TP = pd.DataFrame(rowsP); write(TP.round(4), "gesture_postures.csv")

# requested hold and commands from the action-result files (robot B; there is none for 4 August)
ACT = collections.defaultdict(list); act_files = sorted(glob.glob(os.path.join(ROOT, "data", "**", "unitree_action_results.jsonl"), recursive=True)); act_empty = []
for f in act_files:
    parts = os.path.relpath(f, os.path.join(ROOT, "data")).split(os.sep); sid = parts[0][:10] + "|" + os.sep.join(parts[1:-1])
    with open(f, encoding="utf-8") as fh: lines = [json.loads(l) for l in fh if l.strip()]
    if not lines: act_empty.append(sid)
    ACT[sid] = lines
def fmt(v):
    if v is None: return "null"
    if isinstance(v, (bool, np.bool_)): return "true" if v else "false"
    if isinstance(v, (float, np.floating)): return "%d" % v if np.isfinite(v) and v == int(v) else "%.6g" % v
    if isinstance(v, (list, tuple)): return "[" + ", ".join(fmt(x) for x in v) + "]"
    return str(v)
def vkey(v): return (0, float(v), "") if isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)) else (1, 0.0, fmt(v))
def uniq(vals): return "; ".join(fmt(v) for v in sorted(set(tuple(v) if isinstance(v, list) else v for v in vals), key=vkey))
def act_values(sids, key, sub="operation_details"):
    out = []
    for s in sids:
        for o in ACT.get(s, []):
            if o.get("event") != "action_result": continue
            v = (o.get(sub) or {}).get(key) if sub else o.get(key)
            if v is not None: out.append(v)
    return out
rowsG = []
for a in GEST + ["all gestures"]:
    x = GS if a == "all gestures" else GS[GS.action == a]; b = x[x.robot == "B"]; ra = x[x.robot == "A"]; allseg = segs[segs.action.isin(GEST) if a == "all gestures" else (segs.action == a)]
    rowsG.append(dict(gesture=a, name_in_article=NAME.get(a, a), preset_id_reported=uniq(x.preset_id.astype(int)), preset_name_reported=uniq(x.preset_name),
        requested_hold_s_robot_B=uniq(act_values(allseg.index, "requested_hold_seconds")), segments_in_telemetry=len(allseg), segments_with_standing_and_hold=len(x), segments_robot_B=len(b), segments_robot_A=len(ra),
        hold_flag_duration_min_s_robot_B=b.flag_s.min(), hold_flag_duration_max_s_robot_B=b.flag_s.max(), static_hold_duration_mean_s_robot_B=b.hold_s.mean(), static_hold_duration_min_s_robot_B=b.hold_s.min(),
        static_hold_duration_max_s_robot_B=b.hold_s.max(), standing_before_duration_mean_s_robot_B=b.standing_s.mean(),
        hold_flag_duration_min_s_robot_A=ra.flag_s.min(), hold_flag_duration_max_s_robot_A=ra.flag_s.max(), static_hold_duration_mean_s_robot_A=ra.hold_s.mean(), standing_before_duration_mean_s_robot_A=ra.standing_s.mean(),
        robot_B_deep_before_motion=int((b.stance_before == "deep").sum()), robot_B_shallow_before_motion=int((b.stance_before == "shallow").sum()),
        robot_B_deep_during_hold=int((b.stance_hold == "deep").sum()), robot_B_shallow_during_hold=int((b.stance_hold == "shallow").sum()),
        robot_B_deep_before_and_shallow_during_hold=int(((b.stance_before == "deep") & (b.stance_hold == "shallow")).sum()),
        robot_B_deep_before_and_shallow_during_hold_as_in_package=int(((b.stance_before == "deep") & (b.stance_hold_package == "shallow")).sum()),
        ankle_pitch_before_motion_mean_deg=np.degrees(b.ankle_before.mean()), ankle_pitch_during_hold_mean_deg=np.degrees(b.ankle_hold.mean()), ankle_pitch_during_hold_min_deg=np.degrees(b.ankle_hold.min()),
        ankle_pitch_during_hold_max_deg=np.degrees(b.ankle_hold.max()), knee_during_hold_mean_deg=np.degrees(b.knee_hold.mean()), hip_pitch_during_hold_mean_deg=np.degrees(b.hip_pitch_hold.mean()),
        net_power_measured_W=x.net.mean(), net_power_measured_W_hold_as_in_package=x.net_package.mean()))
TG = pd.DataFrame(rowsG); write(TG.round(4), "gesture_posture_summary.csv")
diff = GS[(GS.hold_frames != GS.hold_frames_package) | (GS.hold_frames_before_arm_motion > 0)]; rowsH = []
for sid, r in diff.iterrows():
    rowsH.append(dict(row="segment", item="%s|%s" % (r.date, sid.split("|")[1]), no_in_table_S1=int(r.no), gesture=r.action, session=int(r.session), segments=1, hold_flag_frames_before_the_arms_move=int(r.flag_frames_before_arm_motion),
                      static_hold_frames_as_in_package=int(r.hold_frames_package), of_these_before_the_arms_move=int(r.hold_frames_before_arm_motion), static_hold_frames_flag_counted_after_arm_motion=int(r.hold_frames),
                      net_power_measured_W_as_in_package=r.net_package, net_power_measured_W_table_S1=S1.hold_net_power_measured_W.get(sid, np.nan) if S1 is not None else np.nan, net_power_measured_W_flag_counted_after_arm_motion=r.net,
                      stance_before_the_motion=r.stance_before, stance_during_hold_as_in_package=r.stance_hold_package, stance_during_hold_flag_counted_after_arm_motion=r.stance_hold))
for a in list(dict.fromkeys(diff.action)) + ["all gestures"]:
    x = GS if a == "all gestures" else GS[GS.action == a]
    rowsH.append(dict(row="mean over segments", item=a, gesture=a, segments=len(x), net_power_measured_W_as_in_package=x.net_package.mean(),
                      net_power_measured_W_table_S1=S1.hold_net_power_measured_W.reindex(x.index).mean() if S1 is not None else np.nan, net_power_measured_W_flag_counted_after_arm_motion=x.net.mean()))
TH = pd.DataFrame(rowsH); write(TH.round(4), "static_hold_check.csv")
# the same two holds in the model: predicted net power and its division, for the segments in which the holds differ, for their gesture, for the two-arm gestures and for all gestures
VERS = [("_package", "as delimited in the package"), ("", "flag counted from the arm motion")]; STORED = "as stored in the package"; yn = lambda b: "yes" if b else "no"; rowsN = []
def net_row(row, item, gestures, x, sfx, hold):
    """Net power of the hold over the segments x, measured and from the model; sfx selects the version of the hold. Share of waist and legs: sum of their parts over the sum of the measured net power."""
    meas, pred, arms, wl = x["net" + sfx], x["pred" + sfx], x["arms" + sfx], x["waist" + sfx] + x["legs" + sfx]; err = pred - meas
    return dict(row=row, item=item, gestures=gestures, hold=hold, segments=len(x), net_power_measured_W=meas.mean(), net_power_predicted_W=pred.mean(), bias_W=err.mean(), mean_absolute_error_W=err.abs().mean(), largest_error_W=err.abs().max(),
                arms_W=arms.mean(), waist_W=x["waist" + sfx].mean(), legs_W=x["legs" + sfx].mean(), waist_and_legs_W=wl.mean(), model_total_W=(arms + wl).mean(), waist_and_legs_share_of_measured_pct=100 * wl.sum() / meas.sum(),
                segments_with_share_above_one_half=int((wl / meas > HALF).sum()))
def two_arm(sfx):
    """Gestures in which the less loaded arm carries at least the share TWO_ARM of the arm part (means over the segments of the gesture), as in script 24 (part 4)."""
    lr = GS.groupby("action")[["left" + sfx, "right" + sfx]].mean(); return [a for a in GEST if lr.loc[a].min() / lr.loc[a].sum() >= TWO_ARM]
TWO = {sfx: two_arm(sfx) for sfx, _ in VERS}
dec, fac, shr, npm, rth = (table(f) for f in ("analysis/rev_gesture_decomposition.csv", "analysis/rev2_gesture_decomposition_with_factor.csv", "analysis_supplementary/review3_share_variants.csv", "analysis_supplementary/review4_net_power_models.csv",
                                             "analysis/rev_temperature_holds.csv"))
c24 = os.path.join(ROOT, "console_output", "24_revision_analyses.txt"); m24 = re.search(r"two-arm gestures \(([^)]*)\)\s+n=\s*(\d+): .*segments above \d+%: (\d+)", open(c24, encoding="utf-8").read()) if os.path.exists(c24) else None
HAVE = all(x is not None for x in (S1, dec, fac, shr, npm, rth, m24))                                     # the rows with the stored values are written if all these files are there
if HAVE: dec = dec.set_index("action"); rth.index = own(rth.segid); shr = shr[shr.variant == "proposed model, all data"].iloc[0]; npm = npm[npm.model.str.startswith("proposed ten-parameter model")].iloc[0]; s1n = S1[S1.in_net_power_set == 1]
for sid, r in diff.iterrows():
    item = "%s|%s" % (r.date, sid.split("|")[1])
    for (sfx, hold), n_flag, n_before in zip(VERS, [r.flag_readings, r.flag_readings_from_arm_motion], [r.flag_readings_before_arm_motion, 0]):
        rowsN.append(dict(net_row("segment", item, r.action, GS.loc[[sid]], sfx, hold), no_in_table_S1=int(r.no), in_drift_analysis_of_holds=yn(n_flag >= MIN_DRIFT), bms_readings_with_hold_flag=int(n_flag), of_these_before_the_arms_move=int(n_before)))
    if HAVE: rowsN.append(dict(row="segment", item=item, gestures=r.action, hold=STORED, segments=1, no_in_table_S1=int(r.no), net_power_measured_W=S1.hold_net_power_measured_W.get(sid, np.nan), net_power_predicted_W=S1.hold_net_power_predicted_W.get(sid, np.nan),
                               in_drift_analysis_of_holds=yn(S1.in_hold_drift_set.get(sid, 0) == 1), bms_readings_with_hold_flag=rth.hold_bms_samples.get(sid, np.nan), source="Supplementary_Table_S1.csv; analysis/rev_temperature_holds.csv"))
for a in dict.fromkeys(diff.action):
    rowsN += [net_row("mean over segments", a, a, GS[GS.action == a], sfx, hold) for sfx, hold in VERS]
    if HAVE: rowsN.append(dict(row="mean over segments", item=a, gestures=a, hold=STORED, segments=int(dec.n[a]), net_power_measured_W=dec.meas[a], arms_W=dec.arms[a], waist_W=dec.waist[a], legs_W=dec.legs[a], waist_and_legs_W=dec.waist[a] + dec.legs[a],
                               model_total_W=dec.arms[a] + dec.waist[a] + dec.legs[a], waist_and_legs_share_of_measured_pct=100 * dec.wl_share[a], source="analysis/rev_gesture_decomposition.csv"))
rowsN += [net_row("mean over segments", "two-arm gestures", "; ".join(TWO[sfx]), GS[GS.action.isin(TWO[sfx])], sfx, hold) for sfx, hold in VERS]
if HAVE: rowsN.append(dict(row="mean over segments", item="two-arm gestures", gestures="; ".join(a for a in GEST if dec.kind[a] == "two-arm"), hold=STORED, segments=int(m24.group(2)), net_power_measured_W=shr.measured, arms_W=shr.arms, waist_W=shr.waist, legs_W=shr.legs,
                           waist_and_legs_W=shr.waist + shr.legs, model_total_W=shr.model_total, waist_and_legs_share_of_measured_pct=shr.share_of_measured, segments_with_share_above_one_half=int(m24.group(3)),
                           source="analysis_supplementary/review3_share_variants.csv; analysis/rev_gesture_decomposition.csv (gestures); console_output/24_revision_analyses.txt (numbers of segments)"))
rowsN += [net_row("mean over segments", "all gestures", "all gestures", GS, sfx, hold) for sfx, hold in VERS]
if HAVE:
    w = fac.n / fac.n.sum()                                                                               # the table holds means by gesture: weighted with the number of segments they give the mean over all segments
    rowsN.append(dict(row="mean over segments", item="all gestures", gestures="all gestures", hold=STORED, segments=int(npm.segments), net_power_measured_W=s1n.hold_net_power_measured_W.mean(), net_power_predicted_W=s1n.hold_net_power_predicted_W.mean(),
                      bias_W=npm.bias, mean_absolute_error_W=npm.mae, largest_error_W=npm.largest, arms_W=(w * fac.arms).sum(), waist_W=(w * fac.waist).sum(), legs_W=(w * fac.legs).sum(), waist_and_legs_W=(w * (fac.waist + fac.legs)).sum(),
                      model_total_W=(w * fac.total).sum(), waist_and_legs_share_of_measured_pct=100 * (w * (fac.waist + fac.legs)).sum() / (w * fac.meas).sum(),
                      source="analysis_supplementary/review4_net_power_models.csv; Supplementary_Table_S1.csv; analysis/rev2_gesture_decomposition_with_factor.csv"))
NUMN = ["segments", "net_power_measured_W", "net_power_predicted_W", "bias_W", "mean_absolute_error_W", "largest_error_W", "arms_W", "waist_W", "legs_W", "waist_and_legs_W", "model_total_W", "waist_and_legs_share_of_measured_pct",
        "segments_with_share_above_one_half", "bms_readings_with_hold_flag", "of_these_before_the_arms_move"]
TN = pd.DataFrame(rowsN).reindex(columns=["row", "item", "no_in_table_S1", "gestures", "hold"] + NUMN[:-2] + ["in_drift_analysis_of_holds"] + NUMN[-2:] + ["source"]); write(TN.round(4), "static_hold_check_tables.csv")

# ================================================================== C. timing of the telemetry
TIM = []
def add(scope, name, value, unit, definition): TIM.append(dict(scope=scope, quantity=name, value=float(value), unit=unit, definition=definition))
grp = df.groupby("segid", sort=False); chg = lambda c: grp[c].diff().fillna(0).ne(0).values
fresh = chg(CUR); volt = chg("vraw0") | chg("vraw1"); anyc = fresh | volt; vonly = volt & ~fresh                 # fresh as in g1power.bms_align: the raw current differs from that of the preceding frame of the segment
df["dt"] = dtf; df["dtick"] = grp.tick.diff().values; df["t_bms"] = df.t - df.bms_age; df["d_bms"] = grp.t_bms.diff().values
D_INT = "interval between consecutive frames of a segment (time_unix)"
def intervals(mask):
    """Intervals between consecutive marked frames inside a segment: seconds, frames, whether a gap of the log lies inside, number of voltage-only updates inside, action class."""
    out = []
    for sid, idx in SEG.items():
        ia = np.where(mask[idx])[0]; t = tt[idx]; gap = ~(np.r_[True, np.diff(t) < MAX_DT]); vo = vonly[idx]
        for u, v in zip(ia[:-1], ia[1:]): out.append((t[v] - t[u], v - u, bool(gap[u + 1:v + 1].any()), int(vo[u + 1:v].sum()), segs.action[sid], segs.date[sid]))
    return pd.DataFrame(out, columns=["s", "frames", "gap", "voltage_only_inside", "action", "date"])
IV = intervals(fresh); IA = intervals(anyc)
REG = sorted(IV.frames.value_counts().index[:2].tolist()); LONG = REG[1] + 2; assert REG[1] == REG[0] + 1          # regular lengths of the interval between fresh readings: the two most frequent lengths in frames; LONG: clearly longer
reg = IA[~IA.gap]; med_any = reg.s.median(); mean_reg = reg.s[reg.s <= 1.5 * med_any].mean(); long_ = reg[reg.s > 1.5 * med_any]; silent_n = np.maximum(np.round(long_.s / mean_reg) - 1, 1)
def timing(scope, d, iv, ia, lg):
    x = d.dt.dropna().values; n = len(x)
    add(scope, "segments", d.segid.nunique(), "", "segments (telemetry files)")
    add(scope, "frames", len(d), "", "frames (lines of the telemetry files)")
    add(scope, "frame_intervals", n, "", "number of intervals: " + D_INT)
    add(scope, "frame_interval_mean", x.mean(), "s", "mean " + D_INT + ", gaps of the log included")
    add(scope, "frame_interval_mean_below_limit", x[x < MAX_DT].mean(), "s", "mean of the intervals below %g s; used to convert frames to seconds" % MAX_DT)
    add(scope, "frame_interval_median", np.median(x), "s", "median " + D_INT)
    for q_, nm, th in [(.01, "p01", "1st"), (.05, "p05", "5th"), (.95, "p95", "95th"), (.99, "p99", "99th")]: add(scope, "frame_interval_" + nm, np.quantile(x, q_), "s", "%s percentile of the %s" % (th, D_INT))
    add(scope, "frame_interval_min", x.min(), "s", "shortest " + D_INT); add(scope, "frame_interval_max", x.max(), "s", "longest " + D_INT)
    add(scope, "frame_intervals_at_or_above_limit", (x >= MAX_DT).sum(), "", "intervals of %g s or more (the alignment of g1power.bms_align accepts intervals below %g s)" % (MAX_DT, MAX_DT))
    add(scope, "frame_intervals_at_or_above_limit_share", 100 * (x >= MAX_DT).mean(), "%", "share of the frame intervals of %g s or more" % MAX_DT)
    add(scope, "frame_rate_from_mean_interval", 1 / x.mean(), "Hz", "one over the mean frame interval")
    add(scope, "frame_rate_frames_per_second_of_telemetry", n / d.groupby("segid").t.agg(lambda v: v.max() - v.min()).sum(), "Hz", "number of frame intervals divided by the summed duration of the segments; the same as one over the mean frame interval")
    add(scope, "frame_rate_from_mean_interval_below_limit", 1 / x[x < MAX_DT].mean(), "Hz", "one over the mean of the frame intervals below %g s: frame rate with the gaps of the log left out" % MAX_DT)
    add(scope, "lowstate_age_median", 1000 * d.ls_age.median(), "ms", "median of lowstate_age_seconds: age of the low-level state message of a frame at the time stamp of the frame")
    add(scope, "lowstate_age_p99", 1000 * d.ls_age.quantile(.99), "ms", "99th percentile of lowstate_age_seconds"); add(scope, "lowstate_age_max", 1000 * d.ls_age.max(), "ms", "largest lowstate_age_seconds")
    add(scope, "time_stamp_identity_max_difference", 1000 * (d.t - d.ls_t - d.ls_age).abs().max(), "ms", "largest |time_unix - lowstate_timestamp - lowstate_age_seconds|: zero means that the age is the difference of the two time stamps")
    add(scope, "tick_counts_per_second", d.dtick.sum() / d.dt.sum(), "1/s", "increase of lowstate/tick per second of time_unix, over all frame intervals: the uptime counter counts milliseconds")
    add(scope, "tick_increment_median", d.dtick.median(), "ms", "median increase of lowstate/tick between consecutive frames")
    add(scope, "tick_odd_share", 100 * (d.tick % 2).mean(), "%", "share of the frames whose tick value is odd")
    add(scope, "bms_message_age_median", d.bms_age.median(), "s", "median of bms_age_seconds: age of the BMS message of a frame"); add(scope, "bms_message_age_max", d.bms_age.max(), "s", "largest bms_age_seconds")
    add(scope, "mainboard_message_age_median", d.mb_age.median(), "s", "median of mainboard_age_seconds"); add(scope, "mainboard_message_age_max", d.mb_age.max(), "s", "largest mainboard_age_seconds")
    db = d.d_bms.dropna().values
    add(scope, "frames_with_the_bms_message_of_the_frame_before", (np.abs(db) < 1e-3).sum(), "", "frame pairs in which time_unix - bms_age_seconds, the receive time of the BMS message, is the same within 1 ms: the frame repeats the message of the frame before")
    add(scope, "bms_message_time_step_min", db.min(), "s", "smallest difference of the receive time of the BMS message between consecutive frames")
    add(scope, "bms_message_time_step_median", np.median(db), "s", "median difference of the receive time of the BMS message between consecutive frames")
    nf = int(fresh[d.index].sum()); nv = int(vonly[d.index].sum()); ns = int(silent_n[lg.index].sum()) if len(lg) else 0
    D_F = "time between consecutive frames with a fresh BMS reading (bms/%s differs from the preceding frame of the segment)" % CUR.replace("cur_raw", "current_raw")
    add(scope, "bms_fresh_frames", nf, "", "frames with a fresh BMS reading"); add(scope, "bms_fresh_intervals", len(iv), "", "number of intervals: " + D_F)
    add(scope, "bms_fresh_interval_mean", iv.s.mean(), "s", "mean " + D_F); add(scope, "bms_fresh_interval_median", iv.s.median(), "s", "median " + D_F)
    add(scope, "bms_fresh_interval_p01", iv.s.quantile(.01), "s", "1st percentile, " + D_F); add(scope, "bms_fresh_interval_p99", iv.s.quantile(.99), "s", "99th percentile, " + D_F)
    add(scope, "bms_fresh_interval_share_shorter_than_%d_frames" % REG[0], 100 * (iv.frames < REG[0]).mean(), "%", "share of these intervals that are shorter than %d frames, the shorter of the two regular lengths (the two most frequent lengths over all segments)" % REG[0])
    for k_ in REG: add(scope, "bms_fresh_interval_share_%d_frames" % k_, 100 * (iv.frames == k_).mean(), "%", "share of these intervals that are %d frames long" % k_)
    add(scope, "bms_fresh_interval_share_longer_than_%d_frames" % REG[1], 100 * (iv.frames > REG[1]).mean(), "%", "share of these intervals that are longer than %d frames, the longer of the two regular lengths; with the three shares before it this adds up to 100%%" % REG[1])
    add(scope, "bms_fresh_interval_share_%d_frames_or_more" % LONG, 100 * (iv.frames >= LONG).mean(), "%", "share of these intervals that are %d frames long or longer, at least two frames more than the longer regular length; part of the share longer than %d frames" % (LONG, REG[1]))
    add(scope, "bms_voltage_only_updates", nv, "", "frames in which bms/voltage_raw[0] or [1] differs from the preceding frame and bms/current_raw does not: a BMS update that repeats the raw current and is not counted as fresh")
    add(scope, "bms_updates_repeating_all_raw_values", ns, "", "BMS updates that repeat current and both voltages, inferred from intervals between changes of any raw value that hold no gap of the log and are longer than 1.5 times the median interval")
    add(scope, "bms_updates", nf + nv + ns, "", "BMS updates recognised: fresh readings, voltage-only updates and updates that repeat all raw values")
    add(scope, "bms_updates_repeating_the_current_share", 100 * (nv + ns) / (nf + nv + ns), "%", "share of the BMS updates that repeat the previous raw current and are not counted as fresh")
    r_ = ia[~ia.gap]
    add(scope, "bms_update_interval_any_raw_value_mean", r_.s.mean(), "s", "mean time between consecutive changes of any of the three raw BMS values (current, two voltages), intervals without a gap of the log")
    add(scope, "bms_update_interval_any_raw_value_median", r_.s.median(), "s", "median of the same intervals")
for sc, d in [("all days", df)] + [(day, df[df.date == day]) for day in DAYS]:
    m_ = (lambda x: x) if sc == "all days" else (lambda x, sc=sc: x[x.date == sc])
    timing(sc, d, m_(IV), m_(IA), m_(long_))
# what the alignment drops
first_k = np.zeros(len(df), bool); gap_k = np.zeros(len(df), bool)
for sid, idx in SEG.items():
    ok = np.r_[True, np.diff(tt[idx]) < MAX_DT]; i = np.arange(len(idx)); first_k[idx] = i < K
    bad = np.array([not ok[max(j - K, 0):j + 1].all() for j in i]); gap_k[idx] = bad & (i >= K)
would = vonly & ~first_k & ~gap_k & (FSM != DAMP)
add("all days", "fresh_readings_in_the_first_frames_of_a_segment", (fresh & first_k).sum(), "", "fresh readings with fewer than %d preceding frames in the segment: not rows of the fit" % K)
add("all days", "fresh_readings_after_a_gap_of_the_log", (fresh & gap_k).sum(), "", "fresh readings for which one of the %d frame intervals up to the reading is %g s or longer: not rows of the fit" % (K + 1, MAX_DT))
add("all days", "fresh_readings_passing_the_alignment", len(meta_all), "", "fresh readings that pass g1power.bms_align")
add("all days", "of_these_in_the_damping_state", len(meta_all) - len(meta), "", "of these, readings in the damping state (fsm id %d): not rows of the fit" % DAMP)
add("all days", "rows_of_the_fit", len(meta), "", "rows of the fit"); add("all days", "segments_with_rows_of_the_fit", meta.segid.nunique(), "", "segments with at least one row of the fit")
add("all days", "voltage_only_updates_that_would_be_rows", would.sum(), "", "voltage-only BMS updates that pass the same rules and would be rows of the fit if they were counted as fresh")
add("all days", "voltage_only_updates_that_would_be_rows_share", 100 * would.sum() / (len(meta) + would.sum()), "%", "these updates as a share of the rows of the fit plus these updates")
loco_f = df.action.isin(g.LOCO).values
for lab, m_ in [("locomotion", loco_f), ("without_locomotion", ~loco_f), ("standing", (df.action == "stand still").values)]:
    add("all days", "bms_voltage_only_updates_share_" + lab, 100 * (vonly & m_).sum() / ((fresh | vonly) & m_).sum(), "%", "voltage-only updates as a share of the fresh readings plus voltage-only updates, segments: " + lab.replace("_", " "))
# inside the moving windows
gr, gf, vo_in, fr_in = [], [], 0, 0
for sid, w in WIN[WIN.window == 1].iterrows():
    idx = SEG[sid]; t = tt[idx]; inside = (t >= w.t0) & (t <= w.t1); tf_ = t[fresh[idx] & inside]; gf += np.diff(tf_).tolist(); vo_in += int((vonly[idx] & inside).sum()); fr_in += len(tf_)
    if w.in_energy_table: ts = mt[msid == sid]; gr += np.diff(ts[(ts >= w.t0) & (ts <= w.t1)]).tolist()
gr, gf = np.array(gr), np.array(gf); D_W = "time between consecutive BMS readings (rows of the fit) inside the moving windows of the %d locomotion segments of the energy table" % int(WIN.in_energy_table.sum())
add("moving windows", "bms_reading_intervals", len(gr), "", "number of intervals: " + D_W); add("moving windows", "bms_reading_interval_mean", gr.mean(), "s", "mean " + D_W)
add("moving windows", "bms_reading_interval_median", np.median(gr), "s", "median " + D_W); add("moving windows", "bms_reading_interval_min", gr.min(), "s", "shortest " + D_W); add("moving windows", "bms_reading_interval_max", gr.max(), "s", "longest " + D_W)
add("moving windows", "bms_fresh_interval_mean_all_windows", gf.mean(), "s", "mean time between consecutive fresh readings inside the moving windows of all %d locomotion segments (%d intervals)" % (int(WIN.window.sum()), len(gf)))
add("moving windows", "bms_fresh_readings_all_windows", fr_in, "", "fresh readings inside the moving windows of all %d locomotion segments" % int(WIN.window.sum()))
add("moving windows", "bms_voltage_only_updates_all_windows", vo_in, "", "voltage-only BMS updates inside these windows")
TT = pd.DataFrame(TIM); TT["value"] = TT.value.round(6); write(TT, "telemetry_timing.csv"); tv = TT.set_index(["scope", "quantity"]).value

# ================================================================== D. fields of the files
CAP = 60; WORDS = r"version|firmware|software|sdk|model|serial|hardware|build|revision|variant"
def leaves(o, pre=""):
    if isinstance(o, dict):
        for k_, v in o.items(): yield from leaves(v, pre + "/" + k_ if pre else k_)
    elif isinstance(o, list) and o and isinstance(o[0], dict):
        for e in o: yield from leaves(e, pre + "[]")
    else: yield pre, o
def tname(v):
    if v is None: return "null"
    if isinstance(v, bool): return "true/false"
    if isinstance(v, int): return "integer"
    if isinstance(v, float): return "number"
    if isinstance(v, str): return "text"
    return "list of %d" % len(v)
class Scan:
    def __init__(self): self.lines = collections.Counter(); self.files = collections.Counter(); self.present = {}; self.nulls = collections.Counter(); self.types = {}; self.values = {}; self.over = set(); self.order = []
    def line(self, day, o):
        self.lines[day] += 1; seen = set()
        for p, v in leaves(o):
            if p not in self.present: self.present[p] = collections.Counter(); self.types[p] = []; self.values[p] = {}; self.order.append(p)
            if p not in seen:
                seen.add(p)
                if v is None: self.nulls[p] += 1
                else: self.present[p][day] += 1
            tn = tname(v)
            if tn not in self.types[p]: self.types[p].append(tn)
            if p in self.over: continue
            key = tuple(v) if isinstance(v, list) else v
            if (p, key) in seen: continue
            seen.add((p, key)); d = self.values[p]; c = d.setdefault(day, collections.Counter()); c[key] += 1
            if len(set().union(*[set(x) for x in d.values()])) > CAP: self.over.add(p)
    def distinct(self, p): return sorted(set().union(*[set(x) for x in self.values[p].values()]), key=vkey)
    def groups(self): return [p for p in self.order if any(q.startswith(p + "/") or q.startswith(p + "[]") for q in self.order)]          # names of groups of fields: a path of their own only because a line holds null in place of the group
    def fields(self): gr = set(self.groups()); return [p for p in self.order if p not in gr]
GROUP = "group of fields"
TEL, ARES = Scan(), Scan(); tel_files = sorted(glob.glob(os.path.join(ROOT, "data", "**", "*telemetry.jsonl"), recursive=True)); FNAME = collections.defaultdict(collections.Counter)
for f in tel_files:
    day = os.path.relpath(f, os.path.join(ROOT, "data")).split(os.sep)[0][:10]; TEL.files[day] += 1; FNAME[day][os.path.basename(f)] += 1
    with open(f, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line: TEL.line(day, json.loads(line))
for f in act_files:
    day = os.path.relpath(f, os.path.join(ROOT, "data")).split(os.sep)[0][:10]; ARES.files[day] += 1
    with open(f, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line: ARES.line(day, json.loads(line))
MAN = {}                                                                                                   # manifest files: column -> day -> values
for f in sorted(glob.glob(os.path.join(ROOT, "data", "*", "manifest.csv"))):
    day = os.path.basename(os.path.dirname(f))[:10]
    with open(f, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            for k_, v in r.items(): MAN.setdefault(k_, {}).setdefault(day, []).append(v)
SRC01 = open(os.path.join(HERE, "01_load.py"), encoding="utf-8").read()
LOADED = {          # field of the telemetry frame: (column or columns of frames.pkl written by 01_load.py, what the scripts use it for)
    "time_unix": ("t", "time stamp of the frame, written by the logger (Unix time, s)"), "lowstate_timestamp": ("ls_t", "time at which the low-level state message of the frame was received (s)"),
    "lowstate_age_seconds": ("ls_age", "age of the low-level state message at the time stamp of the frame (s)"), "bms_age_seconds": ("bms_age", "age of the BMS message (s)"),
    "mainboard_age_seconds": ("mb_age", "age of the main-board message (s)"), "lowstate/tick": ("tick", "uptime counter of the robot (ms); the sessions are identified from it (03_sessions_offsets.py)"),
    "lowstate/mode_pr": ("mode_pr", "mode flag of the parallel joints; not used by the scripts"), "lowstate/mode_machine": ("mode_machine", "machine mode reported with the low-level state; not used by the scripts"),
    "lowstate/max_motor_temperature": ("maxT", "highest motor temperature of the frame"), "lowstate/max_motor_temperature_joint": ("maxT_joint", "joint of the highest motor temperature"),
    "lowstate/mechanical_power_sum_w": ("mech_sum", "sum of torque times velocity over the joints, as written in the file; not used"), "lowstate/mechanical_power_abs_sum_w": ("mech_abs", "sum of |torque times velocity|, as written in the file; not used"),
    "lowstate/motors[]/name": ("joint_names.json", "joint names; their order is the order of the columns"), "lowstate/motors[]/tau_est": ("tau0..tau28", "joint torque of Eq. (2) (N m)"),
    "lowstate/motors[]/dq": ("dq0..dq28", "joint velocity (rad/s)"), "lowstate/motors[]/q": ("q0..q28", "joint position (rad)"), "lowstate/motors[]/ddq": ("ddq0..ddq28", "joint acceleration; not used"),
    "lowstate/motors[]/temperature": ("T0..T28", "motor temperature (degC)"), "lowstate/motors[]/vol": ("vol0..vol28", "supply voltage reported by the motor (V); used in the offset checks only"),
    "lowstate/motors[]/motorstate_raw": ("ms0..ms28", "state word of the motor"), "bms/soc_percent": ("soc", "state of charge (%)"), "bms/soh_percent": ("soh", "state of health of the battery pack (%)"),
    "bms/current_raw": ("cur_raw", "raw BMS current (mA); a change marks a fresh BMS reading (g1power.bms_align)"), "bms/current_a": ("cur_a", "BMS current (A); BMS power = voltage_v x |current_a| (g1power.load)"),
    "bms/voltage_v": ("volt_v", "pack voltage (V); BMS power = voltage_v x |current_a|"), "bms/voltage_raw": ("vraw0..vraw2", "raw BMS voltages (mV); element 0 is voltage_v"),
    "bms/pack_power_w": ("pack_w", "pack power as written in the file; not used as the target"), "bms/temperature_raw": ("bmsT0..bmsT11", "temperatures of the battery pack"),
    "mainboard/value_raw": ("mb_value0..mb_value5", "main-board voltage (element 0, V) and current (element 2, A); main-board power = element 0 x element 2 (g1power.load)"),
    "mainboard/temperature_raw": ("mb_temperature0..mb_temperature5", "main-board temperature (element 0)"), "mainboard/fan_state_raw": ("mb_fan_state0..mb_fan_state5", "fan state"), "mainboard/state_raw": ("mb_state0..mb_state5", "state word"),
    "secondary_imu/rpy": ("imu_rpy0..imu_rpy2", "roll, pitch, yaw of the trunk"), "secondary_imu/gyroscope": ("imu_gyr0..imu_gyr2", "angular rate"), "secondary_imu/accelerometer": ("imu_acc0..imu_acc2", "acceleration"),
    "fsm/id": ("fsm", "state of the motion controller; %d is the zero-torque damping state" % DAMP), "fsm/ok": ("fsm_ok", "ok flag of the fsm entry; not used"), "monitor_state": ("monitor", "monitor state written by the logger; not used"),
    "profile": ("profile", "profile label written by the logger; not used"), "arm_action_state/json/id": ("arm_id", "number of the gesture preset"), "arm_action_state/json/name": ("arm_name", "name of the gesture preset"),
    "arm_action_state/json/holding": ("arm_holding", "hold flag of the gesture controller; delimits the static hold")}
for p, (col, _) in LOADED.items():
    assert ('"%s"' % p.replace("[]", "").split("/")[-1]) in SRC01 and (col.split("..")[0] in df.columns or col.endswith(".json")), p
sign = df.groupby("date").pack_w.agg(lambda x: "negative" if (x < 0).all() else "positive" if (x > 0).all() else "mixed")
NOTE = {"bms/pack_power_w": "sign by day: " + "; ".join("%s %s" % (d_, s_) for d_, s_ in sign.items()) + "; its magnitude differs from voltage_v x |current_a| by at most %.2g W" % (df.pack_w.abs() - df.P_bms).abs().max(),
        "bms/current_raw": "current_raw / 1000 differs from current_a by at most %.2g A" % (df.cur_a - df.cur_raw / 1000).abs().max(), "bms/voltage_raw": "element 0 / 1000 differs from voltage_v by at most %.2g V; element 2 is %s in every frame" % (
        (df.volt_v - df.vraw0 / 1000).abs().max(), uniq(df.vraw2.tolist())), "lowstate/motors[]/temperature": "one value per motor in every frame; smallest step between distinct values %g" % np.diff(np.unique(T)).min()}
def field_rows(kind, sc, loaded):
    rows = [dict(file=kind, field="(number of lines)", value_type="", **{"lines_with_value_" + d_: sc.lines[d_] for d_ in DAYS})]; gr = sc.groups()
    for p in sorted(sc.order):
        if p in gr:          # not a field
            rows.append(dict(file=kind, field=p, value_type=GROUP, note="name of a group of fields, not a field: listed because some lines hold null in place of the group (lines_null_all_days)", lines_null_all_days=sc.nulls[p],
                             **{"lines_with_value_" + d_: sc.present[p][d_] for d_ in DAYS})); continue
        dv = sc.distinct(p); nd = "more than %d" % CAP if p in sc.over else str(len(dv)); col, use = loaded.get(p, ("", ""))
        rows.append(dict(file=kind, field=p, value_type=" or ".join(sc.types[p]), column_in_frames_cache=col, used_as=use, name_contains=", ".join(sorted(set(m.lower() for m in re.findall(WORDS + "|mode", p, flags=re.I)))),
                         distinct_values=nd, values="; ".join(fmt(v) for v in dv) if p not in sc.over and len(dv) <= 12 else "", note=NOTE.get(p, ""), lines_null_all_days=sc.nulls[p], **{"lines_with_value_" + d_: sc.present[p][d_] for d_ in DAYS}))
    return rows
rowsF = field_rows("telemetry frame", TEL, LOADED) + field_rows("action-result line", ARES, {})
rowsF.append(dict(file="manifest.csv", field="(number of lines)", value_type="", **{"lines_with_value_" + d_: max([len(v.get(d_, [])) for v in MAN.values()] or [0]) for d_ in DAYS}))
for k_ in sorted(MAN):
    dv = sorted(set(v for d_ in MAN[k_].values() for v in d_))
    rowsF.append(dict(file="manifest.csv", field=k_, value_type="text", column_in_frames_cache="", used_as="", name_contains=", ".join(sorted(set(m.lower() for m in re.findall(WORDS + "|mode", k_, flags=re.I)))),
                      distinct_values=str(len(dv)) if len(dv) <= CAP else "more than %d" % CAP, values="; ".join(dv) if len(dv) <= 6 else "", note="", lines_null_all_days=0, **{"lines_with_value_" + d_: len(MAN[k_].get(d_, [])) for d_ in DAYS}))
TF = pd.DataFrame(rowsF); TF = TF[["file", "field", "value_type", "column_in_frames_cache", "used_as", "name_contains", "distinct_values", "values", "note", "lines_null_all_days"] + ["lines_with_value_" + d_ for d_ in DAYS]]
write(TF, "telemetry_fields.csv")
STATE_FIELDS = ["network_interface", "monitor_state", "profile", "fsm/id", "fsm/ok", "fsm/code", "fsm/error", "lowstate/mode_machine", "lowstate/mode_pr", "lowstate/motors[]/motorstate_raw",
                "mainboard/state_raw", "mainboard/fan_state_raw", "arm_action_state/json/id", "arm_action_state/json/name", "bms/soh_percent"]
rowsS = [dict(file="telemetry frame", field="(name of the telemetry file)", day=d_, value=n_, lines_or_files=c_) for d_ in DAYS for n_, c_ in sorted(FNAME[d_].items())]
rowsS += [dict(file="telemetry frame", field="(telemetry files)", day=d_, value=str(TEL.files[d_]), lines_or_files=TEL.files[d_]) for d_ in DAYS] + [dict(file="action-result line", field="(action-result files)", day=d_, value=str(ARES.files[d_]), lines_or_files=ARES.files[d_]) for d_ in DAYS]
named = [p for sc in (TEL, ARES) for p in sc.order if re.search(WORDS, p, flags=re.I)] + [k_ for k_ in MAN if re.search(WORDS, k_, flags=re.I)]
for kind, sc, sel in [("telemetry frame", TEL, [p for p in TEL.order if p in STATE_FIELDS or re.search(WORDS + "|mode", p, flags=re.I)]), ("action-result line", ARES, [p for p in ARES.order if p not in ARES.over or re.search(WORDS + "|mode", p, flags=re.I)])]:
    for p in sorted(sel):
        for d_ in DAYS:
            c = sc.values[p].get(d_, {})
            if p in sc.over: rowsS.append(dict(file=kind, field=p, day=d_, value="more than %d distinct values" % CAP, lines_or_files=sc.present[p][d_])); continue
            for v in sorted(c, key=vkey): rowsS.append(dict(file=kind, field=p, day=d_, value=fmt(v), lines_or_files=c[v]))
            if not c: rowsS.append(dict(file=kind, field=p, day=d_, value="(field not in the files of this day)", lines_or_files=0))
TS = pd.DataFrame(rowsS); write(TS, "controller_state_values.csv")
def counts(s): return "; ".join("%s: %d" % (fmt(k_), v) for k_, v in sorted(collections.Counter(s).items(), key=lambda kv: vkey(kv[0])))
rowsC = []
for a in ORDER:
    x = df[df.action == a]; sids = segs.index[segs.action == a]; hx = x[HOLD[x.index]]; fl = [s for s in sids if ACT.get(s)]; n_cmd = [sum(o.get("event") == "action_result" for o in ACT[s]) for s in fl]
    rowsC.append(dict(action_class=a, name_in_article=NAME.get(a, a), segments=len(sids), fsm_id_frames=counts(x.fsm.values), profile_frames=counts([None if v is None or v != v else v for v in x.profile.values]),
        arm_preset_while_hold_flag_is_set=counts(["%d %s" % (i_, n_) for i_, n_ in zip(hx.arm_id.values, hx.arm_name.values)]), segments_with_action_results=len(fl), action_type=uniq(act_values(sids, "action_type", None)),
        action_name=uniq(act_values(sids, "action_name", None)), action_id=uniq(act_values(sids, "action_id", None)), native_action_id=uniq(act_values(sids, "native_action_id")), commanded_velocity=uniq(act_values(sids, "velocity")),
        command_duration_s=uniq(act_values(sids, "command_duration_seconds")), commands_per_segment=uniq(n_cmd), requested_hold_s=uniq(act_values(sids, "requested_hold_seconds")),
        completion_condition=uniq(act_values(sids, "completion_condition")), active_fsm_id=uniq(act_values(sids, "active_fsm_id"))))
TC = pd.DataFrame(rowsC); write(TC, "controller_by_action_class.csv")
TOL_STEP, PCT_QUANT = 0.02, 99          # a difference is a whole multiple of the step if its ratio to the step lies within TOL_STEP of a whole number; a joint type is quantised if this holds for more than PCT_QUANT % of the torque differences
F_256, F_32768 = 256, 32768             # factors chosen here: with them the steps of the quantised joint types read as gear ratios, which is an interpretation (see the conventions at the top)
def step(v):
    """Smallest difference between distinct values, the share of the differences between neighbouring distinct values that are whole multiples of it, number of distinct values."""
    u = np.unique(v[np.isfinite(v)]); d = np.diff(u)
    if len(d) == 0: return np.nan, np.nan, len(u)
    s = d.min(); r = d / s; return s, 100 * (np.abs(r - np.round(r)) < TOL_STEP).mean(), len(u)
def grid(v):
    """Grid on which the distinct values lie. The differences between neighbouring distinct values that are smaller than twice the smallest difference are single steps. Every difference is counted in steps
       (divided by the step and rounded), first with the mean single step and then with the fitted step, and the step is the slope of the least-squares line through the distinct values against their count of steps.
       Returns the step, the largest distance of a distinct value from the line (six decimals), the number of steps from the smallest to the largest value, and the smallest and the largest single step."""
    u = np.unique(v[np.isfinite(v)]); d = np.diff(u); one = d[d < 2 * d.min()]; s = one.mean(); count = []
    for _ in range(2): count.append(np.r_[0, np.cumsum(np.round(d / s))]); s, a = np.polyfit(count[-1], u, 1)
    assert (count[0] == count[1]).all()                                                                   # the count of steps is the same with the mean single step and with the fitted step
    return s, round(np.abs(u - (a + s * count[-1])).max(), 6), int(count[-1][-1]), one.min(), one.max()
rowsR = []; rB = (df.robot == "B").values
for t_, idx in g.TYPE_IDX.items():
    s_t, on_t, n_t = step(tau[:, idx].ravel()); s_a = step(tau[~rB][:, idx].ravel())[0]; s_b = step(tau[rB][:, idx].ravel())[0]; s_v, on_v, _ = step(dq[:, idx].ravel()); s_q, on_q, _ = step(Q[:, idx].ravel())
    rowsR.append(dict(joint_type=t_, joints=", ".join(g.JN[j] for j in idx), coefficient_group_in_g1power=GRP_OF[t_], torque_step_Nm=s_t, torque_differences_on_the_step_grid_pct=on_t, torque_distinct_values=n_t, torque_step_robot_A_Nm=s_a,
                      torque_step_robot_B_Nm=s_b, largest_torque_Nm=np.abs(tau[:, idx]).max(), velocity_step_rad_per_s=s_v, velocity_differences_on_the_step_grid_pct=on_v, position_step_rad_robot_B=s_q, position_differences_on_the_step_grid_pct=on_q))
TR = pd.DataFrame(rowsR); refj = TR.set_index("joint_type").loc["hip_roll"]; TR["quantised"] = np.where(TR.torque_differences_on_the_step_grid_pct > PCT_QUANT, "yes", "no")
TR["torque_step_relative_to_hip_roll"] = np.where(TR.quantised == "yes", TR.torque_step_Nm / refj.torque_step_Nm, np.nan); TR["hip_roll_velocity_step_relative_to_this_joint"] = np.where(TR.quantised == "yes", refj.velocity_step_rad_per_s / TR.velocity_step_rad_per_s, np.nan)
TR["hip_roll_position_step_relative_to_this_joint"] = np.where(TR.quantised == "yes", refj.position_step_rad_robot_B / TR.position_step_rad_robot_B, np.nan)
TR["torque_step_times_256"] = np.where(TR.quantised == "yes", F_256 * TR.torque_step_Nm, np.nan); TR["two_pi_over_256_divided_by_velocity_step"] = np.where(TR.quantised == "yes", 2 * np.pi / F_256 / TR.velocity_step_rad_per_s, np.nan)
TR["two_pi_over_32768_divided_by_position_step"] = np.where(TR.quantised == "yes", 2 * np.pi / F_32768 / TR.position_step_rad_robot_B, np.nan)
write(TR, "joint_signal_resolution.csv")
rowsO = []          # signals that do not belong to a joint type: the raw BMS values are used, the scaled ones are the raw ones divided by 1000 (see NOTE)
for name, field, col, unit, v in [("motor temperature", "lowstate/motors[]/temperature", "T0..T28", "degC", T.ravel()), ("BMS current", "bms/current_raw", "cur_raw", "mA", df.cur_raw.values.astype(float)),
                                  ("BMS voltage", "bms/voltage_raw, element 0", "vraw0", "mV", df.vraw0.values.astype(float)), ("main-board current", "mainboard/value_raw, element 2", "mb_value2", "A", df.mb_value2.values.astype(float)),
                                  ("main-board voltage", "mainboard/value_raw, element 0", "mb_value0", "V", df.mb_value0.values.astype(float))]:
    s_min, on_min, n_d = step(v); s_g, dist, n_s, o_min, o_max = grid(v)
    note = [NOTE[field.split(",")[0]]] if field.split(",")[0] in NOTE else []
    if on_min <= PCT_QUANT: note.append("the differences are not whole multiples of the smallest difference: the value is written with fewer digits than its grid needs, so that one step shows as %g or %g %s" % (o_min, o_max, unit))
    rowsO.append(dict(signal=name, telemetry_field=field, column_in_frames_cache=col, unit=unit, distinct_values=n_d, smallest_difference=s_min, differences_on_the_grid_of_the_smallest_difference_pct=on_min, smallest_single_step=o_min, largest_single_step=o_max,
                      steps_from_smallest_to_largest_value=n_s, resolution=s_g, largest_distance_of_a_value_from_the_grid=dist, note="; ".join(note)))
TO = pd.DataFrame(rowsO); write(TO, "other_signal_resolution.csv")

# ================================================================== E. zero-torque power by battery pack
def read_test(k_):
    rows = []
    with open(os.path.join(ROOT, "supplementary_tests", "Test%d" % k_, "unitree_robot_telemetry.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line: continue
            o = json.loads(line); b = o.get("bms") or {}; rows.append((o["time_unix"], (o.get("lowstate") or {}).get("tick"), b.get("soh_percent"), (o.get("fsm") or {}).get("id")))
    d = pd.DataFrame(rows, columns=["t", "tick", "soh", "fsm"]); d["block"] = ((d.tick.diff() < 0) | (d.t.diff() > BLOCK_GAP)).cumsum() + 1          # recordings as in scripts 29 and 30
    return d
TESTS = {k_: read_test(k_) for k_ in (1, 2, 3, 4)}; soh_of = lambda k_, b: uniq(TESTS[k_].soh[TESTS[k_].block == b].tolist())
t1 = pd.read_csv(os.path.join(SUPP, "orin_load_test_phases.csv")); t2 = pd.read_csv(os.path.join(SUPP, "cold_restart_test.csv")); t3 = pd.read_csv(os.path.join(SUPP, "battery_swap_test.csv")); t4 = pd.read_csv(os.path.join(SUPP, "voltage_scan_test.csv"))
assert TESTS[1].block.nunique() == 1 and TESTS[2].block.nunique() == len(t2) and TESTS[3].block.nunique() == len(t3) and TESTS[4].block.nunique() == len(t4)
rowsE = [dict(row="recording", test="(i) computer load", recording="phase %d" % (i + 1), condition="%s; computer input power %g W as stated by the operator" % (r.phase, r.orin_VDD_IN_stated), pack_state_of_health_pct=soh_of(1, 1),
              pack_voltage_V=r.V_bms, bms_power_W=r.P_bms, mainboard_power_W=r.P_mb, in_mean_of_pack="no") for i, r in t1.iterrows()]
rowsE += [dict(row="recording", test="(ii) cold restarts", recording="power-on %d" % r.power_on, condition="computer at its default load", pack_state_of_health_pct=soh_of(2, r.power_on), pack_voltage_V=r.V_bms, bms_power_W=r.P_bms,
               mainboard_power_W=r.P_mb, in_mean_of_pack="yes") for r in t2.itertuples()]
rowsE += [dict(row="recording", test="(iii) battery packs", recording="pack %d" % r.block, condition="computer at its default load", pack_state_of_health_pct=soh_of(3, r.block), pack_voltage_V=r.V_bms, bms_power_W=r.P_bms,
               mainboard_power_W=r.P_mb, in_mean_of_pack="yes") for r in t3.itertuples()]
rowsE += [dict(row="recording", test="(iv) pack voltage", recording="point %d" % r.block, condition="computer at its default load", pack_state_of_health_pct=soh_of(4, r.block), pack_voltage_V=r.V_bms, bms_power_W=r.P_bms,
               mainboard_power_W=r.P_mb, in_mean_of_pack="yes") for r in t4.itertuples()]
TE = pd.DataFrame(rowsE); use = TE[TE.in_mean_of_pack == "yes"]; PACK = {}
p3 = TE[TE.test == "(iii) battery packs"].set_index("pack_state_of_health_pct").bms_power_W; ref_pack = use.pack_state_of_health_pct.value_counts().idxmax()          # the pack with the most recordings
for soh_, x in sorted(use.groupby("pack_state_of_health_pct"), key=lambda kv: -len(kv[1])):
    PACK[soh_] = x.bms_power_W.mean()
    rowsE.append(dict(row="mean of the pack", test="tests " + ", ".join(sorted(set(t_.split(" ")[0] for t_ in x.test))), recording="%d recording%s" % (len(x), "s" if len(x) > 1 else ""), condition="computer at its default load", pack_state_of_health_pct=soh_,
                      pack_voltage_V=x.pack_voltage_V.mean(), bms_power_W=x.bms_power_W.mean(), mainboard_power_W=x.mainboard_power_W.mean(), in_mean_of_pack="", recordings=len(x), bms_power_min_W=x.bms_power_W.min(),
                      bms_power_max_W=x.bms_power_W.max(), bms_power_sd_W=x.bms_power_W.std() if len(x) > 1 else np.nan, difference_to_pack_with_most_recordings_W=x.bms_power_W.mean() - use.bms_power_W[use.pack_state_of_health_pct == ref_pack].mean(),
                      difference_within_test_iii_W=p3.get(soh_, np.nan) - p3.get(ref_pack, np.nan)))
TE = pd.DataFrame(rowsE); write(TE.round(4), "zero_torque_power_by_pack.csv")
per = pd.read_csv(os.path.join(HERE, "rev_per_session.csv")).set_index("boot"); rowsB = []
for b, x in df.groupby("boot"):
    soh_ = uniq(x.soh.tolist()); tested = soh_ in set(p3.index)
    rowsB.append(dict(session=b + 1, date=x.date.iloc[0], robot=x.robot.iloc[0], segments=x.segid.nunique(), pack_state_of_health_pct=soh_, distinct_values_in_session=x.soh.nunique(), state_of_charge_first_pct=x.soc.iloc[0],
                      state_of_charge_last_pct=x.soc.iloc[-1], pack_voltage_mean_V=x.volt_v.mean(), pack_in_test_iii="yes" if tested else "no", zero_torque_bms_power_of_this_pack_W=PACK.get(soh_, np.nan),
                      recordings_of_this_pack=int((use.pack_state_of_health_pct == soh_).sum()), held_out_bias_of_session_W=per.bias.get(b, np.nan), held_out_mean_absolute_error_W=per.mae.get(b, np.nan), segments_in_fit=per.segments.get(b, np.nan)))
TB = pd.DataFrame(rowsB); write(TB.round(4), "session_battery_pack.csv")

# ================================================================== F (second part). table of the rules
gs_b, gs_a = GS[GS.robot == "B"], GS[GS.robot == "A"]; rng_ = lambda v: "%.1f to %.1f s" % (v.min(), v.max())
rule("segment", "one telemetry file is one segment; robot and day are taken from the name of the day folder, the action class from the name of the segment folder", [c_robot, c_action], "%d segments, %d action classes" % (len(segs), segs.action.nunique()))
rule("session", "a new session starts where the power-on time implied by the uptime counter (time_unix - tick / %g) changes by more than %g s between consecutive frames" % (num(c_boot), num(c_jump)), [c_boot, c_jump], "%d sessions" % df.boot.nunique())
rule("damping state", "frames with fsm id %d are in the zero-torque damping state; they are not rows of the fit" % DAMP, [c_damp], "%d frames in %d segments" % ((FSM == DAMP).sum(), (segs.damping_frames > 0).sum()))
rule("fresh BMS reading", "a frame carries a fresh BMS reading when bms/current_raw (column %s) differs from that of the preceding frame of the segment" % CUR, [c_cur, c_fresh], "%d frames" % fresh.sum())
rule("row of the fit", "a fresh reading is a row if the %d preceding frames belong to the segment and each of them, and the row itself, follows the frame before it within %g s (nine intervals; eight when the first of these frames opens the segment)" % (K, MAX_DT),
     [c_maxdt, c_row], "%d fresh readings pass; %d rows outside the damping state, in %d segments" % (len(meta_all), len(meta), meta.segid.nunique()))
rule("reference temperature", "mean of each motor temperature over the first %s of the segment" % sec(N_TREF), [c_tref])
rule("gesture segment used for the net power", "at least %d frames, no frame in the damping state" % MIN_FRAMES, [c_gseg], "%d of %d gesture segments; not used: %s" % (len(GS), segs.action.isin(GEST).sum(), "; ".join("no. %d (%s)" % (NO[s], w) for s, w in not_used.items())))
rule("start of the arm motion", "first frame in which the summed absolute velocity of the 14 arm joints exceeds %g rad/s" % V_ARM_MOVE, [c_amove], "%s after the start of the segment (robot B), %s (robot A)" % (
     rng_(pd.Series([tt[SEG[s]][phases(SEG[s])["ms"]] - tt[SEG[s]][0] for s in gs_b.index])), rng_(pd.Series([tt[SEG[s]][phases(SEG[s])["ms"]] - tt[SEG[s]][0] for s in gs_a.index]))))
rule("hold flag", "arm_action_state/json/holding (column arm_holding) counted from the start of arm motion; the segment is used if the flag is set in at least %s" % sec(MIN_FLAG), [c_flag], "flag set for %s (robot B), %s (robot A); set before the arms move in %d segment(s): %s" % (
     rng_(gs_b.flag_s), rng_(gs_a.flag_s), (GS.flag_frames_before_arm_motion > 0).sum(), "; ".join("no. %d, %d frames" % (r.no, r.flag_frames_before_arm_motion) for r in GS[GS.flag_frames_before_arm_motion > 0].itertuples())))
rule("standing before the motion", "frames from %s after the start of the segment to %s before the start of the arm motion; at least %s" % (sec(PRE_A), sec(PRE_B), sec(MIN_PRE)), [c_pre, c_gmin], "lasts %s (robot B), %s (robot A)" % (rng_(gs_b.standing_s), rng_(gs_a.standing_s)))
rule("static hold", "frames with the hold flag set and a summed absolute arm velocity below %g rad/s, from %s after the first flag frame to %s before the last; at least %s" % (V_ARM_STILL, sec(HOLD_A), sec(HOLD_B), sec(MIN_HOLD)), [c_hold, c_gmin],
     "%d segments; %d to %d frames (robot B), %d to %d frames (robot A); with the flag counted from the arm motion the hold lasts %s (robot B), %s (robot A)" % (len(GS), gs_b.hold_frames_package.min(), gs_b.hold_frames_package.max(),
     gs_a.hold_frames_package.min(), gs_a.hold_frames_package.max(), rng_(gs_b.hold_s), rng_(gs_a.hold_s)))
rule("hold of the drift analysis", "rows of the fit with the hold flag set after arm motion starts, frames in the damping state left out; a hold is used if it has at least %d BMS readings" % int(num(c_dmin)), [c_dflag, c_dmin],
     "%d segments (column in_hold_drift_set of Supplementary Table S1)" % int(S1.in_hold_drift_set.sum()) if S1 is not None else "")
rule("legs moving", "the summed absolute velocity of the 12 leg joints, averaged over %d frames centred on the frame, exceeds %g rad/s; the segment has a moving window if this holds in at least %s" % (W_ROLL, V_LEG, sec(MIN_MOVE)), [c_roll, c_mmin],
     "%d of %d locomotion segments" % (WIN.window.sum(), len(WIN)))
rule("moving window", "from %s after the first frame with the legs moving to %s before the last" % (sec(WIN_A), sec(WIN_B)), [c_win], "%d windows, %s, %.1f s in total" % (WIN.window.sum(), rng_(WIN.window_s.dropna()), WIN.window_s.sum()))
rule("moving window in the energy table", "the window holds at least %d BMS readings" % MIN_READ, [c_read], "%d windows, %.1f s in total" % (WIN.in_energy_table.sum(), WIN.window_s[WIN.in_energy_table == 1].sum()))
f7 = os.path.join(HERE, "paper_fig7_stance_summary.csv"); f7t = pd.read_csv(f7).set_index("stance") if os.path.exists(f7) else None
rule("quiet standing with the arms down", "frames outside the damping state with a summed absolute velocity of all 29 joints below %g rad/s and a modelled copper loss of the arm joints below %g W; a segment is used if it has at least %s of them" % (
     num(c_quiet), num(c_armcu), sec(int(num(c_qmin)))), [c_quiet, c_armcu, c_qmin], "%d segments of robot B (analysis/paper_fig7_stance_summary.csv)" % f7t.n.sum() if f7t is not None else "")
rule("stance class", "deep if the mean of the left and right ankle pitch angle (%s, %s) is below %g rad (%.1f degrees), shallow otherwise" % (g.JN[ANK[0]], g.JN[ANK[1]], STANCE_RAD, np.degrees(STANCE_RAD)), [c_ank, c_stance],
     ("standing with the arms down: %d deep, %d shallow (analysis/paper_fig7_stance_summary.csv); " % (f7t.n["deep"], f7t.n["shallow"]) if f7t is not None else "") + "gesture segments of robot B before the motion: %d deep, %d shallow; during the hold: %d deep, %d shallow (%d and %d with the hold as delimited in the package)" % (
     (gs_b.stance_before == "deep").sum(), (gs_b.stance_before == "shallow").sum(), (gs_b.stance_hold == "deep").sum(), (gs_b.stance_hold == "shallow").sum(), (gs_b.stance_hold_package == "deep").sum(), (gs_b.stance_hold_package == "shallow").sum()))
f26 = os.path.join(HERE, "rev2_stance_paired.csv")
rule("standing before and after a gesture", "quiet standing with the arms down from %s after the start of the segment to %s before the first frame with the arms moving, and from %s after the last such frame; at least %s in each window" % (
     sec(int(num(c_pair))), sec(int(num(c_pair, 2))), sec(int(num(c_pair, 3))), sec(int(num(c_pmin)))), [c_pair, c_pmin], "%d segments (analysis/rev2_stance_paired.csv)" % pd.read_csv(f26).n.sum() if os.path.exists(f26) else "")
rule("segments of the heating rates", "segments with at least %s" % sec(int(num(c_heat))), [c_heat], "%d segments" % (segs.frames >= int(num(c_heat))).sum())
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read().split("\n"); ver = [(i + 1, l) for i, l in enumerate(readme) if "were produced with" in l]
if ver: RULES.append(dict(item="software versions stated in the package", rule=ver[0][1][ver[0][1].index("The results"):].strip(), set_in="README.md, line %d" % ver[0][0], code="", applied_to_the_data=""))
TRU = pd.DataFrame(RULES); write(TRU, "processing_rules.csv")

# ================================================================== printed report
print("== A. recorded data by action class ==")
print(TA[["action_class", "kind", "segments", "segments_with_rows_of_the_fit", "segments_robot_A", "segments_robot_B", "sessions", "duration_min", "share_of_duration_pct", "frames", "frames_in_damping_state", "rows_of_the_fit", "share_of_rows_pct"]].round(2).to_string(index=False))
if S1 is not None:
    s1r = S1.bms_rows_in_fit.reindex(segs.index); print("check against Supplementary Table S1: largest difference of the rows of the fit per segment %d, of the frames %d, of the duration %.2f s" % (
        (segs.rows - s1r).abs().max(), (segs.frames - S1.frames.reindex(segs.index)).abs().max(), (segs.duration_s - S1.duration_s.reindex(segs.index)).abs().max()))
print("\nmoving windows of the locomotion segments (legs moving: %d-frame mean of the summed leg joint speed above %g rad/s; window from %s after the start to %s before the end; energy table: at least %d BMS readings)" % (W_ROLL, V_LEG, sec(WIN_A), sec(WIN_B), MIN_READ))
print(TW.drop(columns=["name_in_article"]).round(2).to_string(index=False))
if S1 is not None:
    w1 = S1.reindex(WIN.index); print("check against Supplementary Table S1: largest difference of the window limits rounded to 0.1 s: %.2f s; segments in the energy table: %d here, %d there" % (
        max((WIN.window_start_s.round(1) - w1.moving_window_start_s).abs().max(), (WIN.window_end_s.round(1) - w1.moving_window_end_s).abs().max()), WIN.in_energy_table.sum(), (w1.in_energy_table == 1).sum()))

print("\n== B. postures of the arm gestures (static hold; robot B: %d segments, robot A: %d segments, torques only) ==" % (len(gs_b), len(gs_a)))
print("mean joint angle during the hold, robot B (degrees):"); print(TP.pivot(index="joint", columns="gesture", values="angle_mean_deg").reindex([g.JN[j] for j in JPOS])[GEST].round(1).to_string())
print("standard deviation between segments (degrees):"); print(TP.pivot(index="joint", columns="gesture", values="angle_sd_between_segments_deg").reindex([g.JN[j] for j in JPOS])[GEST].round(2).to_string())
print("mean joint torque during the hold, robot B (N m):"); print(TP.pivot(index="joint", columns="gesture", values="torque_mean_Nm").reindex([g.JN[j] for j in JPOS])[GEST].round(2).to_string())
print("mean joint torque during the hold, robot A, one segment per gesture (N m):"); print(TP.pivot(index="joint", columns="gesture", values="torque_robot_A_Nm").reindex([g.JN[j] for j in JPOS])[GEST].round(2).to_string())
print("per gesture:"); print(TG[["gesture", "preset_id_reported", "preset_name_reported", "requested_hold_s_robot_B", "segments_robot_B", "segments_robot_A", "hold_flag_duration_min_s_robot_B", "hold_flag_duration_max_s_robot_B",
      "static_hold_duration_min_s_robot_B", "static_hold_duration_max_s_robot_B", "hold_flag_duration_min_s_robot_A", "hold_flag_duration_max_s_robot_A", "static_hold_duration_mean_s_robot_A"]].round(2).to_string(index=False))
print("stance (deep: mean ankle pitch angle below %g rad = %.1f degrees), robot B:" % (STANCE_RAD, np.degrees(STANCE_RAD))); print(TG[["gesture", "robot_B_deep_before_motion", "robot_B_shallow_before_motion", "robot_B_deep_during_hold", "robot_B_shallow_during_hold",
      "robot_B_deep_before_and_shallow_during_hold", "robot_B_deep_before_and_shallow_during_hold_as_in_package", "ankle_pitch_before_motion_mean_deg", "ankle_pitch_during_hold_mean_deg", "ankle_pitch_during_hold_min_deg", "ankle_pitch_during_hold_max_deg", "knee_during_hold_mean_deg"]].round(1).to_string(index=False))
print("gesture segments without standing and hold: " + "; ".join("no. %d %s (%s)" % (NO[s], s, w) for s, w in not_used.items()))
print("static hold as delimited in the package against the hold with the flag counted from the arm motion (W, measured net power = BMS power in the hold minus BMS power in the standing before the motion):")
print(TH.round(2).to_string(index=False))
if S1 is not None: print("check against Supplementary Table S1 (hold_net_power_measured_W): largest difference over %d segments %.3f W; segments of the net-power set there %d, here %d" % (
    len(GS), (GS.net_package - S1.hold_net_power_measured_W.reindex(GS.index)).abs().max(), int(S1.in_net_power_set.sum()), len(GS)))
print("the same two holds in the proposed model (W; predicted: coefficients fitted without the session of the segment, errors are predicted minus measured; arms, waist and legs: coefficients fitted to all data; share: waist and legs in the measured value):")
print(TN.drop(columns=["source"]).round(3).to_string(index=False))
n_drift = int((pd.Series(msid[MFLAG]).value_counts() >= MIN_DRIFT).sum())
print("holds of the drift analysis (rows of the fit with the hold flag set, at least %d of them): %d%s" % (MIN_DRIFT, n_drift, "; in Supplementary Table S1 (in_hold_drift_set): %d" % int(S1.in_hold_drift_set.sum()) if S1 is not None else ""))
if HAVE:
    print("check against Supplementary Table S1 (hold_net_power_predicted_W), hold as delimited in the package: largest difference over %d segments %.3f W" % (len(GS), (GS.pred_package - S1.hold_net_power_predicted_W.reindex(GS.index)).abs().max()))
    byg = pd.DataFrame([net_row("", a, a, GS[GS.action == a], "_package", "") for a in GEST]).set_index("item"); cols = {"net_power_measured_W": "meas", "arms_W": "arms", "waist_W": "waist", "legs_W": "legs"}
    print("check against analysis/rev_gesture_decomposition.csv, hold as delimited in the package: largest difference of the measured value and of the parts of arms, waist and legs over %d gestures %.4f W, of the share of waist and legs %.4f; two-arm gestures there: %s; here: %s" % (
        len(byg), max((byg[c_] - dec[d_].reindex(GEST)).abs().max() for c_, d_ in cols.items()), (byg.waist_and_legs_share_of_measured_pct / 100 - dec.wl_share.reindex(GEST)).abs().max(), TN.gestures[(TN.item == "two-arm gestures") & (TN.hold == STORED)].iloc[0], "; ".join(TWO["_package"])))
    print("check of the rows '%s' against the rows '%s' (largest difference, its column, number of values compared, files):" % (VERS[0][1], STORED))
    for item, x in TN.groupby("item", sort=False):
        dd = (x[x.hold == VERS[0][1]].iloc[0][NUMN].astype(float) - x[x.hold == STORED].iloc[0][NUMN].astype(float)).abs().dropna()
        print("   %s: %.4f (%s), %d values; %s" % (item, dd.max(), dd.idxmax(), len(dd), x.source[x.hold == STORED].iloc[0]))

print("\n== C. timing of the telemetry ==")
piv = TT[TT.scope != "moving windows"].pivot(index="quantity", columns="scope", values="value").reindex(columns=["all days"] + DAYS)
print(piv.reindex(pd.unique(TT.quantity[TT.scope == DAYS[0]])).to_string())
sh = [tv["all days", "bms_fresh_interval_share_" + q_] for q_ in ("shorter_than_%d_frames" % REG[0], "%d_frames" % REG[0], "%d_frames" % REG[1], "longer_than_%d_frames" % REG[1], "%d_frames_or_more" % LONG)]
print("\nall days: frame rate %.2f frames per second (%.2f with the %d intervals of %g s or more left out); time between fresh BMS readings: shorter than %d frames %.2f%%, %d frames %.2f%%, %d frames %.2f%%, longer than %d frames %.2f%% (sum %.2f%%), of which %d frames or more %.2f%%" % (
    tv["all days", "frame_rate_frames_per_second_of_telemetry"], tv["all days", "frame_rate_from_mean_interval_below_limit"], tv["all days", "frame_intervals_at_or_above_limit"], MAX_DT, REG[0], sh[0], REG[0], sh[1], REG[1], sh[2], REG[1], sh[3], sum(sh[:4]), LONG, sh[4]))
print("all days: of %d fresh BMS readings, %d lie in the first %d frames of a segment and %d follow a gap of the log; %d pass the alignment, %d of them in the damping state; rows of the fit: %d in %d segments" % (
    fresh.sum(), tv["all days", "fresh_readings_in_the_first_frames_of_a_segment"], K, tv["all days", "fresh_readings_after_a_gap_of_the_log"], len(meta_all), len(meta_all) - len(meta), len(meta), meta.segid.nunique()))
print("BMS updates that repeat the raw current: %d voltage-only updates and %d that repeat all raw values, of %d updates (%.2f%%); %d voltage-only updates would be rows of the fit (%.2f%% of the rows plus these)" % (
    vonly.sum(), tv["all days", "bms_updates_repeating_all_raw_values"], tv["all days", "bms_updates"], tv["all days", "bms_updates_repeating_the_current_share"], would.sum(), tv["all days", "voltage_only_updates_that_would_be_rows_share"]))
print("   share of voltage-only updates: locomotion %.2f%%, segments without locomotion %.2f%%, standing %.2f%%" % (tv["all days", "bms_voltage_only_updates_share_locomotion"], tv["all days", "bms_voltage_only_updates_share_without_locomotion"], tv["all days", "bms_voltage_only_updates_share_standing"]))
print("   intervals between fresh readings longer than 1.5 times the median: %d, of which %d hold a voltage-only update and %d a gap of the log" % ((IV.s > 1.5 * IV.s.median()).sum(), ((IV.s > 1.5 * IV.s.median()) & (IV.voltage_only_inside > 0)).sum(),
      ((IV.s > 1.5 * IV.s.median()) & IV.gap).sum()))
print("moving windows: " + "; ".join("%s %g %s" % (r.quantity, r.value, r.unit) for r in TT[TT.scope == "moving windows"].itertuples()))
ss = os.path.join(HERE, "sensor_statistics.csv")
if os.path.exists(ss):
    s43 = pd.read_csv(ss).set_index("name").value
    print("check against analysis/sensor_statistics.csv: difference of the mean and median time between fresh readings %.1e and %.1e s; of the mean inside the moving windows %.1e s; of the mean frame interval %.1e s" % (
        tv["all days", "bms_fresh_interval_mean"] - s43["bms_update_interval_mean"], tv["all days", "bms_fresh_interval_median"] - s43["bms_update_interval_median"],
        tv["moving windows", "bms_reading_interval_mean"] - s43["bms_reading_interval_moving_window_mean"], DT - s43["frame_interval_mean"]))

print("\n== D. fields of the files ==")
print("telemetry frames: %d in %d files; action-result lines: %d in %d files (%d files empty: %s); segments of robot B without an action-result file: %s" % (sum(TEL.lines.values()), sum(TEL.files.values()), sum(ARES.lines.values()), sum(ARES.files.values()),
      len(act_empty), "; ".join(act_empty), "; ".join(s for s in segs.index[segs.robot == "B"] if s not in ACT) or "none"))
print("fields of a telemetry frame: %d; of an action-result line: %d; columns of the manifest files: %d; not counted as fields: the names of groups of fields in whose place some lines hold null (telemetry frame: %s; action-result line: %s)" % (
      len(TEL.fields()), len(ARES.fields()), len(MAN), "; ".join(sorted(TEL.groups())) or "none", "; ".join(sorted(ARES.groups())) or "none"))
print("field names that contain one of the words %s: %s" % (WORDS.replace("|", ", "), "; ".join(named) if named else "none"))
print("fields loaded by 01_load.py and used for the quantities of the model:")
print(TF[TF.column_in_frames_cache.fillna("") != ""][["field", "value_type", "column_in_frames_cache", "used_as"] + ["lines_with_value_" + d_ for d_ in DAYS]].to_string(index=False))
print("fields of a telemetry frame that 01_load.py does not load: " + "; ".join(TF.field[(TF.file == "telemetry frame") & (TF.column_in_frames_cache.fillna("") == "") & ~TF.field.str.startswith("(") & (TF.value_type != GROUP)]))
for p_, n_ in NOTE.items(): print("note on %s: %s" % (p_, n_))
print("values of the state, mode and configuration fields of the telemetry, by day (value: frames):")
for p in [p for p in pd.unique(TS.field[TS.file == "telemetry frame"])]:
    x = TS[(TS.file == "telemetry frame") & (TS.field == p)]; print("   %-34s " % p + " | ".join("%s: %s" % (d_[5:], ", ".join("%s (%d)" % (r.value, r.lines_or_files) for r in x[x.day == d_].itertuples())) for d_ in DAYS))
print("controller state and commands by action class:"); print(TC.drop(columns=["name_in_article"]).to_string(index=False))
print("resolution of the joint signals (smallest difference between distinct values):")
print(TR[["joint_type", "coefficient_group_in_g1power", "quantised", "torque_step_Nm", "torque_step_robot_A_Nm", "torque_step_robot_B_Nm", "torque_step_relative_to_hip_roll", "velocity_step_rad_per_s", "hip_roll_velocity_step_relative_to_this_joint",
          "position_step_rad_robot_B", "hip_roll_position_step_relative_to_this_joint", "torque_step_times_256", "two_pi_over_256_divided_by_velocity_step", "two_pi_over_32768_divided_by_position_step"]].to_string(index=False, float_format=lambda v: "%.6g" % v))
print("resolution of the other signals (step of the grid on which the distinct values lie, with the smallest difference between distinct values beside it):")
print(TO.drop(columns=["note"]).to_string(index=False, float_format=lambda v: "%.6g" % v))
for r in TO[TO.note != ""].itertuples(): print("   note on %s: %s" % (r.signal, r.note))

print("\n== E. zero-torque power by battery pack (Supplementary Note S1) ==")
print(TE.round(3).to_string(index=False))
print("pack of each session (state of health reported by the BMS) and held-out bias of the session:"); print(TB.round(3).to_string(index=False))

print("\n== F. rules that delimit the data ==")
for r in RULES: print("- %s: %s [%s]%s" % (r["item"], r["rule"], r["set_in"], " -> " + r["applied_to_the_data"] if r["applied_to_the_data"] else ""))
print("\nmean interval between frames used to convert frames to seconds: %.4f s" % DT)
