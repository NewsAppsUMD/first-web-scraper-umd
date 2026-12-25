# Part 2: Build with Claude

You have a scraper that you can explain. Now you'll make it do more, with Claude writing much of the code. Your job changes: you write the plan, read what comes back and prove it's right.

Finish [Part 1](part-1-by-hand.md) first. If `uv run check.py` doesn't say OK for steps 2 to 6, Claude will hold you to the Part 1 rules.

## What Claude may do

**One step of your plan at a time.** Claude may write code for one step per request, after you've approved how. It may not add steps, decide what the data means or explain your differences for you.

## The routine

Do this for every step.

1. **Spec.** Write down what you want and how you'll know it works. Do this before you open Claude.
2. **Plan.** Ask Claude how it would do this one step. Change or turn down at least one thing, or write down why you didn't need to.
3. **One change.** Approve it.
4. **Read the diff.** Run `git diff`. Lines with `+` are new and lines with `-` are gone. For each block, say what it does. If you can't, ask Claude to explain it until you can.
5. **Check.** Run the scraper. Test the result yourself, then run `uv run check.py` to make sure Part 1 still works.
6. **Commit.** Write the message yourself, and say what Claude did.

If a change goes wrong and you haven't committed it, `git restore .` takes your files back to your last commit. **It erases every change since then,** so run `git status` first.

**Go easy on the website.** While you're testing, use the saved pages in `data/pages/`. Go live when you think it works.

### Keep a log

Copy this into your README and add a line for each step:

| What I asked for | What I changed or rejected | How I checked it | What Claude got wrong |
|---|---|---|---|
| | | | |

---

## Step 1: Two months

**What this teaches:** A scraper that works once has to work again on the next page.

You want October and November 2026 in one CSV. Before you open Claude, decide:

- Where in the code should the list of months go, so it's easy to change?
- How long should the scraper wait between pages?
- What should it print, so you can tell that each month worked?

**Check:** The saved copies have 235 incidents in October and 204 in November. What should your total be? If the live total is different, which month is it, and by how many?

---

## Step 2: Fail loudly

**What this teaches:** The worst scraper isn't the one that crashes. It's the one that saves the wrong thing and says nothing.

In Part 1, you asked for a month that doesn't exist. The site said everything was fine, and your scraper stopped with a confusing error.

**Before you open Claude,** decide what should happen when:

- the page has no table
- a row has some number of cells other than five or one
- a month has a table, but no incidents in it

For each one, should the scraper stop, skip it or warn you and keep going? Should it still save the CSV? Claude will have an opinion. Have yours first.

**Check:** Ask for `"2030/12"` along with a real month. Does the message tell you what went wrong, in words a tired person could follow? Is your old `incidents.csv` still there?

**Watch for:** Claude may wrap your code in `try` and `except` so that it never crashes. What happens to the error then?

---

## Step 3: Clean it, and keep the original

**What this teaches:** Cleaning is a decision, so leave a way to check it.

The two date columns don't match: `11/01/2026 01:12:00` and `11/01/2026 - 01:12`. Neither one sorts correctly as text.

Write down the format you want both to have. Ask for **new** columns with the clean dates, and keep `occurred` and `reported` exactly as the police wrote them.

**Check:** Sort by your new `reported` column. Are the first and last incidents the ones you expected? Then find the incidents with an `occurred` date in 2025. How many are there? Did cleaning cause that, or was it already there?

**Watch for:** Claude may offer to fix those years. Read [the data notes](data/README.md) before you say yes.

---

## Step 4: Compare with the finished copy

**What this teaches:** Two correct scrapers can get different answers.

**Claude stays out of this one.** Run your scraper on the live site, then:

```
uv run compare.py
```

It compares your CSV with one we made from pages saved on Dec. 25, 2026. For each difference, look at the live page and fill in a row:

| Case number | Finished copy | Mine | What the live page says | My mistake, or a change? |
|---|---|---|---|---|
| | | | | |

**If it's your mistake,** fix it. **If the police changed it,** neither copy is wrong. Pick one of those changes and answer:

- What did the old version lead a reader to believe?
- If a bot had already posted the old version, what should it do now?

You'll need that answer next week.

---

## Step 5: What counts as new?

**What this teaches:** An alert is only as good as its definition of "new."

A bot that posts new incidents has to know which ones it's already seen. The case number looks like a good way to tell.

**Before you open Claude,** find out for yourself:

1. Does any case number appear twice in your 439 or so incidents?
2. Four incidents on the October page were reported on Nov. 1. Find them. What time were they reported?

Now imagine two bots that run once a day:

- **Bot A** reads only the current month's page. It's Nov. 1. Which incidents would it never see?
- **Bot B** remembers the latest report date it's seen, and posts anything after that. Read about late incidents in [the data notes](data/README.md). What would it miss?

Write a rule for "new" in two or three sentences. Then show it to Claude and ask only this:

> Here's my rule for deciding which incidents are new. Don't write code. Give me three cases where it would post something twice, or miss something.

**Check:** Are its three cases real? Find an example of each in the data, or explain why it can't happen.

---

## In your journal, laptops closed

- Describe one thing Claude got wrong, and how you found it.
- Which step was hardest to write a spec for? Why?
- What would have to change on the police website to break your scraper? Would you know?

## Finish your README

Replace the last section of [README.md](README.md) with your answers: what was hard, what still doesn't work and what you'd try next.

Next: [Part 3, your own page](part-3-your-own-page.md).
