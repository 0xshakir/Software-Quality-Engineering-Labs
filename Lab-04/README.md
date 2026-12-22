# Lab 04: EP, BVA & Decision Tables

Shakir Ahmed (CSC-23F-098)

> Actual results, statuses and screenshots are filled in only after running each test.

## Equivalence partitioning

| ID | Field | Partition | Data | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| EP_01 | Zip | Valid: 5 digits | 75500 | Accepted |  |  |
| EP_02 | Zip | Invalid: letters | 75A00 | Rejected |  |  |
| EP_03 | Zip | Invalid: short | 755 | Rejected |  |  |
| EP_04 | Zip | Invalid: long | 7550012 | Rejected |  |  |
| EP_05 | Zip | Invalid: blank |  | Required error |  |  |
| EP_06 | Username | Valid: new | new unique name | Accepted |  |  |
| EP_07 | Username | Invalid: taken | john | Rejected |  |  |
| EP_08 | Username | Invalid: blank |  | Required error |  |  |
| EP_09 | Username | Invalid: very long | 256 chars | Rejected |  |  |
| EP_10 | Confirm password | Valid: matches | Test@123 / Test@123 | Accepted |  |  |
| EP_11 | Confirm password | Invalid: differs | Test@123 / Test@124 | Mismatch error |  |  |

## Boundary value analysis

Find B and L on the live site first: B = ______, L = ______. Fill expected results from that finding.

| ID | Field | Value | Expected | Actual | Status |
|---|---|---|---|---|---|
| BVA_01 | Down payment (loan 10000) | B-1 |  |  |  |
| BVA_02 | Down payment (loan 10000) | B |  |  |  |
| BVA_03 | Down payment (loan 10000) | B+1 |  |  |  |
| BVA_04 | Loan amount (fixed down payment) | L-1 |  |  |  |
| BVA_05 | Loan amount (fixed down payment) | L |  |  |  |
| BVA_06 | Loan amount (fixed down payment) | L+1 |  |  |  |

Lab 03 guess confirmed or revised: ______

## Decision table

| Rule | Down payment ≥ 10% | Sufficient balance | Expected | Actual |
|---|---|---|---|---|
| 1 | Yes | Yes | Approve |  |
| 2 | Yes | No | Deny |  |
| 3 | No | Yes | Deny |  |
| 4 | No | No | Deny |  |

## Challenge: third condition

| Rule | Down ≥ 10% | Sufficient balance | Loan within large-loan limit | Expected | Why |
|---|---|---|---|---|---|
| 1 | Yes | Yes | Yes | Approve | All conditions met |
| 2 | Yes | Yes | No | Manual review | Large loan needs a second check |
| 3 | Yes | No | Yes | Deny | A basic condition fails |
| 4 | Yes | No | No | Deny | A basic condition fails |
| 5 | No | Yes | Yes | Deny | A basic condition fails |
| 6 | No | Yes | No | Deny | A basic condition fails |
| 7 | No | No | Yes | Deny | A basic condition fails |
| 8 | No | No | No | Deny | A basic condition fails |

All eight combinations are logically possible. Rules where the down payment is under 10% of a large loan yet the balance is insufficient may be rare for wealthy customers, but can occur.

## Peer cross-check

______

## Conclusion

______
