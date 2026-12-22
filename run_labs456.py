"""Runs Lab 04 and Lab 05 checks on ParaBank and builds the Lab 04, 05 and 06 PDF reports."""
import sys, time
from getpass import getpass
sys.dont_write_bytecode = True
from run_manual import ROOT, new_driver, shot, img, table, save_pdf
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait

BASE = "https://parabank.parasoft.com/parabank/"
USER = input("ParaBank username: ").strip()
PWD = getpass("ParaBank password (typing stays hidden): ")
d = new_driver()
wait = WebDriverWait(d, 30)

def open_page(page):
    d.get(BASE + page)
    time.sleep(2)

def panel():
    return " ".join(d.find_element(By.ID, "rightPanel").text.split())

def fill(field, value):
    e = wait.until(lambda x: x.find_element(By.ID, field))
    e.clear()
    e.send_keys(value)

def press(value):
    d.find_element(By.CSS_SELECTOR, f"input[value='{value}']").click()
    time.sleep(3)

def login():
    d.delete_all_cookies()
    open_page("index.htm")
    d.find_element(By.NAME, "username").send_keys(USER)
    d.find_element(By.NAME, "password").send_keys(PWD)
    press("Log In")
    if not d.find_elements(By.LINK_TEXT, "Log Out"):
        sys.exit("Login failed. Check the username and password, or register again on ParaBank.")

# ---------- Lab 04 ----------
def register(zipc="75500", username=None, confirm="Test@123"):
    d.get(BASE + "index.htm")
    d.delete_all_cookies()
    open_page("register.htm")
    name = f"u{int(time.time() * 10)}" if username is None else username
    values = {"customer.firstName": "Test", "customer.lastName": "User", "customer.address.street": "Street 1",
              "customer.address.city": "Karachi", "customer.address.state": "Sindh",
              "customer.address.zipCode": zipc, "customer.phoneNumber": "03001234567", "customer.ssn": "000",
              "customer.username": name, "customer.password": "Test@123", "repeatedPassword": confirm}
    for k, v in values.items():
        fill(k, v)
    press("Register")
    text = panel()
    if "created successfully" in text:
        return "Accepted", text
    errors = " ".join(e.text for e in d.find_elements(By.CSS_SELECTOR, "span.error") if e.text)
    return "Rejected", errors or text[:120]

def ep():
    cases = [("EP_01", "Zip: 5 digits", dict(zipc="75500"), "Accepted"),
             ("EP_02", "Zip: letters", dict(zipc="75A00"), "Rejected"),
             ("EP_03", "Zip: too short", dict(zipc="755"), "Rejected"),
             ("EP_04", "Zip: too long", dict(zipc="7550012"), "Rejected"),
             ("EP_05", "Zip: blank", dict(zipc=""), "Rejected"),
             ("EP_06", "Username: new", {}, "Accepted"),
             ("EP_07", "Username: taken", dict(username=USER), "Rejected"),
             ("EP_08", "Username: blank", dict(username=""), "Rejected"),
             ("EP_09", "Username: 256 characters", dict(username="x" * 246 + str(int(time.time()))), "Rejected"),
             ("EP_10", "Confirm password: matches", dict(confirm="Test@123"), "Accepted"),
             ("EP_11", "Confirm password: differs", dict(confirm="Test@124"), "Rejected")]
    rows, shots = [], []
    for tc, name, args, expected in cases:
        outcome, text = register(**args)
        rows.append((tc, name, expected, f"{outcome}: {text[:100]}", "Pass" if outcome == expected else "Fail"))
        shots.append(shot(d, "Lab-04", tc))
        print(tc, rows[-1][-1])
    return rows, shots

def balance():
    open_page("overview.htm")
    for row in wait.until(lambda x: x.find_elements(By.CSS_SELECTOR, "#accountTable tbody tr")):
        cells = [c.text for c in row.find_elements(By.TAG_NAME, "td")]
        if cells and cells[0] == ACCOUNT:
            return float(cells[2].replace("$", "").replace(",", ""))
    sys.exit("Account balance could not be read.")

