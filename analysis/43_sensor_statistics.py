"""Sensor statistics of Sections 2.2, 2.3, 2.7, 2.9 and 3.3 and of Supplementary Note S1, recomputed from the released telemetry.

This script was written after the analysis, to recompute from the released data the values of the article listed below, which the
package either did not compute or only printed to the console. Every value is computed here; the values of the article appear only
in this docstring and in comments, for orientation. Where an existing script prints the same quantity, its method is followed line
by line and the script is named, so that the two can be compared.
Items of the article (numbering of the revised manuscript): Section 2.2 (ranges and counts of the recordings; the median duration of
   a segment is repeated in Section 3.2); Section 2.3 (time between two BMS readings; Eq. (1) and Figure 2a; main-board current and
   response; gain and offset between the two sensors; session biases with a single intercept); Section 2.7 (number of rows and first
   row of a segment, printed as a check); Section 2.9 (time between two BMS readings in the moving windows of Table 5); Section 3.3,
   last paragraph, and Table 7, row 2 (sensor response re-identified without the test data, with nine lags and with 26 lags; the
   row "Proposed" of Table 6 and row 1 of Table 7 are repeated as a check); Supplementary Note S1 (first paragraph, and the last
   sentence of the paragraph "Pack voltage"); Supplementary Table S3 (column "Observed").
Result files (in the folder of this script): sensor_statistics.csv (one row per quantity), bms_response_weights.csv (one row per lag),
   session_offsets.csv (one row per session), kernel_reidentification.csv (one row per fold and one summary row per split).
Scripts that must have run before: analysis/01_load.py and then analysis/03_sessions_offsets.py; they write the caches frames.pkl and
   boot.pkl, which this script loads through g1power.py. Two printed checks read analysis/v2_mb_fir.json (16_v2_dual_sensor_thermal.py)
   and analysis/offset_forensics_sessions.csv (27_sensor_offset_forensics.py) if these files exist; both are part of the package, and
   no stored value depends on them.
Usage: python analysis/43_sensor_statistics.py <package folder>

A  Section 2.2: range of the pack voltage (47.7-52.9 V) and of the state of charge (46-98%) over all frames; 112 segments,
   29,781 frames, 51 min; segment duration 30 s at the median, longest 37.5 s (as printed by 20_paper_figures.py and by
   26_review2_checks.py, part C).
B  Sections 2.3 and 2.9: time between two BMS readings. A frame carries a fresh reading when the raw BMS current differs from that
   of the preceding frame of the same segment. Stored: mean, median and range of the time between consecutive fresh frames over all
   segments (Section 2.3: "every 0.52 s on average"; mean and median are both stored because the two differ); the median over the
   segments of the per-segment median, which is the quantity 02_quality.py prints; and mean, median and range inside the moving
   windows of the locomotion segments of Table 5 (35_review4_checks.py, part D; Section 2.9: "0.50 s on average (0.41 to 0.62 s)").
C  Section 2.3, BMS, Eq. (1): response of the BMS reading to the main-board power, exactly as 05_bms_response.py: 26 lags (L = 25),
   non-negative least squares on the fresh samples of all segments without locomotion (4,639, from the seven sessions that contain
   such segments; 49 of them belong to the squat segment and 28 were recorded in the damping state), session means removed.
   Stored: the 26 raw weights and their sum (1.005); the lags that receive weight and the sums over lags 0 to 8 and over lags 9 to
   25 (lags 1 to 8 hold 0.9969 of 1.0049, which is 99.2%; lags 21 and 25 hold the rest, 0.0049 and 0.0031, and are dropped when
   the nine weights are kept); the nine weights of lags 0 to 8 after normalisation (0, 0.062, 0.187, 0.170, 0.166, 0.176, 0.141,
   0.092, 0.007); the mean delay (0.42 s) and the width of the response (about 0.6 s).
   The normalised weights are computed in two ways: as the package uses them (raw weights of lags 0 to 8 rounded to three decimals,
   then divided by their sum; these are g1power.BMS_FIR) and without the intermediate rounding (extra column). The article does not
   define the width; three measures are stored (rectangular window with the same standard deviation, 1 / sum of squared weights,
   number of lags above half the largest weight).
   Lags are converted to seconds with the mean time between consecutive frames of a segment, computed from the data (0.1033 s;
   intervals below 0.2 s). The package uses the constants 0.103 s (20_paper_figures.py, 23_review_checks.py) and 0.1033 s
   (05_bms_response.py); the mean delay prints as 0.42 s with all three (0.416, 0.415 and 0.416 s). With the median time between
   frames (0.1021 s, row frame_interval_median) it would be 0.411 s, which prints as 0.41 s.
D  Section 2.3, main board: step of the main-board current (0.05 A) and share of consecutive frames in which it changes (60%);
   response of the main-board reading to the lagged model output for the segments without locomotion (0.71 at lag 0, 0.29 at one
   frame), as 16_v2_dual_sensor_thermal.py, part b (main-board power plus the session offset, regressed on the instantaneous output
   of the model with shared coefficients and no temperature factor; the session offset is taken there over all fresh samples, the
   damping state not removed; analysis/v2_mb_fir.json holds the fit on all data). The same regression for the main-board current,
   with the model output converted to a current, is stored as extra rows (0.713 and 0.287 as well).
   Gain between the two sensors (1.005): sum of the weights of Eq. (1), which is the gain of the BMS power on the main-board
   power once the session means are removed; the slope between the segment means of the two sensors is an extra row.
   Offset of each session (8.9-24.5 W, standard deviation 5.1 W, 11.0 W for robot A; 0.8 W between the segments of one session),
   as 27_sensor_offset_forensics.py, part A (mean over the fresh samples) and 26_review2_checks.py, part C (segment means). The
   values of the eight sessions of robot B are the column "Observed" of Supplementary Table S3, defined as in its caption: the
   mean, over the fresh BMS samples outside the damping state, of the BMS power minus the main-board power passed through the
   response of Eq. (1) (offset_W here, dP in 27_sensor_offset_forensics.py). With the mean of the segment means instead, the
   range is 9.05-24.48 W and the standard deviation 5.02 W (rows offset_*_segment_means).
   Session biases of the reference structure (one coefficient per joint type) fitted on all data with a single intercept
   (-8.9 to +6.3 W for the main-board power, -2.9 to +4.3 W for the BMS power), as 10_extra_checks.py, part c.
E  Supplementary Note S1: correlation of the offset across the nine sessions with pack voltage (0.47), state of charge (0.42), power
   (-0.47) and main-board temperature (-0.67), and within a session with the time since power-on (0.51), as 26_review2_checks.py,
   part C (one value per segment; session value = mean of its segments); the same correlations with the session value taken as the
   mean over samples are extra rows. Slope of the offset on the pack voltage within the eight sessions with at least five segments
   (1.0 W/V as the pack discharges: -1.009 W/V, 109 segments, session means removed), as 27_sensor_offset_forensics.py, part D;
   with all nine sessions it is -1.010 W/V (extra row).
   The column pack_voltage_V of session_offsets.csv is the covariate of these correlations (mean of the segment means). It is not
   the column "Pack voltage" of Supplementary Table S3, which is the mean over all frames outside the damping state (column V_bms
   of offset_forensics_sessions.csv) and is not recomputed here; for session 2 it is 51.09 V here against 51.24 V in Table S3.
F  Section 2.7: number of rows (5,840) and time of the first row of a segment (0.8 to 1.8 s). These are stored in Supplementary
   Table S1 (bms_rows_in_fit, first_row_used_s); here they are only printed as a check of the alignment. The rows are those of
   g1power.bms_align, the helper of the package, which applies the rule of Section 2.7: each of the eight preceding frames, and
   the row itself, follows the frame before it in the segment within 0.2 s (nine intervals; eight when the first of these frames
   opens the segment).
G  Section 3.3, last paragraph, and Table 7, row 2: sensor response re-identified inside the training data of every split, proposed
   model, error of the segment mean (1.65, 2.09, 4.7 and 2.5 W; Table 7, row 2: 1.65 / 5.9 and 4.7 / 11.5), and the spread of the
   nine kernels of the session folds (0.06). As est_kernel of 23_review_checks.py (part A2) and 34_review3_analyses.py (part C):
   nine lags, all frames of the training data outside the damping state, locomotion segments not left out, session means removed,
   weights normalised. The same test with 26 lags identified and the weights of lags 0 to 8 kept and normalised, as in Section 2.3
   (1.65, 2.13, 5.6 and 2.5 W; for the test on gestures 5.59 / 13.86 W against 4.74 / 11.45 W with nine lags), is stored in the
   columns mae_26_lags_W and largest_26_lags_W and in the rows reidentified_response_26_lags_*, whose definitions begin with
   "extra". Also stored: the largest difference between a response of the session folds and the nine weights of Section 2.3
   (0.074) and the weight of lag 0 in these folds (0.04 to 0.07). The rows with the response of Section 2.3 repeat the "Proposed"
   row of Table 6 (1.65 / 5.8, 2.13 / 6.5, 4.6 / 11.5 and 2.5 / 5.5; two of them are row 1 of Table 7) and serve as a check.

Values that differ from the print (nothing is adjusted to the print; where the article can be read in two ways, both are stored):
 1  Section 2.3, "changes every 0.52 s on average": the mean of the intervals is 0.508 s, which prints as 0.51 s; 0.52 s is their
    median (0.516 s), the only statistic 02_quality.py prints.
 2  Section 2.3, weight of lag 7: the article prints 0.092, the script gives 0.0915, which is 0.091 at three decimals (0.0910
    without the intermediate rounding). The other eight weights agree with the print.
 3  Section 2.3, "a moving average over about 0.6 s": the article does not define the width; the three measures stored here give
    0.64, 0.67 and 0.52 s.
 4  Section 2.3, "a gain of 1.005": reproduced as the sum of the 26 weights of Eq. (1) (1.0049), which is the same number as the
    weight sum of the paragraph "BMS". Read as the slope between the segment means of the two sensors within the sessions, the gain
    is 1.0007 (0.957 to 1.044 per session) and would print as 1.001 (extra rows). The article does not say how the gain is computed.
 5  Note S1, first paragraph, correlation of the offset with pack voltage (0.47) and with state of charge (0.42): reproduced with
    the session offset taken as the mean of the segment means, which the article does not state. With the mean over the fresh
    samples, which is the offset of a session in the caption of Table S3, they are 0.445 and 0.402 (0.45 and 0.40; extra rows).
    The correlations with power and temperature are -0.47 and -0.67 with both.
The article states what the script computes at these places, and the values agree:
 -  Section 2.3 gives the rows of Eq. (1): all segments without locomotion, squat segment and damping state included, seven sessions.
 -  Section 2.3 gives the share of the weight at lags 1 to 8 (99.2%) and names lags 21 and 25, whose weight is dropped.
 -  Section 2.3 names the quantity regressed on the lagged model output: the main-board power raised by the session offset.
 -  Section 2.7 gives the 0.2 s rule as g1power.bms_align applies it: the eight preceding frames and the row itself.
 -  Sections 2.9 and 3.3 and Table 7, row 2, name the nine lags; Section 3.3 names the frames used (locomotion not left out).
 -  Section 3.3 gives the four errors with 26 lags identified and lags 0 to 8 kept (1.65, 2.13, 5.6 and 2.5 W).
 -  Note S1 gives the slope of 1.0 W/V for the eight sessions with at least five segments.
 -  The caption of Table S3 gives the column "Observed" as the mean over the fresh BMS samples outside the damping state.

Not recomputed here because a result file already holds it: net power of the gestures from the two sensors (agreement within
1.1 W per gesture; analysis/paper_cmp_hold_by_gesture_v2.csv, columns meas_BMS and meas_mainboard, 14_paper_model_comparison.py)."""
import sys, os, json
import numpy as np, pandas as pd
from scipy import stats
from scipy.optimize import nnls
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g1power as g
ROOT = sys.argv[1]
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)
df = g.load(ROOT)
KW = dict(fixed={"mech_pos": 1.0}, upper={"mech_neg": 1.0})
tau, dq, T = g.arrays(df)
segv = df.segid.values; segi = df.groupby("segid", sort=False).cumcount().values; K = len(g.BMS_FIR) - 1
nd = (df.fsm != 1).values                                   # outside the damping state
static = ~df.action.isin(g.LOCO).values                     # segments without locomotion: standing, gestures, squat
SEG_IDX = df.groupby("segid", sort=False).indices           # frames of every segment, in time order (g.load sorts by time)
fresh = df.groupby("segid", sort=False).cur_raw.transform(lambda s: np.r_[False, np.diff(s.values) != 0]).values.astype(bool)
STAT = []
def add(section, name, value, unit, definition): STAT.append(dict(section=section, name=name, value=float(value), unit=unit, definition=definition))

