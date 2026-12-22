# Lab 03: Business-Rule Discovery (ParaBank)

Shakir Ahmed (CSC-23F-098)

> Actual results, statuses and screenshots are filled in only after running each test.

## Scenarios

| ID | Scenario | Expected |
|---|---|---|
| TS_01 | Valid transfer | Both balances update correctly |
| TS_02 | Transfer above balance | Rejected |
| TS_03 | Zero or negative amount | Rejected |
| TS_04 | Same source and destination | Rejected |
| TS_05 | Valid bill payment | Balance reduced by amount |
| TS_06 | Invalid bill payment input | Field errors, no debit |
| TS_07 | Affordable loan | Approved |
| TS_08 | Unaffordable loan | Denied |

## Test cases

Log in, open the module, enter the data and submit.

| TC ID | Module | Scenario | Data | Expected | Priority | Req | Actual | Status |
|---|---|---|---|---|---|---|---|---|
| TC_01 | Transfer | Valid amount | 10 | Success, balances change by 10 | High | REQ_01 |  |  |
| TC_02 | Transfer | Amount above balance | balance + 500 | Rejected, balances unchanged | High | REQ_02 |  |  |
| TC_03 | Transfer | Negative amount | -50 | Rejected | High | REQ_03 |  |  |
| TC_04 | Transfer | Zero amount | 0 | Rejected | Medium | REQ_03 |  |  |
| TC_05 | Transfer | Same account | From = To | Rejected | Medium | REQ_04 |  |  |
| TC_06 | Transfer | Non-numeric amount | abc | Validation error | Medium | REQ_03 |  |  |
| TC_07 | Bill Pay | All fields valid | amount 10 | Payment confirmed, balance reduced | High | REQ_01 |  |  |
| TC_08 | Bill Pay | Account numbers differ | 12345 / 54321 | Mismatch error, no debit | High | REQ_05 |  |  |
| TC_09 | Bill Pay | All fields blank | blank | Required-field errors | Medium | REQ_05 |  |  |
| TC_10 | Bill Pay | Non-numeric amount | ten | Validation error | Medium | REQ_03 |  |  |
| TC_11 | Bill Pay | Amount above balance | balance + 500 | Rejected | High | REQ_02 |  |  |
| TC_12 | Bill Pay | Negative amount | -10 | Rejected, no credit | High | REQ_03 |  |  |
| TC_13 | Loan | Small loan, large down payment | 100 / 50 | Approved | Medium | REQ_06 |  |  |
| TC_14 | Loan | Huge loan, tiny down payment | 1000000 / 1 | Denied | Medium | REQ_06 |  |  |
| TC_15 | Loan | Down payment above balance | 1000 / balance + 1 | Denied | High | REQ_06 |  |  |
| TC_16 | Loan | Blank fields | blank | Validation error | Medium | REQ_06 |  |  |

## Traceability matrix

| Req ID | Inferred rule | Test cases | Covered? |
|---|---|---|---|
| REQ_01 | Money moved equals the entered amount | TC_01, TC_07 |  |
| REQ_02 | Cannot spend more than the balance | TC_02, TC_11 |  |
| REQ_03 | Amount must be a positive number | TC_03, TC_04, TC_06, TC_10, TC_12 |  |
| REQ_04 | Source and destination must differ | TC_05 |  |
| REQ_05 | Payee details are mandatory and consistent | TC_08, TC_09 |  |
| REQ_06 | Loan decision depends on amount, down payment and funds | TC_13 to TC_16 |  |

## Loan rule challenge

| Loan amount | Down payment | Result |
|---|---|---|
| 1000 | 0 |  |
| 1000 | 50 |  |
| 1000 | 99 |  |
| 1000 | 100 |  |
| 1000 | 101 |  |
| 1000 | 200 |  |
| 1000 | 500 |  |
| 1000 | 1000 |  |

Inferred rule: ______ (confidence: ______)

## Peer cross-check

______

Pass %: ______

## Conclusion

______
