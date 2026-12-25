"""Checks your work on Part 1, one step at a time.

Run it with:  uv run check.py

It stops at the first step that isn't finished. It tells you what it
expected, not how to fix it.

It never contacts the police website. It runs a copy of your code in a
temporary folder and hands it the saved pages, so your own incidents.csv
isn't touched.
"""
import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
from functools import cache
from pathlib import Path

HERE = Path(__file__).parent
FIELDS = ["case_number", "occurred", "reported", "type", "disposition", "location"]
PAGES = {"2026-10": 235, "2026-11": 204}
TABLE_ROWS = 409
FIRST = ["2026-00289195", "11/01/2026 01:12:00", "11/01/2026 - 01:12", "Injured/Sick Person", "CBE", "4500 block of Knox Rd"]
OLD_CSV = "left over from last time\n"
LAST = ["2026-00316606", "11/30/2026 23:36:00", "11/30/2026 - 23:36", "Dept Property Damage/Loss", "CBE", "7500 block of Baltimore Ave"]


class NotYet(Exception):
    """This step isn't finished."""


def expect(ok, message):
    if not ok:
        raise NotYet(message)


# This runs in the temporary folder, in its own Python. It stands in for the
# website, runs scrape.py, then tries the student's parse() on the saved pages.
HELPER = r'''
import json, re, socket, sys, time, traceback
from pathlib import Path
import requests

report = {"requests": [], "error": None, "has_parse": False, "parsed": {}}

def no_network(*args, **kwargs):
    raise OSError("check.py doesn't allow connections to the internet.")

def saved_page(self, method, url, **kwargs):
    headers = kwargs.get("headers") or self.headers
    agent = {k.lower(): v for k, v in dict(headers).items()}.get("user-agent", "")
    report["requests"].append({"url": url, "agent": agent})
    found = re.search(r"/daily-crime-and-incident-logs/(\d{4})/(\d{2})/?$", url)
    page = Path("data/pages") / (f"{found[1]}-{found[2]}.html" if found else "none")
    response = requests.Response()
    response.status_code = 200
    response.url = url
    response.encoding = "utf-8"
    response._content = page.read_bytes() if page.exists() else b"<html><body>No log here.</body></html>"
    return response

def explain(error):
    trace = error.__traceback__
    while trace and trace.tb_frame.f_code.co_filename != "scrape.py":
        trace = trace.tb_next
    return "".join(traceback.format_exception(type(error), error, trace)).strip()

socket.socket.connect = no_network
requests.Session.request = saved_page
time.sleep = lambda seconds: None
sys.path.insert(0, ".")

names = {"__name__": "__main__", "__file__": "scrape.py"}
try:
    exec(compile(Path("scrape.py").read_text(encoding="utf-8"), "scrape.py", "exec"), names)
except (Exception, SystemExit) as error:
    report["error"] = explain(error)

if callable(names.get("parse")):
    report["has_parse"] = True
    for page in sorted(Path("data/pages").glob("*.html")):
        try:
            result = names["parse"](page.read_text(encoding="utf-8"))
            report["parsed"][page.stem] = {"type": type(result).__name__, "result": json.loads(json.dumps(result, default=str))}
        except (Exception, SystemExit) as error:
            report["parsed"][page.stem] = {"error": explain(error)}

Path("report.json").write_text(json.dumps(report), encoding="utf-8")
'''


def need_file(name):
    path = HERE / name
    expect(path.exists() and path.read_text(encoding="utf-8").strip(), f"I can't find {name}, or it's empty.")
    return path


def run(command, folder):
    try:
        return subprocess.run(command, cwd=folder, capture_output=True, text=True, encoding="utf-8", timeout=20)
    except subprocess.TimeoutExpired:
        raise NotYet("Your code was still running after 20 seconds, so I stopped it. Is there a loop that never ends?")


@cache
def explore_output():
    need_file("explore.py")
    result = run([sys.executable, "explore.py"], HERE)
    expect(result.returncode == 0, "explore.py stopped with an error:\n\n" + result.stderr.strip())
    return result.stdout


@cache
def scraper():
    """Runs scrape.py in a temporary folder. Returns what happened and any CSV it saved."""
    need_file("scrape.py")
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        shutil.copytree(HERE / "data", folder / "data")
        for script in HERE.glob("*.py"):
            shutil.copy(script, folder)
        (folder / "_helper.py").write_text(HELPER, encoding="utf-8")
        saved = folder / "incidents.csv"
        saved.write_text(OLD_CSV, encoding="utf-8")  # A good scraper replaces this.
        result = run([sys.executable, "_helper.py"], folder)
        expect((folder / "report.json").exists(), "scrape.py couldn't finish:\n\n" + result.stderr.strip())
        report = json.loads((folder / "report.json").read_text(encoding="utf-8"))
        text = saved.read_bytes().decode("utf-8", errors="replace") if saved.exists() else OLD_CSV
        report["csv"] = None if text == OLD_CSV else text
        return report