# ================================================================== A. Section 2.2: ranges and counts
dur = df.groupby("segid").t.agg(lambda v: v.max() - v.min())
add("2.2", "pack_voltage_min", df.volt_v.min(), "V", "lowest pack voltage reported by the BMS, all frames of all segments")
add("2.2", "pack_voltage_max", df.volt_v.max(), "V", "highest pack voltage reported by the BMS, all frames of all segments")
add("2.2", "state_of_charge_min", df.soc.min(), "%", "lowest state of charge reported by the BMS, all frames")
add("2.2", "state_of_charge_max", df.soc.max(), "%", "highest state of charge reported by the BMS, all frames")
add("2.2", "segments", df.segid.nunique(), "", "segments with a telemetry file")
add("2.2", "frames", len(df), "", "logged frames, all states included")
add("2.2", "telemetry_time", dur.sum() / 60, "min", "sum over the segments of the time from the first to the last frame")
add("2.2", "segment_duration_median", dur.median(), "s", "median over the segments of the time from the first to the last frame")
add("2.2", "segment_duration_max", dur.max(), "s", "longest segment")
dtf = df.groupby("segid", sort=False).t.diff().values; contig = dtf < 0.2          # frames that follow the preceding frame within 0.2 s (rule of Section 2.7)
DT = float(dtf[contig].mean())
add("2.2", "frame_interval_mean", DT, "s", "mean time between consecutive frames of a segment, intervals below 0.2 s (the frames the alignment of Section 2.7 accepts); used below to convert lags to seconds")
add("2.2", "frame_interval_median", np.nanmedian(dtf), "s", "median time between consecutive frames of a segment")

