# Part 3: Your own page

This is homework, and it's the start of your bot. You'll scrape one page that you care about into a CSV.

**The code goes in your bot's repository, not this one.** Copy [CLAUDE.md](CLAUDE.md) there first, so Claude follows the same rules.

## 1. Choose a page

Pick a page that's worth checking every day. Write down:

- the page's address
- what changes on it, and about how often
- what a change would tell a reporter

If you can't answer the third one, choose another page.

## 2. Is the data really in the page?

What you see in your browser isn't always in the HTML that a scraper gets. Some pages arrive almost empty, then use **JavaScript** to load the data.

### See it happen

Open this page of [Montgomery County restaurant inspections](https://data.montgomerycountymd.gov/Health-and-Human-Services/HHS-Food-Inspection-Data-from-July-2024-and-onward/dkrp-gr48/data_preview). Wait for the table, and pick an address from it.

Now right-click the page and choose **View Page Source**. Search the source for that address. It isn't there.

Here's what your scraper would see:

```python
import requests
from bs4 import BeautifulSoup

url = "https://data.montgomerycountymd.gov/Health-and-Human-Services/HHS-Food-Inspection-Data-from-July-2024-and-onward/dkrp-gr48/data_preview"
response = requests.get(url, headers={"User-Agent": "JOUR328O student scraper"}, timeout=30)
soup = BeautifulSoup(response.text, "html.parser")

print(response.status_code)
print(len(response.text))
print(soup.find("table"))
```

**Inspect** and **View Page Source** show different things. Inspect shows the page after JavaScript has run. View Page Source shows what was sent. Your scraper gets what was sent.

### Find where it comes from

1. Right-click the page, choose **Inspect**, then click the **Network** tab.
2. Click **Fetch/XHR**, then reload the page.
3. Look for a request called `query.json`. Click it, then **Response**. There are your rows.

The page gets its data from another address, and often you can too. This county publishes a simple one, called an **API**. Open it in your browser:

`https://data.montgomerycountymd.gov/resource/dkrp-gr48.json?$limit=5`

There's no HTML to pick apart. But easier to get doesn't mean ready to use. On Dec. 25, 2026, this dataset had 4.1 million rows and only 15,111 different inspections. The same ones had been added again and again, some of them 772 times. What would a bot do with that?

### Test your page

Pick something you can see on your page, such as a name or a date. Search for it in the page source.

- **It's there:** go on to step 3.
- **It isn't:** look in the Network tab for a request that has it. If you find one, use that address. If you don't, ask in Slack or choose another page.

## 3. May you, and should you?

- Read the site's terms, and its `/robots.txt` page if it has one. Do they say anything about automated requests?
- How often does the page change? There's no reason to check more often than that.
- Does it name people who aren't public figures? What could happen to them if your scraper made a mistake, or if your bot kept an old version?

Write a sentence or two about each in your README.

## 4. Write the plan before you open Claude

Save a copy of the page first, the way we did in `data/pages/`, so you can test without contacting the site. Then write your steps in plain English. Yours will be different, but they might start like this:

1. Read the saved page and find the part with the data.
2. Get one record. Print it.
3. Get every record. Count them, and compare that with the page.

Finish the list. Include what should happen when the page isn't what you expected.

Your page probably isn't as tidy as the police log. Look for:

- records with a missing piece
- links that start with `/` instead of `https://`
- more than one page of results
- the same thing written different ways

## 5. Build it, one step at a time

Use the [routine from Part 2](part-2-with-claude.md#the-routine): spec, plan, one change, read the diff, check, commit.

**Check:** Pick five records from different parts of the page, including the first and the last. Compare every value with what you see in your browser.

## 6. Turn it in

Push these to your bot's repository:

- your scraper
- the CSV it made
- a README with your plan, your answers from step 3, what was hard, what still doesn't work and what you'd try next

Next week, this data starts sending alerts.