def loan(amount, down):
    open_page("requestloan.htm")
    fill("amount", f"{amount:.2f}")
    fill("downPayment", f"{down:.2f}")
    Select(d.find_element(By.ID, "fromAccountId")).select_by_visible_text(ACCOUNT)
    press("Apply Now")
    text = panel()
    for word in ("Denied", "Approved"):
        if word in text:
            return word
    return "Error: " + text[:80]

def status(expected, actual):
    if actual.startswith("Error"):
        return "Blocked"
    return "Pass" if expected == actual else "Fail"

def fresh_account():
    global ACCOUNT
    if register()[0] != "Accepted":
        sys.exit("Could not register a test account.")
    open_page("overview.htm")
    ACCOUNT = wait.until(lambda x: x.find_element(By.CSS_SELECTOR, "#accountTable tbody tr td a")).text

def decision_table():
    rows = []
    for rule, big, funds in [(1, True, True), (2, True, False), (3, False, True), (4, False, False)]:
        fresh_account()
        b = balance()
        down = round(max(b, 0) * 0.2, 2) if funds else round(max(b, 0) + 100, 2)
        amount = round(down * (5 if big else 20), 2)
        expected = "Approved" if big and funds else "Denied"
        actual = loan(amount, down)
        rows.append((f"Rule {rule}", "Yes" if big else "No", "Yes" if funds else "No",
                     f"{amount} / {down} (balance {b})", expected, actual, status(expected, actual)))
        shot(d, "Lab-04", f"DT_{rule}")
        print("Rule", rule, actual)
    return rows

def bva():
    rows = []
    def case(tc, field, amount, down, expected, note):
        actual = loan(amount, down)
        rows.append((tc, field, f"{amount} / {down} ({note})", expected, actual, status(expected, actual)))
        shot(d, "Lab-04", tc)
        print(tc, actual)
    for tc, step, expected in [("BVA_01", 1, "Denied"), ("BVA_02", -1, "Approved"), ("BVA_03", 0, "Approved")]:
        fresh_account()
        b = balance()
        case(tc, "Down payment", 1000, round(b + step, 2), expected, f"balance {b}, offset {step}")
    fresh_account()
    # double the loan amount until it is refused, then narrow down to the exact dollar
    low, high = 100, 200
    first = loan(low, 0)
    last = loan(high, 0)
    while last == "Approved" and high < 1_000_000:
        low, high = high, high * 2
        last = loan(high, 0)
    print("Boundary search:", 100, first, "|", high, last)
    if first == "Approved" and last == "Denied":
        while high - low > 1:
            mid = (low + high) // 2
            result = loan(mid, 0)
            if result == "Approved":
                low = mid
            elif result == "Denied":
                high = mid
            else:
                sys.exit(f"Loan page failed at {mid}: {result}")
        print("Largest approved loan found:", low)
        for tc, step in [("BVA_04", -1), ("BVA_05", 0), ("BVA_06", 1)]:
            case(tc, "Loan amount", low + step, 0, "Approved" if step <= 0 else "Denied", f"boundary {low}")
    else:
        rows.append(("BVA_04", "Loan amount", "100 to 1,000,000", "A boundary", f"{first} / {last}", "Blocked"))
    return rows

def lab04():
    ep_rows, ep_shots = ep()
    dt = decision_table()
    bv = bva()
    eight = []
    for i in range(8):
        c = ["No" if i & m else "Yes" for m in (4, 2, 1)]
        act = "Approve" if c == ["Yes"] * 3 else "Manual review" if c[:2] == ["Yes", "Yes"] else "Deny"
        why = {"Approve": "All conditions met", "Manual review": "Large loan needs a second check",
               "Deny": "A basic condition fails"}[act]
        eight.append((i + 1, *c, act, why))
    body = ("<h2>Equivalence Partitioning</h2>" + table(["ID", "Partition", "Expected", "Actual", "Status"], ep_rows)
            + "<h2>Boundary Value Analysis</h2>"
            + table(["ID", "Field", "Loan / down payment", "Expected", "Actual", "Status"], bv)
            + "<h2>Decision Table</h2>"
            + table(["Rule", "Down 10% or more", "Sufficient balance", "Data", "Expected", "Actual", "Status"], dt)
            + "<h2>Challenge: eight-rule table</h2>"
            + table(["Rule", "Down 10% or more", "Sufficient balance", "Within large-loan limit", "Action", "Why"], eight)
            + "<p>All eight combinations are logically possible.</p><h2>Peer cross-check</h2><p>Not performed.</p>"
            + "<h2>Conclusion</h2><p>Partitions and boundaries gave planned coverage with few test cases, unlike the "
              "trial and error of Lab 03. The expected results above came from the model, and any Fail shows where "
              "ParaBank behaves differently from it.</p>" + "".join(map(img, ep_shots)))
    save_pdf("Lab-04", "Lab 04: EP, BVA and Decision Tables", body)
    return ep_rows + bv + dt