# ================================================================== aligned rows of the fit (Section 2.7), needed in B, D and G
X16 = g.features(df, dict(cu="type", mech="split")); X16.insert(0, "const", 1.0)          # reference structure: one coefficient per joint type, no temperature factor
XT16 = g.features(df, g.V2_SPEC); XT16.insert(0, "const", 1.0); X = g.tie_types(XT16)     # proposed model
meta_all, Xf16_all = g.bms_align(df, X16); k = (meta_all.fsm != 1).values; meta, Xf16 = meta_all[k], Xf16_all[k]
y = meta.P_bms.values; segid = meta.segid.values; tt = meta.t.values
first_row = pd.Series(tt).groupby(segid).min(); first_row = first_row - df.groupby("segid").t.min().reindex(first_row.index)          # time of the first row of the fit after the first frame of the segment

# ================================================================== B. Sections 2.3 and 2.9: time between two BMS readings
iv = []; ivf = []; med_seg = []
for sid, idx in SEG_IDX.items():
    d_ = np.diff(df.t.values[idx][fresh[idx]]); iv += d_.tolist(); ivf += np.diff(np.where(fresh[idx])[0]).tolist()
    if len(d_): med_seg.append(np.median(d_))
iv = np.array(iv); ivf = np.array(ivf)                      # the same intervals in seconds and in frames
D_ALL = "time between consecutive frames with a fresh BMS reading (raw BMS current differs from the preceding frame), inside a segment, all %d segments, all states" % df.segid.nunique()
add("2.3", "bms_fresh_frames", fresh.sum(), "", "frames with a fresh BMS reading, all segments")
add("2.3", "bms_update_intervals", len(iv), "", "number of intervals: " + D_ALL)
add("2.3", "bms_update_interval_mean", iv.mean(), "s", "mean of the " + D_ALL)
add("2.3", "bms_update_interval_median", np.median(iv), "s", "median of the " + D_ALL)
add("2.3", "bms_update_interval_median_of_segment_medians", np.median(med_seg), "s", "median over the segments of the per-segment median of the same intervals (the quantity 02_quality.py prints per day, column med_dt of bms_I)")
add("2.3", "bms_update_interval_min", iv.min(), "s", "shortest of the same intervals")
add("2.3", "bms_update_interval_max", iv.max(), "s", "longest of the same intervals; includes gaps of the log and readings that repeat the preceding current value")
add("2.3", "bms_update_interval_p01", np.quantile(iv, .01), "s", "1st percentile of the same intervals")
add("2.3", "bms_update_interval_p99", np.quantile(iv, .99), "s", "99th percentile of the same intervals")
for nf, share in pd.Series(ivf).value_counts(normalize=True).head(3).sort_index().items():          # the three most frequent lengths in frames
    add("2.3", "bms_update_interval_share_%d_frames" % nf, share, "", "share of the same intervals that are %d frames long" % nf)
# inside the moving windows of the locomotion segments (Section 2.9), as 35_review4_checks.py, part D: readings = rows of the fit
ls = np.abs(dq[:, g.LEG]).sum(1); gaps = []; nwin = 0
for sid, gg in df[df.action.isin(g.LOCO)].groupby("segid"):
    gg = gg.sort_values("t"); mv = (pd.Series(ls[gg.index]).rolling(10, center=True, min_periods=1).mean() > 1.5).values
    if mv.sum() < 30: continue                                                     # moving phase shorter than 3 s
    i0, i1 = np.where(mv)[0][0], np.where(mv)[0][-1]; t0, t1 = gg.t.values[i0 + 12], gg.t.values[i1 - 8]          # 1.2 s after the legs start to move, 0.8 s before they stop
    ts = tt[segid == sid]; inw = (ts >= t0) & (ts <= t1)
    if inw.sum() < 4: continue                                                     # fewer than four BMS readings in the window: not in Table 5
    gaps += np.diff(ts[inw]).tolist(); nwin += 1
gaps = np.array(gaps)
D_WIN = "time between consecutive BMS readings (rows of the fit) inside the moving windows of the %d locomotion segments of Table 5" % nwin
add("2.9", "bms_reading_interval_moving_window_mean", gaps.mean(), "s", "mean of the " + D_WIN)
add("2.9", "bms_reading_interval_moving_window_median", np.median(gaps), "s", "median of the " + D_WIN)
add("2.9", "bms_reading_interval_moving_window_min", gaps.min(), "s", "shortest " + D_WIN)
add("2.9", "bms_reading_interval_moving_window_max", gaps.max(), "s", "longest " + D_WIN)
add("2.9", "bms_reading_intervals_moving_window", len(gaps), "", "number of intervals: " + D_WIN)

# ================================================================== C. Section 2.3, BMS: response of Eq. (1), as 05_bms_response.py
L = 25; rows = []
for sid, idx in SEG_IDX.items():
    gg = df.iloc[idx]
    pm = (gg.P_mb.interpolate().bfill() if gg.P_mb.isna().any() else gg.P_mb).values; pb = gg.P_bms.values
    chg = fresh[idx]; dt_ok = np.r_[True, np.diff(gg.t.values) < 0.2]
    for i in np.where(chg)[0]:
        if i < L or not dt_ok[i - L:i + 1].all(): continue
        rows.append((gg.boot.iloc[0], gg.action.iloc[0], gg.fsm.iloc[i], pb[i]) + tuple(pm[i - l] for l in range(L + 1)))
