# Lab 06: Regression Testing & Test Closure / UAT

Shakir Ahmed (CSC-23F-098)

> Actual results, statuses and screenshots are filled in only after running each test.

## Regression suite

| Test | Feature | Priority | Why | Result |
|---|---|---|---|---|
| L01 TC_01 | SauceDemo valid login | H | Entry point for other tests |  |
| L01 TC_02 | Locked user | M | Security check |  |
| L03 TC_01 | Valid transfer | H | Money and shared balance logic |  |
| L03 TC_02 | Transfer above balance | H | Financial risk |  |
| L03 TC_08 | Bill pay mismatch | H | Payment risk |  |
| L04 BVA_02 | Loan boundary | H | Business rule edge |  |
| L02 BUG_001 | Wrong product images | L | Exclude until a UI release |  |

## Test summary report

| Field | Entry |
|---|---|
| Project / application |  |
| Test period |  |
| Features tested |  |
| Features not tested and why |  |
| Total executed |  |
| Passed / failed / blocked |  |
| Defects found / fixed / open |  |
| Quality assessment |  |
| Release / hold / conditional |  |

## Closure checklist

| Criterion | Yes / No / N-A | Justification |
|---|---|---|
| All planned tests executed |  |  |
| High defects closed or deferred |  |  |
| No new High defects in last cycle |  |  |
| Test data and logs archived |  |  |
| Lessons documented |  |  |

## Challenge: loan rule changed

Re-run Lab 03 TC_13 to TC_16 and all Lab 04 BVA and decision-table tests, because they depend on the down-payment rule. Also re-test Transfer Funds and Accounts Overview, which share balance data. This is partial (selective) regression: the changed module and its dependents, not the whole suite.

## UAT sign-off

| Field | Entry |
|---|---|
| Feature | ParaBank Request Loan |
| Business role | Branch manager |
| Accepted? |  |
| Comments / conditions |  |
| Signature / date |  |