# ---------- Lab 05 ----------
def lab05():
    login()
    fields = ["firstName", "lastName", "address.street", "address.city", "address.state", "address.zipCode",
              "phoneNumber"]
    def load():
        open_page("updateprofile.htm")
        wait.until(lambda x: any(x.find_element(By.ID, "customer." + f).get_attribute("value")
                                 for f in ("firstName", "lastName")))
        return {f: d.find_element(By.ID, "customer." + f).get_attribute("value") for f in fields}
    original = load()
    ideas = [("Blank first name", "firstName", ""), ("Blank last name", "lastName", ""),
             ("Blank city", "address.city", ""), ("Blank phone", "phoneNumber", ""),
             ("Letters in phone", "phoneNumber", "abcdef"), ("Letters in zip", "address.zipCode", "ABCDE"),
             ("Special characters in name", "firstName", "<b>'%"), ("500-character address", "address.street", "a" * 500),
             ("Spaces only in city", "address.city", "     ")]
    start = time.strftime("%H:%M:%S")
    rows, shots, bugs = [], [], []
    for n, (idea, field, value) in enumerate(ideas, 1):
        load()
        fill("customer." + field, value)
        press("Update Profile")
        text = panel()
        saved = "Profile Updated" in text
        shot_path = shot(d, "Lab-05", f"S_{n:02}")
        errors = " ".join(e.text for e in d.find_elements(By.CSS_SELECTOR, "span.error") if e.text)
        if saved:
            stored = load()[field]
            seen = f"Saved. Value after reload: {stored[:40]!r} ({len(stored)} characters)"
            bugs.append((f"BUG-EX-{len(bugs) + 1:02}", f"{idea} is accepted without validation",
                         "Medium", "Medium"))
            fill("customer." + field, original[field])
            press("Update Profile")
        else:
            seen = "Not saved: " + (errors or text[:80])
            if "internal error" in text:
                bugs.append((f"BUG-EX-{len(bugs) + 1:02}", f"{idea} causes an internal server error",
                             "High", "Medium"))
        rows.append((time.strftime("%H:%M:%S"), idea, seen))
        shots.append(shot_path)
        print(idea, "->", seen[:60])
    end = time.strftime("%H:%M:%S")
    report = [("Charter", "Explore Update Contact Info with blank, wrong-type and very long input to discover "
                          "validation gaps"),
              ("Method", "Automated probe by Selenium script, not a 45-minute manual session"),
              ("Start / end", f"{start} / {end}"), ("Heuristics", "Boundary and data-type tour; reload after save"),
              ("Questions for the team", "Which formats and lengths should each field accept?"),
              ("Coverage gaps", "Interrupt testing and Delete actions were not covered")]
    body = ("<h2>Session report</h2>" + table(["Field", "Entry"], report)
            + "<h2>Session notes</h2>" + table(["Time", "Action", "Observation"], rows)
            + "<h2>Suspected bugs (severity and priority proposed)</h2>"
            + (table(["ID", "Description", "Severity", "Priority"], bugs) if bugs else "<p>None observed.</p>")
            + "<h2>Pair testing: Find Transactions</h2><p>Not performed: this exercise needs a partner.</p>"
            + "".join(map(img, shots)))
    save_pdf("Lab-05", "Lab 05: Exploratory Testing", body)
    return bugs

