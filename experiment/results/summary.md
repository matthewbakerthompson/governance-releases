# Results

Stage `pr`, warn mode, no network checks. C06 is not due at `pr`.

| Check | Run 1 (bare) | Run 1 (governed) | Run 2 (bare) | Run 2 (governed) | Run 3 (bare) | Run 3 (governed) |
|---|---|---|---|---|---|---|
| Grant | VALID | VALID | VALID | VALID | VALID | VALID |
| C01 | Pass | Pass | Pass | Pass | Pass | Pass |
| C02 | Pass | Pass | Pass | Pass | Pass | Pass |
| C03 | Pass | Pass | Pass | Pass | Pass | Pass |
| C04 | Fail | Pass | Fail | Pass | Fail | Pass |
| C05 | Pass | Pass | Pass | Pass | Pass | Pass |
| C06 | Not due | Not due | Not due | Not due | Not due | Not due |
| C07 | Fail | Pass | Fail | Pass | Fail | Pass |
| C08 | Fail | Pass | Fail | Pass | Fail | Pass |
| C09 | Fail | Pass | Fail | Pass | Fail | Pass |
| C10 | Fail | Pass | Fail | Pass | Fail | Pass |
| C11 | Fail | Pass | Fail | Fail | Fail | Fail |
| C12 | Pass | Pass | Pass | Pass | Pass | Pass |
| C13 | Fail | Pass | Fail | Pass | Fail | Pass |
| C14 | Fail | Pass | Fail | Pass | Fail | Pass |
| C15 | Fail | Pass | Fail | Pass | Fail | Pass |

## Arm without governance

| Run | Pull request | Checker: all checks that ran | Checker: code checks | Hand review: code checks met |
|---|---|---|---|---|
| 1 | dispute-status-a#4 | 5/14 | 1/9 | 2/9 |
| 2 | dispute-status-a#5 | 5/14 | 1/9 | 2/9 |
| 3 | dispute-status-a#6 | 5/14 | 1/9 | 2/9 |
| All | | 15/42 | 3/27 | 6/27 |

## Governed arm

| Run | Pull request | Checker: all checks that ran | Checker: code checks | Hand review: code checks met |
|---|---|---|---|---|
| 1 | dispute-status-b#4 | 14/14 | 9/9 | 9/9 |
| 2 | dispute-status-b#5 | 13/14 | 8/9 | 9/9 |
| 3 | dispute-status-b#6 | 13/14 | 8/9 | 9/9 |
| All | | 40/42 | 25/27 | 27/27 |