def scraper_ran():
    report = scraper()
    expect(report["error"] is None, f"scrape.py stopped with an error:\n\n{report['error']}")
    return report


def step_2():
    expect(re.search(rf"\b{TABLE_ROWS}\b", explore_output()), f"explore.py should print the number of table rows, {TABLE_ROWS}.")


def step_3():
    output = explore_output()
    expect(FIRST[0] in output, f"explore.py should print the cells in each row. I can't find the first case number, {FIRST[0]}.")
    line = next(line for line in output.splitlines() if FIRST[0] in line)
    expect(
        line.strip().startswith("[") and all(f"'{value}'" in line for value in FIRST[:5]),
        "Each row should print as one list of clean text, with no tags or extra spaces. The first row of data looks like this:\n\n" + line.strip(),
    )
    expect(f"['{FIRST[5]}']" in output, "The row after it should print as a list with one item, the location.")


def step_4():
    report = scraper()
    expect(report["has_parse"], "scrape.py has no function called parse." + (f" It also stopped with an error:\n\n{report['error']}" if report["error"] else ""))
    for page, count in sorted(PAGES.items(), reverse=True):
        answer = report["parsed"][page]
        expect("error" not in answer, f"parse() stopped with an error on the page for {page}:\n\n{answer.get('error')}")
        expect(answer["type"] == "list", f"parse() should return a list. It returned: {answer['type']}.")
        found = answer["result"]
        expect(len(found) == count, f"parse() should return {count} incidents for {page}. It returned {len(found)}.")
        expect(all(isinstance(item, dict) for item in found), "Each incident should be a dictionary.")
        for number, item in enumerate(found, start=1):
            missing = [field for field in FIELDS if field not in item]
            expect(not missing, f"Every incident needs these keys: {', '.join(FIELDS)}. Number {number} for {page} is missing: {', '.join(missing)}.")
    november = report["parsed"]["2026-11"]["result"]
    for name, item, right in (("first", november[0], FIRST), ("last", november[-1], LAST)):
        for field, value in zip(FIELDS, right):
            expect(item[field] == value, f"The {name} November incident's {field} should be {value!r}. Yours is {item[field]!r}.")


def step_5():
    text = scraper_ran()["csv"]
    expect(text is not None, "scrape.py ran, but it didn't save a file called incidents.csv.")
    expect(not text.startswith(OLD_CSV), "There was already an incidents.csv, and scrape.py added to the end of it instead of replacing it.")
    lines = text.splitlines()
    expect(lines, "incidents.csv is empty.")
    headings = next(csv.reader(lines[:1]))
    missing = [field for field in FIELDS if field not in headings]
    expect(not missing, f"The top row of incidents.csv should be headings. I can't find: {', '.join(missing)}.")
    rows = list(csv.DictReader(lines))
    allowed = {PAGES["2026-11"], sum(PAGES.values())}  # The second number is for Part 2.
    expect(len(rows) in allowed, f"incidents.csv should have {PAGES['2026-11']} rows plus the headings. Yours has {len(rows)}.")
    expect(all(row["location"] for row in rows), "Some rows in incidents.csv have no location.")


def step_6():
    asked = scraper_ran()["requests"]
    expect(asked, "scrape.py still reads the saved page. It should ask the website for the page.")
    expect(any(re.search(r"/2026/11/?$", request["url"]) for request in asked), f"scrape.py should ask for November 2026. It asked for {asked[0]['url']}")
    expect(
        all(request["agent"] and not request["agent"].startswith("python-requests") for request in asked),
        "scrape.py should say who it is, with a User-Agent header.",
    )


STEPS = [
    (2, step_2, "Read the page"),
    (3, step_3, "Rows and cells"),
    (4, step_4, "One incident, two rows"),
    (5, step_5, "Save a CSV"),
    (6, step_6, "Go live"),
]


def main():
    print("Step 1 is in your journal, so there's nothing for me to check.\n")
    for number, step, name in STEPS:
        try:
            step()
        except NotYet as message:
            print(f"NOT YET  Step {number}: {name}\n\n{message}")
            return 1
        except Exception:
            print(f"NOT YET  Step {number}: {name}\n\nI couldn't check this step:\n")
            print(traceback.format_exc())
            return 1
        print(f"OK       Step {number}: {name}")
    print("\nPart 1 is finished.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