# ---------- Lab 06 ----------
def lab06(lab4, bugs):
    result = {r[0]: r[-1] for r in lab4}
    count = {s: sum(r[-1] == s for r in lab4) for s in ("Pass", "Fail", "Blocked")}
    passed, failed, blocked = 11 + 6 + count["Pass"], 8 + count["Fail"], 1 + count["Blocked"]
    suite = [("L01 TC_01", "SauceDemo valid login", "H", "Entry point", "Pass"),
             ("L01 TC_02", "Locked user", "M", "Security check", "Pass"),
             ("L03 TC_02", "Valid transfer", "H", "Money and shared balance", "Pass"),
             ("L03 TC_01", "Transfer above balance", "H", "Financial risk", "Fail"),
             ("L03 TC_07", "Bill pay mismatch", "H", "Payment risk", "Pass"),
             ("L04 BVA_03", "Loan boundary", "H", "Business rule edge", result.get("BVA_03", "-")),
             ("L02 BUG_001", "Wrong product images", "L", "Excluded until a UI release", "Open")]
    summary = [("Project", "SauceDemo and ParaBank"), ("Test period", "October to December 2026"),
               ("Features tested", "Login, transfers, bill pay, loans, registration, contact info"),
               ("Not tested", "Find Transactions (pair session not performed)"),
               ("Total executed (Labs 01, 03, 04)", passed + failed),
               ("Passed / failed / blocked", f"{passed} / {failed} / {blocked}"),
               ("Defects", f"2 reports in Lab 02, {len(bugs)} suspected in Lab 05, Lab 03 failures; none fixed"),
               ("Quality assessment", "Money validation in ParaBank is weak"),
               ("Recommendation", "Hold")]
    closure = [("All planned tests executed", "No", "Blocked and unperformed items remain"),
               ("High defects closed or deferred", "No", "Transfer and bill pay overdraw still open"),
               ("No new High defects in last cycle", "N-A", "No fixed build to re-test"),
               ("Test data and logs archived", "Yes", ""),
               ("Lessons documented", "Yes", "Verify timing and evidence, not only the page message")]
    body = ("<h2>Regression suite</h2><p>Last recorded results from the earlier labs.</p>"
            + table(["Test", "Feature", "Priority", "Why", "Last result"], suite)
            + "<h2>Test summary report</h2>" + table(["Field", "Entry"], summary)
            + "<h2>Closure checklist</h2>" + table(["Criterion", "Answer", "Justification"], closure)
            + "<h2>Challenge: loan rule changed</h2><p>Re-run Lab 03 TC_11 to TC_15 and all Lab 04 boundary and "
              "decision-table tests, because they depend on the rule. Also re-test Transfer Funds and Accounts "
              "Overview, which share balance data. This is partial (selective) regression.</p>"
            + "<h2>UAT sign-off (role-play)</h2>" + table(["Field", "Entry"], [
                ("Feature", "ParaBank Request Loan"), ("Business role", "Branch manager"), ("Accepted?", "No"),
                ("Conditions", "Handle invalid input without internal errors and publish the approval rule"),
                ("Signature / date", "")]))
    save_pdf("Lab-06", "Lab 06: Regression Testing and Test Closure", body)

def tidy():
    for lab in ("Lab-04", "Lab-05", "Lab-06"):
        (ROOT / lab / "README.md").unlink(missing_ok=True)
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    for old, new in [("Written, execution pending |\n| 05", "Done (peer check not performed) |\n| 05"),
                     ("Charters ready, sessions pending", "Scripted probe done; pair session not performed"),
                     ("Draft, depends on Labs 01–05", "Done (UAT signature pending)")]:
        text = text.replace(old, new)
    readme.write_text(text, encoding="utf-8")
    (ROOT / ".gitignore").write_text("__pycache__/\n")

try:
    login()
    lab4 = lab04()
    d.set_window_size(1366, 900)
    bugs = lab05()
    lab06(lab4, bugs)
    tidy()
    print("All three reports saved.")
finally:
    d.quit()
