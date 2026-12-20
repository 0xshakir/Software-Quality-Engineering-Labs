# Software-Quality-Engineering-Labs

**Course Name:** Software Quality Engineering
**Student Name:** Shakir Ahmed
**Registration Number:** CSC-23F-098
**Semester and Section:** < CS7B (BSCS)>
**Lab Instructor:** Hassan Raza (GitHub: [Hassan-Raza0](https://github.com/Hassan-Raza0))

## About this repository
All Software Quality Engineering lab work (Selenium WebDriver test automation in Python) is kept in this single repository. Each lab has a `Tasks/` folder (one sub-folder per task) and an `Output/` folder (`screenshots/` and `results/`).

## Completed labs
| Lab | Topic | Tasks |
|-----|-------|-------|
| Lab-01 | Launch Browser & Navigate URLs | 4 (three-site navigation, browser history, refresh check, complete navigation test) |
| Lab-02 | Locating elements | add your tasks |
| Lab-03 | Interacting with Form Elements | 4 (registration form, checkbox, radio, dropdown) |
| Lab-04 | Handling Alerts & Pop-ups | 3 (all dialogs, confirm result, prompt) |
| Lab-05 | Waiting Mechanisms (Basic) | 2 (explicit waits, implicit vs explicit timing) |
| Lab-06 | Taking Screenshots | 3 (three sites, header element, failure screenshot) |
| Lab-07 | Form Validation (manual Tasks 19-21) | 3 (required fields, phone letters, password mismatch) |

## How to run
```
pip install -r requirements.txt
python run_all.py          # runs all tasks, saves terminal output to Lab-XX/Output/results
```
Or run a single script, e.g. `cd Lab-04/Tasks/Task-01 && python task_01_all_three_dialogs.py`. Screenshots are written to the matching `Lab-XX/Output/screenshots` folder. Requires Python 3, Google Chrome and Selenium 4.6+ (Selenium Manager downloads the driver automatically).

## Notes
- Lab 07 Task-01/02/03 correspond to manual tasks 19/20/21. DemoQA has no password fields, so Task 21 uses the local page `registration.html`.
- Lab 03 Task-04 uses the-internet.herokuapp.com because DemoQA's dropdowns are not standard `<select>` elements.
- Lab 06 Task-03 contains one deliberately failing test to produce the timestamped failure screenshot.
- Lab 01 code and screenshots are from my original submission (the report is in `Lab-01/Output/results`).
- Lab 05 Task-02: compare the printed implicit/explicit timings in `Output/results`.
