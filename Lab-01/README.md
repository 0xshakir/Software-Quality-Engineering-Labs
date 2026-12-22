# Lab 01: Orientation, STLC & Manual Test Case Design

Shakir Ahmed (CSC-23F-098)

> Actual results, statuses and screenshots are filled in only after running each test.

Precondition: user is on https://www.saucedemo.com. Steps: enter test data, click Login (TC_11: resize first).

| TC ID | Scenario | Test data | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC_01 | Valid login | standard_user / secret_sauce | Products page (/inventory.html) opens |  |  |
| TC_02 | Locked user | locked_out_user / secret_sauce | Login blocked with locked-out message |  |  |
| TC_03 | Wrong password | standard_user / wrong123 | Error shown, stays on login page |  |  |
| TC_04 | Unknown username | abc_user / secret_sauce | Error shown, stays on login page |  |  |
| TC_05 | Both fields blank | blank | 'Username is required' error |  |  |
| TC_06 | Blank password | standard_user / blank | 'Password is required' error |  |  |
| TC_07 | Spaces only (boundary) | 3 spaces / 3 spaces | Login rejected with an error |  |  |
| TC_08 | Very long username (boundary) | 256 x 'a' / secret_sauce | Login rejected, layout intact |  |  |
| TC_09 | SQL-style input | ' OR '1'='1 / x | Login rejected, no database error |  |  |
| TC_10 | Password masking | secret_sauce | Characters are masked |  |  |
| TC_11 | Small window | width 375 px | Form usable without horizontal scroll |  |  |


Pass % = Passed / Total x 100 = ______
