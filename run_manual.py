"""Executes Lab 01 and Lab 02 on saucedemo.com, records what really happens, saves PDF reports."""
import base64, html, platform, time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parent
URL = "https://www.saucedemo.com"
PWD = "secret_sauce"
STUDENT = "Shakir Ahmed (CSC-23F-098)"

def new_driver(headless=False):
    o = webdriver.ChromeOptions()
    o.add_argument("--window-size=1366,900")
    o.add_experimental_option("prefs", {"credentials_enable_service": False,
                                        "profile.password_manager_leak_detection": False})
    if headless:
        o.add_argument("--headless=new")
    return webdriver.Chrome(options=o)

def login(d, user, pwd):
    """Returns (logged_in, observed_text, seconds)."""
    d.get(URL)
    d.delete_all_cookies()
    d.get(URL)
    d.find_element(By.ID, "user-name").send_keys(user)
    d.find_element(By.ID, "password").send_keys(pwd)
    start = time.time()
    d.find_element(By.ID, "login-button").click()
    WebDriverWait(d, 30).until(lambda x: "inventory" in x.current_url
                               or x.find_elements(By.CSS_SELECTOR, "[data-test='error']"))
    secs = time.time() - start
    if "inventory" in d.current_url:
        return True, "Products page opened", secs
    return False, d.find_element(By.CSS_SELECTOR, "[data-test='error']").text, secs

def shot(d, lab, name):
    folder = ROOT / lab / "Output" / "screenshots"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{name}.png"
    d.save_screenshot(str(path))
    return path

def img(path):
    data = base64.b64encode(path.read_bytes()).decode()
    return f"<h3>{path.stem}</h3><img src='data:image/png;base64,{data}'>"

def table(head, rows):
    def tr(cells, tag):
        return "<tr>" + "".join(f"<{tag}>{html.escape(str(c))}</{tag}>" for c in cells) + "</tr>"
    return "<table>" + tr(head, "th") + "".join(tr(r, "td") for r in rows) + "</table>"

def save_pdf(lab, title, body):
    page = ("<meta charset='utf-8'><style>body{font-family:Arial;font-size:11px}"
            "table{border-collapse:collapse;width:100%}td,th{border:1px solid #444;padding:4px;text-align:left}"
            f"img{{max-width:100%;border:1px solid #999}}</style><h1>{title}</h1>"
            f"<p>{STUDENT}<br>Executed by Selenium script on {time.strftime('%d-%m-%Y %H:%M')}, "
            f"{platform.system()} {platform.release()}, Chrome</p>{body}")
    tmp = ROOT / lab / "report.html"
    tmp.write_text(page, encoding="utf-8")
    d = new_driver(headless=True)
    try:
        d.get(tmp.as_uri())
        pdf = ROOT / lab / f"{lab}_Report.pdf"
        pdf.write_bytes(base64.b64decode(d.print_page()))
        print("Saved", pdf)
    finally:
        d.quit()
        tmp.unlink()