XC = ["x%d" % l for l in range(L + 1)]
R = pd.DataFrame(rows, columns=["boot", "action", "fsm", "y"] + XC)
Xc = R[XC].values - R.groupby("boot")[XC].transform("mean").values; yc = R.y.values - R.groupby("boot").y.transform("mean").values          # session means removed
m_static = ~R.action.isin(g.LOCO).values                                           # standing, gestures and the squat; 05_bms_response.py selects the same rows by day and action
h, _ = nnls(Xc[m_static], yc[m_static]); lags = np.arange(L + 1)
h9r = np.round(h[:K + 1], 3); fir_pkg = h9r / h9r.sum()                             # as typed into g1power.BMS_FIR: three decimals, then normalised
fir_raw = h[:K + 1] / h[:K + 1].sum()                                              # without the intermediate rounding
W = pd.DataFrame({"lag_frames": lags, "lag_s": lags * DT, "weight_raw_nnls": h, "weight_raw_rounded_3_decimals": np.round(h, 3)})
W["weight_normalised_lags_0_to_8"] = np.r_[fir_pkg, np.full(L - K, np.nan)]; W["weight_normalised_without_rounding"] = np.r_[fir_raw, np.full(L - K, np.nan)]
W["weight_in_g1power_BMS_FIR"] = np.r_[g.BMS_FIR, np.full(L - K, np.nan)]
W.round(6).to_csv(os.path.join(HERE, "bms_response_weights.csv"), index=False, encoding="utf-8-sig")
D_EQ1 = "Eq. (1) as 05_bms_response.py: non-negative least squares of the BMS power at fresh samples on the main-board power at lags 0 to 25 frames, session means removed, segments without locomotion"
add("2.3", "bms_response_fresh_samples_all", len(R), "", "fresh BMS samples with 25 preceding frames of the same segment within 0.2 s of each other, all segments")
add("2.3", "bms_response_fresh_samples", m_static.sum(), "", "the same for the standing and gesture segments (and the squat); rows of the fit of Eq. (1)")
add("2.3", "bms_response_fresh_samples_damping", ((R.fsm == 1).values & m_static).sum(), "", "rows of the fit of Eq. (1) that were recorded in the damping state (05_bms_response.py does not remove them)")
add("2.3", "bms_response_fresh_samples_squat", ((R.action == "squat").values & m_static).sum(), "", "rows of the fit of Eq. (1) that belong to the squat segment, damping state included")
add("2.3", "bms_response_sessions", R.boot[m_static].nunique(), "", "sessions that contribute rows to the fit of Eq. (1) (the other sessions contain locomotion only)")
add("2.3", "bms_response_weight_sum_26_lags", h.sum(), "", "sum of the 26 raw weights; " + D_EQ1)
add("2.3", "bms_response_weight_sum_lags_0_to_8", h[:K + 1].sum(), "", "sum of the raw weights of lags 0 to 8")
add("2.3", "bms_response_weight_sum_lags_9_to_25", h[K + 1:].sum(), "", "sum of the raw weights of lags 9 to 25, which are dropped")
add("2.3", "bms_response_weight_lag_0", h[0], "", "raw weight of lag 0")
add("2.3", "bms_response_lags_with_weight", (h > 0).sum(), "", "number of lags with a non-zero raw weight; the lags are listed in bms_response_weights.csv")
add("2.3", "bms_response_lags_with_weight_above_8", (h[K + 1:] > 0).sum(), "", "number of lags above 8 with a non-zero raw weight")
add("2.3", "bms_response_largest_weight_above_lag_8", h[K + 1:].max(), "", "largest raw weight among lags 9 to 25")
add("2.3", "bms_response_residual_sd", np.std(yc[m_static] - Xc[m_static] @ h), "W", "standard deviation of the residual of Eq. (1)")
for l in range(K + 1): add("2.3", "bms_response_weight_normalised_lag_%d" % l, fir_pkg[l], "", "weight of lag %d: raw weight rounded to three decimals, divided by the sum of the nine rounded weights (g1power.BMS_FIR)" % l)
add("2.3", "bms_response_max_difference_to_g1power", np.abs(fir_pkg - g.BMS_FIR).max(), "", "largest difference between the nine normalised weights computed here and g1power.BMS_FIR (check)")
add("2.3", "bms_response_max_effect_of_rounding", np.abs(fir_pkg - fir_raw).max(), "", "largest difference between the nine normalised weights with and without the rounding to three decimals")
lag_mean = float((lags[:K + 1] * fir_pkg).sum()); lag_sd = float(np.sqrt((fir_pkg * (lags[:K + 1] - lag_mean) ** 2).sum()))
add("2.3", "bms_response_mean_delay_frames", lag_mean, "frames", "mean lag of the nine normalised weights")
add("2.3", "bms_response_mean_delay", lag_mean * DT, "s", "mean lag of the nine normalised weights times the mean frame interval")
add("2.3", "bms_response_mean_delay_26_lags", (lags * h).sum() / h.sum() * DT, "s", "mean lag of the 26 raw weights times the mean frame interval (05_bms_response.py prints this as centroid lag)")
add("2.3", "bms_response_width_same_sd", np.sqrt(12.0) * lag_sd * DT, "s", "width of a rectangular window with the same standard deviation as the nine normalised weights (sqrt(12) times the standard deviation of the lag)")
add("2.3", "bms_response_width_equivalent", DT / (fir_pkg ** 2).sum(), "s", "equivalent width: frame interval divided by the sum of the squared normalised weights")
add("2.3", "bms_response_width_half_maximum", (fir_pkg >= 0.5 * fir_pkg.max()).sum() * DT, "s", "number of lags with at least half the largest weight, times the frame interval")

# ================================================================== D. Section 2.3, main board
# D1. quantisation of the current and share of frames in which it changes (no earlier script computes these)
Imb = df.mb_value2.values.astype(float); dI = df.groupby("segid", sort=False).mb_value2.diff().values; pair = np.isfinite(dI)
step = round(float(np.abs(dI[pair & (dI != 0)]).min()), 6)          # the log holds the current in single precision; six decimals remove its representation error
Iok = Imb[np.isfinite(Imb)]
add("2.3", "mainboard_current_step", step, "A", "smallest non-zero difference of the main-board current between consecutive frames of a segment (rounded to six decimals, the current is logged in single precision)")
add("2.3", "mainboard_current_step_between_values", np.diff(np.unique(Iok)).min(), "A", "smallest difference between two distinct values of the main-board current, all frames")
add("2.3", "mainboard_current_distinct_values", len(np.unique(Iok)), "", "number of distinct values of the main-board current, all frames")
add("2.3", "mainboard_current_largest_deviation_from_grid", np.abs(Iok / step - np.round(Iok / step)).max() * step, "A", "largest distance of a main-board current value from a multiple of the step")
add("2.3", "mainboard_current_frame_pairs", pair.sum(), "", "pairs of consecutive frames of the same segment with a main-board current in both")
add("2.3", "mainboard_current_share_changed", np.mean(dI[pair] != 0), "", "share of these pairs in which the main-board current differs, all segments")
add("2.3", "mainboard_current_share_changed_static", np.mean(dI[pair & static] != 0), "", "the same for the segments without locomotion")
add("2.3", "mainboard_current_share_changed_locomotion", np.mean(dI[pair & ~static] != 0), "", "the same for the locomotion segments")
# D2. response of the main-board reading to the lagged model output, as 16_v2_dual_sensor_thermal.py, part b
X0 = g.tie_types(X16); Xf0 = g.tie_types(Xf16)                                     # shared coefficients, no temperature factor (the alignment is linear, so the columns can be summed after it)
c_tied = g.fit_bounded(Xf0, y, **KW); p_inst = X0.values @ c_tied.values           # instantaneous model output at the frame rate, coefficients fitted to the BMS rows of all data
df["P_mb_f"] = df.groupby("segid").P_mb.transform(lambda s: np.convolve(s.values, g.BMS_FIR, mode="full")[:len(s)]); df.loc[segi < K, "P_mb_f"] = np.nan
okf = fresh & df.P_mb_f.notna().values                                             # fresh BMS samples with the main-board power passed through the BMS response
off16 = (df.P_bms - df.P_mb_f)[okf].groupby(df.boot[okf]).mean()                   # session offset as in script 16: all fresh samples (the damping state is not removed there)
P_fus = (df.P_mb + df.boot.map(off16)).values                                      # main-board power shifted to the BMS level
LAGS = [-1, 0, 1, 2, 3, 4]
Lm = np.column_stack([pd.Series(p_inst).groupby(segv).shift(kq).values for kq in LAGS])          # model output kq frames earlier in the same segment
val = np.isfinite(Lm).all(1) & nd & np.isfinite(P_fus)
MB = {}
for nm, mm in [("static", val & static), ("locomotion", val & ~static), ("all", val)]:
    w, _ = nnls(Lm[mm], P_fus[mm]); MB[nm] = w
    for kq, wk in zip(LAGS, w):
        add("2.3", "mainboard_response_%s_lag_%s" % (nm, ("minus_%d" % -kq) if kq < 0 else str(kq)), wk, "", "weight of lag %d frames: non-negative least squares of the main-board power plus the session offset on the instantaneous model output (shared coefficients, no temperature factor) at lags -1 to 4 frames; %s, frames outside the damping state (16_v2_dual_sensor_thermal.py, part b)" % (
            kq, {"static": "segments without locomotion", "locomotion": "locomotion segments", "all": "all segments"}[nm]))
    add("2.3", "mainboard_response_%s_weight_sum" % nm, w.sum(), "", "sum of the six weights of this fit")
    add("2.3", "mainboard_response_%s_frames" % nm, mm.sum(), "", "frames in this fit")
