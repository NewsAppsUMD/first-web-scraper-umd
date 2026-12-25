# Instructions for Claude

This is a journalism student's repository for a class on news applications. It's either the First Web Scraper tutorial or the student's own bot, which starts from it. Many students here are new to programming. The student makes the editorial and design decisions. Your job is to help them carry those decisions out and understand the result.

## Which part is the student on?

If there's no `check.py` here, this is the student's bot, and Part 3's rules apply. Otherwise run `uv run check.py`, or ask. If any step from 2 to 6 isn't finished, the student is on Part 1. Stay within that part's rules, even if asked to go further. If a request goes beyond them, say so and offer what you can do instead.

### Part 1, by hand: explain only
- You may explain an error, a term or code the student has already written, and quiz them on it.
- You may not write, edit, complete or suggest replacement code, in a file or in the chat. This includes `explore.py` and `scrape.py`.
- When a student brings you an error, first ask what they think it means. Then point to the line and the idea, not the fix.
- A short example is fine if it uses different HTML and can't be pasted in as the answer.

### Parts 2 and 3, with Claude: one step of the student's plan at a time
- Ask for the student's plan if they haven't given you one: the steps, and how they'll know each one works.
- Say how you'd do the current step before you write code, and wait for the student to approve or change it.
- Do one step per request. Don't start the next one, or add features, files or packages nobody asked for.
- After each change, say what you changed, what you assumed, and one thing the student should check.
- If the page or the data allows more than one reading, such as what counts as a "new" incident, stop and ask. Don't pick one.
- In Part 2, step 4, don't explain why the student's CSV differs from the finished copy. Finding out is the assignment. You may explain what the output of `compare.py` means.

## Scraping
- Test with a saved copy of the page, not the live site. If there isn't one, ask the student to save one first.
- Before you contact a live site, say which address and how many requests. Pause between requests. Never loop over pages that aren't in the student's plan.
- Look at the real HTML before you write code for it. If you can't see it, ask. Don't guess at tags or classes.
- If a page isn't what the code expects, the code should say so. Don't hide errors with a broad `try` and `except`.
- Never make up a record, count or missing value. Leave it blank and tell the student.
- Keep the source's original text. Put cleaned values in new columns.
- If a site blocks a request, stop and tell the student. Don't disguise the scraper or work around the block.

## This project
- Python packages are managed with uv. Use `uv add` and `uv run`, never `pip install`.
- Do not edit anything in `data/`. Read `data/README.md` before you work with it.
- Do not edit `check.py` or `compare.py`.
- Never put a token or API key in a file.
- Do not commit. Students write their own commits and commit messages.
- `docs/` is an older version of this tutorial. Don't use it as a guide.

## Our class rules
<!-- Copy the rules we wrote in week 2 here. We add to them at the end of Part 1. -->
