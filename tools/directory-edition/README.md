# Unpaid Intern

A free second brain for work. Hand it your meeting transcripts, docs, tickets, and email, and it hands back your morning briefing, prep for your next meeting, a status update ready to paste, and every follow-up with an owner and a date. It all lives in plain files you own. It does the legwork. You make the calls.

This is the **Claude plugin directory edition**: the same intern, written entirely as instructions, with nothing to run. The full edition, with its helper programs, its automatic ask-first check, and versions for **Codex** and **ChatGPT**, is on GitHub: https://github.com/kevinmmiddleton/unpaid-intern

## Try it

Say "set me up" first. Setup builds your `Second Brain` folder, asks what's on your plate, and gets you a first win before it asks you to connect anything. Then:

- **`/briefing`** starts your day: what needs you, what you're waiting on, and what can wait.
- **`/prep` for my 2:00 pricing review** pulls the last decision, the open question, and what's owed in both directions.
- **`/debrief`**, with the meeting transcript pasted in, files the decisions and turns the follow-ups into lines with owners and dates.

More: `/who` for a name you don't know, `/capture` anytime, `/explain` for new jargon, `/project-status` before your one-on-one, and `/close` at the end of the day. Drop anything in the `1-Inbox` folder and say "file my inbox."

## Where it works

**Cowork**, **Claude Code**, **claude.ai**, and the **Claude** app. On claude.ai, skills need code execution turned on. Chats there don't keep files between sessions, so at the end of each one your intern packs your folder into a zip for you to save and bring back next time.

## How this edition differs from the full one

| | Full edition (GitHub) | This edition |
|---|---|---|
| Dates, due lists, status tables, checks | Small helper programs do the math, tested by about 300 automatic checks | Claude does them by hand, showing its work, and says so once per session |
| Asking before it sends, shares, or deletes | A rule, plus an automatic check in Claude Code that stops matching connector tools for your yes | The same rule, with no automatic check behind it. Set your connectors to ask first too; setup walks you through it |
| Connector network test | An optional check that your network can reach a connector | Not included; the error decoder still explains what an error means and who can fix it |
| `/learn` 101 lessons | An interactive page with a quiz | A Markdown page with the quiz answers at the end |
| Listed connectors | **Gmail**, **Google Calendar**, **Slack**, **Atlassian**, **Notion** | **Slack**, **Atlassian**, **Notion**. Connect **Gmail** and **Google Calendar** from Claude's own connector directory |
| Codex and ChatGPT | Yes | No |

## Where does my data go?

Your notes are Markdown files in a folder you pick, and Claude reads them the way it reads anything else you share with it. There's no Unpaid Intern server, and this edition contains no code at all: just instructions, templates, an icon, and a list of three connectors.

Connectors sign in as you and see only what you can already see. Nothing reaches **Slack** (mcp.slack.com), **Atlassian** (mcp.atlassian.com), or **Notion** (mcp.notion.com) until you sign in, and setup asks which tools you use before connecting any. Before anything sends, shares, changes, or deletes outside your folder, your intern asks you first, and it never sends without your yes on the exact message.

Full privacy policy: https://middleton.io/unpaid-intern/privacy.html

## Help

Something broken or confusing? Open an issue: https://github.com/kevinmmiddleton/unpaid-intern/issues

Made by Kevin Middleton. Free and open source under the MIT license.