# extra: the same regression for the current, static data: main-board current on (model output minus session offset) / main-board voltage
Vmb = df.mb_value0.values.astype(float); Li = (Lm - df.boot.map(off16).values[:, None]) / Vmb[:, None]; vi = val & static & np.isfinite(Li).all(1) & np.isfinite(Imb)
wi_, _ = nnls(Li[vi], Imb[vi])
for kq, wk in zip(LAGS, wi_): add("2.3", "mainboard_current_response_static_lag_%s" % (("minus_%d" % -kq) if kq < 0 else str(kq)), wk, "", "extra: weight of lag %d frames when the main-board current is regressed on the lagged model output minus the session offset, divided by the main-board voltage; segments without locomotion" % kq)
# D3. gain between the two sensors
add("2.3", "gain_bms_over_mainboard", h.sum(), "", "gain of the BMS power on the main-board power with the session means removed: sum of the 26 weights of Eq. (1) (same value as bms_response_weight_sum_26_lags)")
sgm = df.groupby(["boot", "segid"]).agg(P=("P_bms", "mean"), Pm=("P_mb", "mean")).reset_index(); n5 = sgm.groupby("boot").P.transform("size") >= 5
cgm = sgm.loc[n5, ["P", "Pm"]] - sgm[n5].groupby("boot")[["P", "Pm"]].transform("mean")
add("2.3", "gain_segment_means_within_session", stats.linregress(cgm.Pm, cgm.P).slope, "", "extra: slope of the segment mean of the BMS power on the segment mean of the main-board power, session means removed, sessions with at least five segments, all frames (pooled form of the lines 05_bms_response.py prints per session)")
gain_ses = {b: np.polyfit(x_.Pm, x_.P, 1)[0] for b, x_ in sgm.groupby("boot") if len(x_) >= 5}
add("2.3", "gain_segment_means_per_session_min", min(gain_ses.values()), "", "extra: smallest of the per-session slopes of segment means (05_bms_response.py, last block)")
add("2.3", "gain_segment_means_per_session_max", max(gain_ses.values()), "", "extra: largest of the per-session slopes of segment means")
# D4. offset between the two sensors per session: 27_sensor_offset_forensics.py (part A), 26_review2_checks.py (part C), 35_review4_checks.py (part A)
mbT_cols = [c for c in df.columns if c.startswith("mb_temperature") and df[c].nunique() > 1]
d = df[okf & nd].copy(); d["off"] = d.P_bms - d.P_mb_f; d["mbT"] = d[mbT_cols].mean(axis=1); d["uptime_min"] = d.tick / 60000.0
so = d.groupby("segid").agg(boot=("boot", "first"), robot=("robot", "first"), date=("date", "first"), n=("off", "size"), off=("off", "mean"), V=("volt_v", "mean"), soc=("soc", "mean"), P=("P_bms", "mean"),
                            mbT=("mbT", "mean"), uptime_min=("uptime_min", "mean"))
COV = ["V", "soc", "P", "mbT", "uptime_min"]
ses = so.groupby("boot")[["off"] + COV].mean()                                     # session value = mean of the segment means (script 26, part C)
smp = d.groupby("boot")[["off", "volt_v", "soc", "P_bms", "mbT", "uptime_min"]].mean().rename(columns={"volt_v": "V", "P_bms": "P"})          # session value = mean over the fresh samples (script 27, part A: dP)
wi = so[["off"] + COV] - so.groupby("boot")[["off"] + COV].transform("mean")       # segment values with the session mean removed
robot = so.groupby("boot").robot.first(); isA = (robot == "A").values
D_OFF = "offset = BMS power minus main-board power passed through the BMS response, at the fresh BMS samples outside the damping state"
add("2.3", "offset_min_over_sessions", smp.off.min(), "W", "smallest session offset; session value = mean over the samples of the session; " + D_OFF + " (27_sensor_offset_forensics.py, part A, column dP)")
add("2.3", "offset_max_over_sessions", smp.off.max(), "W", "largest session offset, mean over the samples")
add("2.3", "offset_sd_between_sessions", smp.off.std(), "W", "standard deviation (n - 1) of the %d session offsets, mean over the samples" % len(smp))
add("2.3", "offset_robot_A", smp.off[isA].mean(), "W", "offset of the session of robot A, mean over the samples")
add("2.3", "offset_robot_B_min", smp.off[~isA].min(), "W", "smallest offset of the %d sessions of robot B, mean over the samples" % (~isA).sum())
add("2.3", "offset_robot_B_max", smp.off[~isA].max(), "W", "largest offset of the %d sessions of robot B, mean over the samples" % (~isA).sum())
add("2.3", "offset_min_over_sessions_segment_means", ses.off.min(), "W", "smallest session offset; session value = mean of the segment means (26_review2_checks.py, part C; 35_review4_checks.py, part A)")
add("2.3", "offset_max_over_sessions_segment_means", ses.off.max(), "W", "largest session offset, mean of the segment means")
add("2.3", "offset_sd_between_sessions_segment_means", ses.off.std(), "W", "standard deviation (n - 1) of the %d session offsets, mean of the segment means" % len(ses))
add("2.3", "offset_robot_A_segment_means", ses.off[isA].mean(), "W", "offset of the session of robot A, mean of the segment means")
add("2.3", "offset_sd_between_segments_of_a_session", wi.off.std(), "W", "standard deviation of the segment offsets after the mean of their session is removed, all %d segments pooled (n - 1; 26_review2_checks.py, part C)" % len(so))
add("2.3", "offset_sd_between_segments_of_a_session_pooled_dof", np.sqrt((wi.off ** 2).sum() / (len(so) - len(ses))), "W", "the same with the degrees of freedom reduced by the number of sessions")
# D5. session biases with a single intercept, reference structure fitted on all data, as 10_extra_checks.py, part c
c_ref = g.fit_bounded(Xf16, y, **KW); bias_bms = pd.Series(Xf16.values @ c_ref.values - y).groupby(meta.boot.values).mean()          # BMS power: rows of the fit, in-sample
m_mb = nd & df.P_mb.notna().values; c_mb = g.fit_bounded(X16[m_mb], df.P_mb.values[m_mb], **KW)                                       # main-board power: every frame, no sensor response
bias_mb = pd.Series(X16[m_mb].values @ c_mb.values - df.P_mb.values[m_mb]).groupby(df.boot.values[m_mb]).mean()
D_BIAS = "mean error (predicted minus measured) of a session when the reference structure (one coefficient per joint type, no temperature factor) is fitted on all data with a single intercept (10_extra_checks.py, part c)"
add("2.3", "session_bias_mainboard_min", bias_mb.min(), "W", "most negative " + D_BIAS + "; target: main-board power at every frame outside the damping state")
add("2.3", "session_bias_mainboard_max", bias_mb.max(), "W", "most positive session bias, main-board power as the target")
add("2.3", "session_bias_bms_min", bias_bms.min(), "W", "most negative " + D_BIAS + "; target: BMS power, rows of the fit of Section 2.7")
add("2.3", "session_bias_bms_max", bias_bms.max(), "W", "most positive session bias, BMS power as the target")
add("2.3", "intercept_mainboard_fit", c_mb["const"], "W", "constant term of the fit to the main-board power")
add("2.3", "intercept_bms_fit", c_ref["const"], "W", "constant term of the fit to the BMS power")