def lab01():
    # id, scenario, user, password, login expected, text expected in result
    cases = [
        ("TC_01", "Valid login", "standard_user", PWD, True, ""),
        ("TC_02", "Locked user", "locked_out_user", PWD, False, "locked out"),
        ("TC_03", "Wrong password", "standard_user", "wrong123", False, "do not match"),
        ("TC_04", "Unknown username", "abc_user", PWD, False, "do not match"),
        ("TC_05", "Both fields blank", "", "", False, "Username is required"),
        ("TC_06", "Blank password", "standard_user", "", False, "Password is required"),
        ("TC_07", "Spaces only", "   ", "   ", False, ""),
        ("TC_08", "Very long username", "a" * 256, PWD, False, ""),
        ("TC_09", "SQL-style input", "' OR '1'='1", "x", False, ""),
    ]
    rows, shots = [], []
    d = new_driver()
    try:
        for tc, name, user, pwd, want, text in cases:
            ok, seen, _ = login(d, user, pwd)
            passed = ok == want and text.lower() in seen.lower()
            data = f"{user if len(user) < 40 else '256 x a'} / {pwd}"
            expected = "Login succeeds" if want else f"Login rejected {text}"
            rows.append((tc, name, data, expected, seen, "Pass" if passed else "Fail"))
            shots.append(shot(d, "Lab-01", tc))

        d.get(URL)
        kind = d.find_element(By.ID, "password").get_attribute("type")
        rows.append(("TC_10", "Password masking", PWD, "Field type is password", f"Field type is {kind}",
                     "Pass" if kind == "password" else "Fail"))
        d.execute_cdp_cmd("Emulation.setDeviceMetricsOverride",
                          {"width": 375, "height": 700, "deviceScaleFactor": 1, "mobile": True})
        d.get(URL)
        wide = d.execute_script("return document.documentElement.scrollWidth")
        rows.append(("TC_11", "Small window", "width 375 px", "No horizontal scroll",
                     f"Page width {wide} px", "Pass" if wide <= 375 else "Fail"))
        shots.append(shot(d, "Lab-01", "TC_11"))
    finally:
        d.quit()
    passed = sum(r[-1] == "Pass" for r in rows)
    body = table(["TC ID", "Scenario", "Test data", "Expected", "Actual", "Status"], rows)
    body += f"<p><b>Pass %: {passed}/{len(rows)} = {100 * passed / len(rows):.1f}%</b></p>"
    save_pdf("Lab-01", "Lab 01: Manual Test Case Design and Execution", body + "".join(map(img, shots)))

def images(d, user):
    login(d, user, PWD)
    return {i.find_element(By.CSS_SELECTOR, ".inventory_item_name").text:
            i.find_element(By.CSS_SELECTOR, "img").get_attribute("src")
            for i in d.find_elements(By.CSS_SELECTOR, ".inventory_item")}

def lab02():
    d = new_driver()
    try:
        good = images(d, "standard_user")
        bad = images(d, "problem_user")
        wrong = [n for n in good if good[n] != bad.get(n)]
        s1 = shot(d, "Lab-02", "BUG_001")
        normal = login(d, "standard_user", PWD)[2]
        slow = login(d, "performance_glitch_user", PWD)[2]
        s2 = shot(d, "Lab-02", "BUG_002")
    finally:
        d.quit()
    head = ["Field", "Entry"]
    def report(i, summary, steps, expected, actual, severity, priority):
        return f"<h2>{i}</h2>" + table(head, [("Summary", summary), ("Steps to reproduce", steps),
            ("Expected", expected), ("Actual", actual), ("Severity", severity), ("Priority", priority),
            ("Status", "New" if i else "")])
    body = ""
    if wrong:
        body += report("BUG_001", "Product images are wrong for problem_user",
                       "Log in as problem_user and compare images with standard_user",
                       "Same image for each product", f"{len(wrong)} of {len(good)} images differ: {', '.join(wrong)}",
                       "Medium", "High") + img(s1)
    else:
        body += "<p>BUG_001 was not reproduced in this run.</p>" + img(s1)
    times = f"standard_user {normal:.2f} s, performance_glitch_user {slow:.2f} s"
    if slow - normal > 2:
        body += report("BUG_002", "Login is slow for performance_glitch_user",
                       "Log in with both users and time each login", "Similar login time",
                       times, "Medium", "Medium") + img(s2)
    else:
        body += f"<p>BUG_002 was not reproduced: {times}</p>" + img(s2)
    body += ("<h2>Defect life cycle of BUG_001 (first fix fails)</h2><p>New, Assigned, Open, Fixed, Retest, "
             "Reopened, Assigned, Open, Fixed, Retest, Closed</p>")
    save_pdf("Lab-02", "Lab 02: Defect Life Cycle and Bug Reporting", body)

if __name__ == "__main__":
    lab01()
    lab02()
