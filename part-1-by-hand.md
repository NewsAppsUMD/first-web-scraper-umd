# Part 1: Build it by hand

The campus police post every incident on a web page. You can read it, but you can't sort it, count it or get an alert from it. By the end of this part, you'll have a scraper: a program that reads the page and saves it as a CSV.

The code gets less complete as you go. Early steps show you everything. Later ones describe what to write and leave the typing to you.

## What Claude may do

**Explain only.** Claude may explain an error, a term or code you've written. It may not write, edit or complete code for you. Start it in a second terminal, in plan mode:

```
claude --permission-mode plan
```

## How each step works

1. **Predict.** Before you run anything, write down what you think will happen.
2. **Type it.** Don't paste. Your typos are how you'll learn to read errors.
3. **Run it.** Was your prediction right?
4. **Break it.** Make the change described and see what happens. Then undo it.
5. **Explain it.** Answer the question in your journal, in your own words.

**When you get an error,** read the last line first, then find the line number above it. Write down what you think went wrong. *Then* ask Claude, like this:

> I got this error: [paste it]. I think it means [your guess]. Am I right? Don't give me the fix.

**To check your work** at any point:

```
uv run check.py
```

**When a step works, save it:**

```
git add .
git commit -m "Say what changed, in your own words"
git push
```

---

## Step 1: Look before you code