# ================================================================== E. Supplementary Note S1: what the offset correlates with
LBL = {"V": ("pack_voltage", "mean pack voltage"), "soc": ("state_of_charge", "mean state of charge"), "P": ("power", "mean BMS power"), "mbT": ("mainboard_temperature", "mean main-board temperature"),
       "uptime_min": ("time_since_power_on", "mean time since power-on")}
for c in COV:
    add("S1", "offset_correlation_between_sessions_" + LBL[c][0], np.corrcoef(ses.off, ses[c])[0, 1], "", "correlation over the %d sessions of the offset with the %s; one value per segment (mean over its fresh BMS samples outside the damping state), session value = mean of its segments (26_review2_checks.py, part C)" % (len(ses), LBL[c][1]))
for c in COV:
    add("S1", "offset_correlation_within_session_" + LBL[c][0], np.corrcoef(wi.off, wi[c])[0, 1], "", "correlation over the %d segments of the offset with the %s, both with the mean of their session removed (26_review2_checks.py, part C)" % (len(so), LBL[c][1]))
for c in COV:
    add("S1", "offset_correlation_between_sessions_sample_means_" + LBL[c][0], np.corrcoef(smp.off, smp[c])[0, 1], "", "extra: correlation over the %d sessions of the offset with the %s, session values = means over the fresh BMS samples of the session" % (len(smp), LBL[c][1]))
n_seg = so.groupby("boot").off.transform("size"); w5 = so[n_seg >= 5]; w5c = w5[["V", "off"]] - w5.groupby("boot")[["V", "off"]].transform("mean")
r5 = stats.linregress(w5c.V, w5c.off)
add("S1", "offset_slope_on_pack_voltage_within_sessions", r5.slope, "W/V", "slope of the segment offset on the mean pack voltage of the segment, both with the mean of their session removed, sessions with at least five segments (27_sensor_offset_forensics.py, part D); negative: the offset grows as the pack discharges")
add("S1", "offset_slope_on_pack_voltage_within_sessions_lo", r5.slope - 1.96 * r5.stderr, "W/V", "lower end of the 95% interval of this slope (segments taken as independent)")
add("S1", "offset_slope_on_pack_voltage_within_sessions_hi", r5.slope + 1.96 * r5.stderr, "W/V", "upper end of the 95% interval of this slope")
add("S1", "offset_slope_on_pack_voltage_segments", len(w5c), "", "segments in this regression")
add("S1", "offset_slope_on_pack_voltage_sessions", w5.boot.nunique(), "", "sessions in this regression")
rall = stats.linregress(wi.V, wi.off)
add("S1", "offset_slope_on_pack_voltage_within_sessions_all_nine", rall.slope, "W/V", "extra: the same slope with all %d sessions (sessions with fewer than five segments included: %d)" % (len(ses), len(ses) - w5.boot.nunique()))
slope_ses = {b: stats.linregress(x_.V, x_.off).slope for b, x_ in so.groupby("boot") if len(x_) >= 5}
# one row per session
SO = pd.DataFrame({"session": ses.index + 1, "date": so.groupby("boot").date.first().values, "robot": robot.values, "segments": so.groupby("boot").size().values, "fresh_bms_samples": d.groupby("boot").size().values,
                   "offset_W": smp.off.values, "offset_mean_of_segment_means_W": ses.off.values, "offset_sd_between_segments_W": so.groupby("boot").off.std().values,
                   "pack_voltage_V": ses.V.values, "state_of_charge_pct": ses.soc.values, "bms_power_W": ses.P.values, "mainboard_temperature_raw": ses.mbT.values, "time_since_power_on_min": ses.uptime_min.values,
                   "offset_slope_on_pack_voltage_W_per_V": [slope_ses.get(b, np.nan) for b in ses.index], "gain_segment_means": [gain_ses.get(b, np.nan) for b in ses.index],
                   "bias_single_intercept_mainboard_W": bias_mb.reindex(ses.index).values, "bias_single_intercept_bms_W": bias_bms.reindex(ses.index).values})
SO.round(4).to_csv(os.path.join(HERE, "session_offsets.csv"), index=False, encoding="utf-8-sig")

# ================================================================== G. Section 3.3: sensor response re-identified inside the training data
dk = df[["segid", "boot", "P_mb", "P_bms", "cur_raw", "t"]]
def est_kernel(mask, Kk=8):
    """Raw weights of the BMS response from the two power sensors only, using the frames in `mask`; session means removed. Copy of est_kernel of 23_review_checks.py (part A2) and
       34_review3_analyses.py (part C), which normalise the result; Kk = number of lags minus one."""
    rows_ = []; dm = dk[mask]
    for sid, idx in dm.groupby("segid", sort=False).indices.items():
        gg = dm.iloc[idx]; pm_ = gg.P_mb.interpolate().bfill().values; pb = gg.P_bms.values; I = gg.cur_raw.values; t = gg.t.values
        chg = np.r_[False, np.diff(I) != 0]; okk = np.r_[True, np.diff(t) < 0.2]
        for i in np.where(chg)[0]:
            if i < Kk or not okk[i - Kk:i + 1].all() or not np.isfinite(pm_[i - Kk:i + 1]).all(): continue
            rows_.append((gg.boot.iloc[0], pb[i]) + tuple(pm_[i - kk] for kk in range(Kk + 1)))
    Rk = pd.DataFrame(rows_); Xk = Rk.iloc[:, 2:].values - Rk.groupby(0)[list(Rk.columns[2:])].transform("mean").values; yk = Rk[1].values - Rk.groupby(0)[1].transform("mean").values
    hk, _ = nnls(Xk, yk); return hk, len(Rk)
def aligned(fir):
    ma, Xa = g.bms_align(df, X, fir=fir); kq = (ma.fsm != 1).values; return ma[kq], Xa[kq]
def seg_err(ma, Xa, te):
    """Error of the segment mean (predicted minus measured) for the rows `te`, coefficients of the proposed model fitted on the other rows."""
    yy = ma.P_bms.values; c = g.fit_bounded(Xa[~te], yy[~te], **KW); return pd.Series((Xa.values @ c.values - yy)[te]).groupby(ma.segid.values[te]).mean()
