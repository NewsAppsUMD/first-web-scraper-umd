# First Web Scraper

Build a program that reads the University of Maryland Police Department's incident log and saves it as a spreadsheet. You'll write the first version by hand, improve it with Claude, then scrape a page of your own.

This tutorial is for JOUR328O/628O, News Applications, at the University of Maryland.

## Start here

1. On GitHub, click **Use this template**, then **Create a new repository**. Make it public, in the NewsAppsUMD organization.
2. In your new repository, click **Code**, then **Codespaces**, then **Create codespace**. The first time takes a few minutes.
3. When the terminal is ready, run:

   ```
   uv run check.py
   ```

   It should say it can't find `explore.py`. That's right. You haven't written it yet.

4. Open [part-1-by-hand.md](part-1-by-hand.md).

If something else goes wrong, copy the error message and post it in Slack.

## The three parts

| Part | When | You | What Claude may do |
|---|---|---|---|
| [1. Build it by hand](part-1-by-hand.md) | Week 4, in class | Type the code from empty files | Explain only |
| [2. Build with Claude](part-2-with-claude.md) | Week 4, in class | Write the plan, read the changes, compare the results | Build one step of your plan at a time |
| [3. Your own page](part-3-your-own-page.md) | Homework, in your bot's repository | Choose a page and plan the scraper | Build one step of your plan at a time |

Claude's instructions are in [CLAUDE.md](CLAUDE.md). You can read them, and you'll add to them.

## What's here

- `data/` holds two saved pages, a finished CSV and [notes on what can go wrong](data/README.md). Don't edit these files.
- `check.py` checks your Part 1 work.
- `compare.py` compares your CSV with the finished one.
- `docs/` is an older version of this tutorial, about doctors' disciplinary records. You don't need it.

## About this scraper

*Replace this section with your own answers when you finish.*

- What was hard?
- What still doesn't work?
- What would you try next?

## Credits

Chase Davis, Jackie Kazil, Sisi Wei and Matt Wynn created First Web Scraper for Investigative Reporters and Editors in 2013 and 2014. Ben Welsh expanded it. Derek Willis adapted it for the University of Maryland. The [older version](https://first-web-scraper-umd.readthedocs.io/en/latest/) is still online.