No Python yet. Open the [log for November 2026](https://umpd.umd.edu/statistics-reports/daily-crime-and-incident-logs/2026/11) in your browser.

1. Pick one incident. Write down everything the page tells you about it.
2. Right-click its case number and choose **Inspect**. Your browser shows the HTML behind it, with that spot highlighted.
3. Move your mouse up and down the HTML. Watch which part of the page lights up.

These are the tags to look for:

| Tag | What it holds |
|---|---|
| `<table>` | The whole table |
| `<tr>` | One row |
| `<th>` | One heading cell |
| `<td>` | One data cell |

**In your journal,** sketch the HTML for your incident. How many `<tr>` tags does it use? How many `<td>` tags are in each one? Where is the location?

Now look at the web address. How would you get October? How would you get March 2024?

---

## Step 2: Read the page

The live page can change while you work, so start with a saved copy of the same page. It's in `data/pages/`.

Create a file called `explore.py` in the main folder and type this:

```python
from bs4 import BeautifulSoup

with open("data/pages/2026-11.html", encoding="utf-8") as file:
    html = file.read()

soup = BeautifulSoup(html, "html.parser")
table = soup.find("table")
rows = table.find_all("tr")

print(len(rows))
```

- **BeautifulSoup** is a tool for finding things in HTML.
- `html` is one long string. `soup` is the same page, but searchable.
- `find` gives you the first match. `find_all` gives you every match, in a list.

**Predict:** The page lists 204 incidents. What number will this print?

**Run it:**

```
uv run explore.py
```

**Break it:** Change `"table"` to `"tabel"` and run it again. The error mentions `NoneType`. Which line caused the problem, and which line does Python blame?

**Explain it:** Why is the number of rows so much bigger than the number of incidents? Use your sketch.

---

## Step 3: Rows and cells

This gets the text out of one cell, without the tags or the spaces around it:

```python
cell.text.strip()
```

This prints a list of the cells in just one row. Add it to the bottom of `explore.py`:

```python
cells = []
for cell in rows[1].find_all("td"):
    cells.append(cell.text.strip())
print(cells)
```

**Run it.** Then try `rows[0]` and `rows[2]`. What's different about each one?

**Now do it for every row.** Put that code inside a second loop, `for row in rows:`. You'll have to change one thing and indent the rest. Think about where `cells = []` goes. It should print one list for each row.

**Break it:** Change `"td"` to `"th"`. What do you get, and why?

**Explain it:** What would happen if `cells = []` were above both loops? Predict, then try it.

---

## Step 4: One incident, two rows

Your output has a pattern:

```
['2026-00289195', '11/01/2026 01:12:00', '11/01/2026 - 01:12', 'Injured/Sick Person', 'CBE']
['4500 block of Knox Rd']
```

That's **one incident**. If you saved it this way, half your spreadsheet would be locations that don't belong to anything. You need to put the two rows back together.

**On paper first.** You're going down the table one row at a time. How can you tell which kind of row you're on? What do you have to remember until the next one? Write the steps in plain English.

Create a new file called `scrape.py`. Here's the outline:

```python
from bs4 import BeautifulSoup


def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table")
    incidents = []
    for row in table.find_all("tr"):
        # 1. Get this row's cells, the way you did in step 3.
        # 2. If there are five cells, start a new dictionary called incident.
        # 3. If there's one cell, add it to incident as the location.
        #    Now the incident is complete, so add it to incidents.
    return incidents


with open("data/pages/2026-11.html", encoding="utf-8") as file:
    html = file.read()

incidents = parse(html)
print(len(incidents))
print(incidents[0])
```

Replace the comments with your own code. Each incident should be a dictionary with these six keys, spelled exactly this way:

`case_number`, `occurred`, `reported`, `type`, `disposition`, `location`

To make a dictionary: `{"case_number": cells[0], "occurred": cells[1]}`, and so on. To add to one later: `incident["location"] = cells[0]`.

**Run it.** You should have 204 incidents. Pick two and compare them with the page.

**Break it, loudly:** Change `table.find_all("tr")` to `table.find_all("tr")[2:]`, which skips the first two rows. What does the error say is missing?

**Break it, quietly:** Now change it to `table.find_all("tr")[:-1]`, which skips the last row. No error this time. How many incidents do you have? Would you have noticed?

**Explain it:** Why does `incidents.append(incident)` go with the second kind of row and not the first?

---

## Step 5: Save a CSV

Add `import csv` to the top of `scrape.py`. Below your imports, list the columns:

```python
COLUMNS = ["case_number", "occurred", "reported", "type", "disposition", "location"]
```

Below `parse`, add a function that saves:

```python
def save(incidents):
    with open("incidents.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(incidents)
```

You've used `csv.DictReader` to turn a CSV into dictionaries. `DictWriter` does the reverse.

At the bottom of the file, call `save` and give it your incidents.

**Run it.** Open `incidents.csv` and look at the first and last rows.

**Break it:** Change `"w"` to `"a"` and run the scraper twice. How many rows are there now? What do `w` and `a` stand for?

**Explain it:** You're going to run a scraper like this every day. What would go wrong if you'd used `"a"`? Is there anything `"w"` could lose?

---

## Step 6: Go live

Your scraper works on a page that never changes. Now point it at the real one.

Add `import requests` to the top of the file, and these below it:

```python
BASE = "https://umpd.umd.edu/statistics-reports/daily-crime-and-incident-logs/"
HEADERS = {"User-Agent": "JOUR328O student scraper"}
```

The **User-Agent** tells the website who's asking. Being honest about it is good manners, and gives the site's owner a way to understand what you're doing.

Now write a function called `fetch`:

```python
def fetch(month):
    response = requests.get(BASE + month, headers=HEADERS, timeout=30)
    # Stop with an error if the site says something went wrong.
    # Return the page's HTML.
```

- `response.raise_for_status()` stops the program if the site sends back an error code, such as 404.
- `response.text` is the page's HTML.

At the bottom of the file, replace the lines that open the saved page. Use `fetch("2026/11")` instead.

**Run it** once. Does the number of incidents match the saved copy? If it doesn't, that isn't always a mistake. You'll look into it in Part 2.

**Break it:** The log has no page for December 2030. Ask for `"2030/12"`. You'd expect a 404. What do you get, and where does your program stop? Then try `""`, the log's main page.

**Explain it:** The website said everything was fine, and it wasn't. If this scraper ran every night while you slept, how would you find out?

Put `"2026/11"` back and run `uv run check.py`. You should see OK for steps 2 to 6. The checker uses the saved pages, so it won't bother the website.

---

## Add to our class rules

Copy the class's rules from week 2 into "Our class rules" in [CLAUDE.md](CLAUDE.md). Then, as a class, add one or two for scraping. For example:

- How often may Claude contact a website while it's testing?
- What should it do when a page doesn't look the way it expected?

Two of today's mistakes gave no error message. Would your rules have caught them?

## In your journal, laptops closed

- Draw how one incident gets from the web page to a row in your CSV.
- Write the loop from step 4 from memory. Then check it.
- What does this page assume about its readers? Who can't use it as it is?

Next: [Part 2, with Claude](part-2-with-claude.md).