NONGEST = g.LOCO + ["stand still", "squat"]
FOLDS = [("held-out session", "session %d" % (b + 1), (df.boot != b).values & nd, (lambda ma, b=b: (ma.boot == b).values)) for b in sorted(df.boot.unique())]
FOLDS += [("held-out action class", a_, (df.action != a_).values & nd, (lambda ma, a_=a_: (ma.action == a_).values)) for a_ in sorted(pd.unique(meta.action))]
FOLDS += [("no gestures", "gestures", df.action.isin(NONGEST).values & nd, lambda ma: ~ma.action.isin(NONGEST).values),          # fold = the test set
          ("no locomotion", "locomotion", static & nd, lambda ma: ma.action.isin(g.LOCO).values)]
ma0, Xa0 = aligned(g.BMS_FIR)                                                     # response of Section 2.3 (Eq. (1), fitted on the segments without locomotion)
KR = []; ERR = {}
for split, fold, kmask, test_of in FOLDS:
    h8, n8 = est_kernel(kmask, 8); k8 = h8 / h8.sum()                              # as in scripts 23 and 34: nine lags, normalised
    ma, Xa = aligned(k8); e = seg_err(ma, Xa, test_of(ma))
    h25, n25 = est_kernel(kmask, L); k25 = h25[:K + 1] / h25[:K + 1].sum()         # 26 lags as in Section 2.3, weights of lags 0 to 8 kept and normalised (Section 3.3, last sentence)
    ma2, Xa2 = aligned(k25); e2 = seg_err(ma2, Xa2, test_of(ma2))
    e0 = seg_err(ma0, Xa0, test_of(ma0))
    ERR.setdefault(split, []).append((e, e2, e0))
    r = dict(split=split, fold=fold, fresh_samples_for_response=n8); r.update({"weight_lag_%d" % l: k8[l] for l in range(K + 1)})
    r.update(mean_delay_s=(np.arange(K + 1) * k8).sum() * DT, largest_difference_to_response_of_section_2_3=np.abs(k8 - g.BMS_FIR).max(), rows_of_the_fit=len(ma), test_segments=len(e), mae_W=e.abs().mean(), largest_W=e.abs().max(),
             mae_response_of_section_2_3_W=e0.abs().mean(), largest_response_of_section_2_3_W=e0.abs().max(), mae_26_lags_W=e2.abs().mean(), largest_26_lags_W=e2.abs().max(),
             largest_weight_difference_26_lags=np.abs(k25 - k8).max())
    KR.append(r)
KT = pd.DataFrame(KR); WL = ["weight_lag_%d" % l for l in range(K + 1)]; SUMM = []
for split, lst in ERR.items():
    e, e2, e0 = (pd.concat([x[i] for x in lst]) for i in range(3))
    SUMM.append(dict(split=split, fold="all folds", test_segments=len(e), mae_W=e.abs().mean(), largest_W=e.abs().max(), mae_response_of_section_2_3_W=e0.abs().mean(), largest_response_of_section_2_3_W=e0.abs().max(),
                     mae_26_lags_W=e2.abs().mean(), largest_26_lags_W=e2.abs().max()))
ses_k = KT[KT.split == "held-out session"]; spread = np.ptp(ses_k[WL].values, axis=0)
SUMM.append(dict(split="held-out session", fold="largest minus smallest weight over the %d folds" % len(ses_k), **{c: v for c, v in zip(WL, spread)}))
KOUT = pd.concat([KT, pd.DataFrame(SUMM)], ignore_index=True).round(4)
for c in ["fresh_samples_for_response", "rows_of_the_fit", "test_segments"]: KOUT[c] = KOUT[c].astype("Int64")          # counts; empty where they do not apply
KOUT.to_csv(os.path.join(HERE, "kernel_reidentification.csv"), index=False, encoding="utf-8-sig")
S3 = pd.DataFrame(SUMM[:4]).set_index("split")
KEY = {"held-out session": "held_out_session", "held-out action class": "held_out_action_class", "no gestures": "no_gestures", "no locomotion": "no_locomotion"}
D_RE = "error of the segment mean, proposed model, with the sensor response identified inside the training data of every fold (nine lags, frames outside the damping state, session means removed, weights normalised; 23_review_checks.py, part A2, and 34_review3_analyses.py, part C)"
for split, r in S3.iterrows():
    add("3.3", "reidentified_response_mae_" + KEY[split], r.mae_W, "W", "%s: mean absolute %s; %d test segments" % (split, D_RE, r.test_segments))
    add("3.3", "reidentified_response_largest_" + KEY[split], r.largest_W, "W", "%s: largest absolute error of the segment mean with the re-identified response" % split)
for split, r in S3.iterrows():
    add("3.3", "reidentified_response_26_lags_mae_" + KEY[split], r.mae_26_lags_W, "W", "extra, %s: the same with the response identified with 26 lags as in Section 2.3 (weights of lags 0 to 8 kept and normalised)" % split)
    add("3.3", "reidentified_response_26_lags_largest_" + KEY[split], r.largest_26_lags_W, "W", "extra, %s: largest absolute error with the response identified with 26 lags" % split)
for split, r in S3.iterrows():
    add("3.3", "response_of_section_2_3_mae_" + KEY[split], r.mae_response_of_section_2_3_W, "W", "check, %s: mean absolute error of the segment mean with the response of Section 2.3 (row \"Proposed\" of Table 6)" % split)
    add("3.3", "response_of_section_2_3_largest_" + KEY[split], r.largest_response_of_section_2_3_W, "W", "check, %s: largest absolute error with the response of Section 2.3" % split)
add("3.3", "reidentified_response_spread_session_folds", spread.max(), "", "largest difference in any weight between the %d responses of the session folds (largest minus smallest value of a lag, maximum over the %d lags)" % (len(ses_k), len(spread)))
add("3.3", "reidentified_response_largest_difference_to_section_2_3_session_folds", ses_k.largest_difference_to_response_of_section_2_3.max(), "", "largest difference in any weight between a response of the session folds and the response of Section 2.3")
add("3.3", "reidentified_response_lag_0_weight_session_folds_min", ses_k.weight_lag_0.min(), "", "smallest weight of lag 0 among the %d responses of the session folds" % len(ses_k))
add("3.3", "reidentified_response_lag_0_weight_session_folds_max", ses_k.weight_lag_0.max(), "", "largest weight of lag 0 among the %d responses of the session folds" % len(ses_k))

ST = pd.DataFrame(STAT); ST["value"] = ST.value.round(6)
ST.to_csv(os.path.join(HERE, "sensor_statistics.csv"), index=False, encoding="utf-8-sig")

# ================================================================== printed summary
v = ST.set_index("name").value; assert ST.name.is_unique
def sv(*names): return tuple(v[n] for n in names)
print("== A. Section 2.2 ==")
print("pack voltage %.3f-%.3f V, state of charge %.0f-%.0f %%; %d segments, %d frames, %.2f min; segment duration: median %.2f s, longest %.2f s" % sv(
    "pack_voltage_min", "pack_voltage_max", "state_of_charge_min", "state_of_charge_max", "segments", "frames", "telemetry_time", "segment_duration_median", "segment_duration_max"))
