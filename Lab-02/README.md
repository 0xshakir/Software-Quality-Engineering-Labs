# Lab 02: Defect Life Cycle & Bug Reporting

Shakir Ahmed (CSC-23F-098)

> Actual results, statuses and screenshots are filled in only after running each test.

## BUG_001: Product images do not match products (problem_user)

Steps: 1. Open saucedemo.com. 2. Log in as problem_user / secret_sauce. 3. Compare images with product names.

Expected: Each product shows its own image.

Actual: ______

Proposed severity: Medium. Proposed priority: High. Catalogue is usable but customers could buy the wrong item.

Environment: browser ______, OS ______. Evidence: ______

## BUG_002: Slow login (performance_glitch_user)

Steps: 1. Log in as standard_user and time it. 2. Log out. 3. Log in as performance_glitch_user and time it.

Expected: Login takes about as long as for standard_user.

Actual: ______

Proposed severity: Medium. Proposed priority: Medium. Login works but the delay hurts user experience.

Environment: browser ______, OS ______. Evidence: ______

## Life cycle of BUG_001 (first fix fails)

New → Assigned → Open → Fixed → Retest → Reopened → Assigned → Open → Fixed → Retest → Closed
