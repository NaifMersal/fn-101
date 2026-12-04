# Answer key

For the trainer. The numbers are from the reference run of each lab
(`python labs/solutions/run_all.py`); the data generator has a fixed seed, so they are the
same on every machine. Each lab page has its own trainer's notes with the common errors.

## The data in numbers

| Fact | Value |
|---|---|
| Meters in the registry; with no reading in September | 600; 12 |
| Rows in the month file; accepted; rejected | 17,690; 17,561; 129 |
| Rejected by reason | MISSING_VALUE 40, DUPLICATE 30, UNKNOWN_METER 20, OUT_OF_RANGE 18, NOT_A_NUMBER 15, BAD_DATE 6 |
| Anomalies at factor 3.0; at 2.0 | 18; 27 |
| Anomalies per district at 3.0 | Al-Faisaliyah 4, Al-Khuzama 3, Al-Murooj 3, Al-Naseem 1, Al-Rabwa 5, Al-Yasmin 2 |
| Tickets; open; urgent callbacks | 400; 246; 25 |
| Ticket texts with a phone number | 14, of which 5 in Arabic-Indic digits |
| Branch ticket file: lines; lines that are not UTF-8 | 120; 7 (lines 12, 22, 37, 55, 82, 84, 94) |
| Raw ticket file: lines; accepted; rejected | 435; 400; 35 |
| Large file: rows | 100,000 |

## Evidence per lab

| Lab | What a finished lab leaves behind | Reference |
|---|---|---|
| 1.1 | A first script prints 7 L for the supplied meter readings. | `solutions/1.1/` |
| 1.2 | The bill prints M-0042, 7, and 3.5 on separate lines. | `solutions/1.2/` |
| 1.3 | The script reads two whole numbers and prints their difference in litres. | `solutions/1.3/` |
| 1.4 | The calculator prints the four correct labelled results for each input pair. | `solutions/1.4/` |
| 2.1 | The classifier gives one of three categories and passes both boundaries. | `solutions/2.1/` |
| 2.2 | The supplied accepted count is 3 and the total is 27. | `solutions/2.2/` |
| 2.3 | Two readings for M-01, one for M-03, and M-02 missing. | `solutions/2.3/` |
| 2.4 | Two districts in sorted order, with 27 and 0 total litres. | `solutions/2.4/` |
| 3.1 | The JSON summary accounts for six rows, accepts three and totals 27 litres. | `solutions/3.1/` |
| 3.2 | `out/decode_report.json`: 113 lines decoded, the 7 failing lines with position and byte | `solutions/3.2/` |
| 3.3 | `out/rejections.csv`: 35 lines with one of eight reasons; 400 + 35 = 435 | `solutions/3.3/` |
| 3.4 | `debug_log.md` for defects A and B; a regression test for each | `solutions/3.4/` |
| 4.1 | Two new orders have independent fields. Closing the first preserves the second. | `solutions/4.1/work_order.py` |
| 4.2 | An early or duplicate close raises ValueError. A single valid close is readable through the property. | `solutions/4.2/work_order.py` |
| 4.3 | On Thursday 17 September 2026, the emergency is due Friday 18 and the standard order Monday 21 under the exercise calendar. | `solutions/4.3/deadlines.py` |
| 4.4 | One update appears only on its order. The test fails on the original and passes on the fix. The brief includes a log and explanation. | `solutions/4.4/` |

## The three seeded defects

| | Where | The defect | The symptom | The fix |
|---|---|---|---|---|
| A | `load_readings`, `miqyas/readings.py` | a mutable default argument, `seen = set()` | a second load in one process accepts 0 rows and rejects 17,690 as DUPLICATE | default `None`, a new set inside the function |
| B | `median`, `miqyas/anomalies.py` | the values are not sorted | the report shows 0.653 as the median of M-0012; it is 0.696 | `sorted(values)` |
| C | `WorkOrder.updates`, `work_order.py` | A class list is shared by instances | An update to the first order appears on the second | Initialize a new list on each object |

## Where each course outcome is evidenced

| Outcome | Evidence in the course | Where |
|---|---|---|
| LO1 | a trace sheet, eight of ten right | drills 1 and 2 (ten snippets), lab 1.1, and the supervised check |
| LO2 | Trace instance fields and explain who owns the crew and the closing date | labs 4.1 and 4.2 |
| LO3 | a typed program that passes the relevant checks | labs 2.2 to 2.4 and 3.1 |
| LO4 | a rejection log that accounts for every line | labs 3.2 and 3.3 |
| LO5 | a log and a regression test per defect | labs 3.4 (A and B, AI off) and 4.4 (C, AI off for the first step) |
| LO6 | mixed orders run the right deadline methods, and the learner explains why | lab 4.3 |

## The supervised AI-off check

The check is one hour, in the room, on paper and in a locked editor: ten unseen snippets to
trace (eight right is the mark for LO1), one Parsons problem, and one debugging task with a
log. Include at least one unfamiliar object trace among the ten snippets. Use a separate private item to check whether the learner can explain a state change or select an appropriate method. Use the drills and labs 3.4 and 4.4 for the format. Keep unseen assessment items in the Academy's exam files.

## The follow-up task

Check its new rule against the explicit reporting date. The exact date passes; one day later is rejected. One test should show which reason wins when that row breaks a second rule. Check the recorded report rerun and the peer review.

## The capstone

The brief, the rules and the output contract are in `labs/capstone/README.md`. On the public
files a correct tool reports 505 rows, 447 accepted and 58 rejected: MISSING_VALUE 10,
DUPLICATE 10, NOT_A_NUMBER 8, BAD_DATE 7, OUT_OF_RANGE 7, UNKNOWN_CREW 6, CLOSED_BEFORE_OPENED 5,
UNKNOWN_KIND 5; 87 open orders are overdue on 2026-10-31. The supplied entry point is in the capstone starter. The report implementation is the participant's work. For the hidden tests, write a dataset with a seed of your own and
grade against it:

    python labs/_tools/make_capstone.py --seed <yours> --to <a folder outside the repository> --expected
    python labs/_tools/grade_capstone.py <the participant's project> <that folder>