print("\n== B. time between two BMS readings (Sections 2.3 and 2.9) ==")
print("all segments: %d intervals, mean %.4f s, median %.4f s, range %.3f-%.3f s (1st to 99th percentile %.3f-%.3f s); median of the segment medians %.4f s" % sv(
    "bms_update_intervals", "bms_update_interval_mean", "bms_update_interval_median", "bms_update_interval_min", "bms_update_interval_max", "bms_update_interval_p01", "bms_update_interval_p99", "bms_update_interval_median_of_segment_medians"))
print("   length in frames (share of the intervals): " + ", ".join("%d frames %.1f%%" % (nf, 100 * s_) for nf, s_ in pd.Series(ivf).value_counts(normalize=True).head(3).sort_index().items()))
print("moving windows of %d locomotion segments: %d intervals, mean %.4f s, median %.4f s, range %.3f-%.3f s" % (nwin, len(gaps), gaps.mean(), np.median(gaps), gaps.min(), gaps.max()))
print("\n== C. BMS response of Eq. (1) (Section 2.3) ==")
print("fresh samples: %d (all segments %d; in the damping state %d, squat segment %d; %d sessions); sum of the 26 raw weights %.4f; lags with weight: %s; sum over lags 0-8 %.4f, over lags 9-25 %.4f" % (
    m_static.sum(), len(R), v["bms_response_fresh_samples_damping"], v["bms_response_fresh_samples_squat"], v["bms_response_sessions"], h.sum(), lags[h > 0].tolist(), h[:K + 1].sum(), h[K + 1:].sum()))
print("raw weights, lags 0-25:", np.round(h, 4))
print("normalised, lags 0-8 (rounded to three decimals first, as g1power.BMS_FIR):", np.round(fir_pkg, 4), "| largest difference to g1power.BMS_FIR %.1e" % np.abs(fir_pkg - g.BMS_FIR).max())
print("normalised, lags 0-8 (no intermediate rounding):                          ", np.round(fir_raw, 4))
print("mean delay %.2f frames = %.3f s (frame interval %.4f s); width: %.2f s (same standard deviation), %.2f s (equivalent width), %.2f s (lags above half maximum)" % (
    (lag_mean, lag_mean * DT, DT) + sv("bms_response_width_same_sd", "bms_response_width_equivalent", "bms_response_width_half_maximum")))
print("\n== D. main board (Section 2.3) ==")
print("current step %.4f A; current changes in %.2f%% of %d consecutive frame pairs (segments without locomotion %.2f%%, locomotion %.2f%%)" % (
    step, 100 * v["mainboard_current_share_changed"], pair.sum(), 100 * v["mainboard_current_share_changed_static"], 100 * v["mainboard_current_share_changed_locomotion"]))
for nm in ["static", "locomotion", "all"]: print("response to the lagged model output, lags %s, %-10s: %s  sum %.3f" % (LAGS, nm, np.round(MB[nm], 3), MB[nm].sum()))
fj = os.path.join(HERE, "v2_mb_fir.json")
if os.path.exists(fj): print("   check against v2_mb_fir.json (all data, normalised): largest difference %.1e" % np.abs(MB["all"] / MB["all"].sum() - np.array(json.load(open(fj, encoding="utf-8"))["mb_fir"])).max())
print("   the same for the main-board current, static:", np.round(wi_, 3))
print("gain (sum of the weights of Eq. (1)) %.4f; slope of segment means within sessions %.4f (per session %.3f-%.3f)" % ((h.sum(),) + sv("gain_segment_means_within_session", "gain_segment_means_per_session_min", "gain_segment_means_per_session_max")))
print("offset per session (W):"); print(SO[["session", "robot", "segments", "offset_W", "offset_mean_of_segment_means_W", "offset_sd_between_segments_W", "bias_single_intercept_mainboard_W", "bias_single_intercept_bms_W"]].round(2).to_string(index=False))
print("offset, mean over samples: %.2f-%.2f W, sd %.2f W, robot A %.2f W, robot B %.2f-%.2f W | mean of segment means: %.2f-%.2f W, sd %.2f W, robot A %.2f W | between the segments of one session: sd %.2f W" % sv(
    "offset_min_over_sessions", "offset_max_over_sessions", "offset_sd_between_sessions", "offset_robot_A", "offset_robot_B_min", "offset_robot_B_max", "offset_min_over_sessions_segment_means", "offset_max_over_sessions_segment_means",
    "offset_sd_between_sessions_segment_means", "offset_robot_A_segment_means", "offset_sd_between_segments_of_a_session"))
fo = os.path.join(HERE, "offset_forensics_sessions.csv")
if os.path.exists(fo): print("   check against offset_forensics_sessions.csv (column dP, written by 27_sensor_offset_forensics.py): largest difference %.1e W" % np.abs(SO.offset_W.values - pd.read_csv(fo, encoding="utf-8-sig").dP.values).max())
print("single intercept, one coefficient per joint type, all data: session bias %.2f to %+.2f W (main-board power), %.2f to %+.2f W (BMS power)" % (bias_mb.min(), bias_mb.max(), bias_bms.min(), bias_bms.max()))
print("\n== E. Supplementary Note S1 ==")
print("correlation of the offset over the %d sessions:    " % len(ses) + ", ".join("%s %+.2f" % (LBL[c][0], v["offset_correlation_between_sessions_" + LBL[c][0]]) for c in COV))
print("   with session values from sample means:        " + ", ".join("%s %+.2f" % (LBL[c][0], v["offset_correlation_between_sessions_sample_means_" + LBL[c][0]]) for c in COV))
print("correlation within a session (%d segments):      " % len(so) + ", ".join("%s %+.2f" % (LBL[c][0], v["offset_correlation_within_session_" + LBL[c][0]]) for c in COV))
print("offset against pack voltage within the sessions: %.3f W/V (95%% %.3f to %.3f; %d segments of %d sessions); with all %d sessions %.3f W/V" % (r5.slope, r5.slope - 1.96 * r5.stderr, r5.slope + 1.96 * r5.stderr, len(w5c), w5.boot.nunique(), len(ses), rall.slope))
print("\n== F. check of the alignment (Section 2.7; stored in Supplementary Table S1) ==")
print("rows of the fit %d in %d segments; first row of a segment %.2f-%.2f s after its start" % (len(y), meta.segid.nunique(), first_row.min(), first_row.max()))
print("\n== G. sensor response re-identified inside the training data (Section 3.3; MAE / largest error of the segment mean, W) ==")
print(S3[["test_segments", "mae_W", "largest_W", "mae_response_of_section_2_3_W", "largest_response_of_section_2_3_W", "mae_26_lags_W", "largest_26_lags_W"]].round(3).to_string())
print("%d responses of the session folds: largest minus smallest weight per lag" % len(ses_k), np.round(spread, 3), "-> %.3f; largest difference to the response of Section 2.3: %.3f; weight of lag 0: %.3f-%.3f" % (
    spread.max(), ses_k.largest_difference_to_response_of_section_2_3.max(), ses_k.weight_lag_0.min(), ses_k.weight_lag_0.max()))
print("\nwritten: sensor_statistics.csv (%d rows), bms_response_weights.csv, session_offsets.csv, kernel_reidentification.csv" % len(ST))
