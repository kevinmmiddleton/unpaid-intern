# Troubleshooting

Contents

- Setup
- Connectors and sign-in
- Briefing quality
- Records and memory
- When in doubt

Vendor details checked in October 2026. Find the symptom, try the fix, and if it still fails, say what you tried in one line and continue from files. For any connector error message, use the error decoder, `references/error-decoder.md` first; it covers more messages than this table.

## Setup

| Symptom | Likely cause | Fix |
|---|---|---|
| "No workspace found" | Working in the wrong folder | Open the `Second Brain` folder, or build it first |
| The skill doesn't load on the web | Code execution is off; on claude.ai, skills need it | Turn on code execution in Claude's settings (an Owner does this on company plans), or use the starter kit for locked-down companies in the full edition on GitHub |
| The workspace rules seem ignored | `RULES.md` is missing or was not read this session | Read `RULES.md` at the top of the workspace before the first reply; if it's gone, copy it back from `templates/RULES.md` in this skill |
| Another tool created `memory/` or `TASKS.md` in the workspace | Another plugin's start command ran in this folder. On Mac and Windows, folder names ignore capitals, so another tool's `memory/` lands inside this workspace's `Memory/` | Move the other tool's files out of `Memory/`, and use that plugin in a different folder |
| The workspace is gone in a new chat | The surface's code sandbox does not keep files (common on the web) | Rebuild from their last zip, and end every session by packing a new one ("Packing and unpacking on the web" in `references/by-hand.md`) |
| A PDF, spreadsheet, or image can't be read as text | It isn't plain text | Extract the text first and do the restricted-data read on it; if you can't, review it by hand with the person |

## Connectors and sign-in

| Symptom | Likely cause | Fix |
|---|---|---|
| "Your site admin must authorize this app" | Atlassian needs first consent from a site admin | Ask for the IT email (the IT email steps in `references/by-hand.md`) and send it to the Atlassian admin |
| "Access blocked" on Google | Workspace admin has not marked Claude as trusted | Ask for the IT email and send it to the Google Workspace admin |
| "Need admin approval" on Microsoft | Tenant-wide consent not granted yet | Ask for the IT email and send it to a Microsoft Global Admin |
| Connector appears but is greyed out, or shows Request | On Team or Enterprise, only Owners add it | Click Request, or ask the Claude Owner |
| Works in the browser but the connector cannot reach the tool | The tool sits behind a VPN or an IP allowlist; connectors run from Anthropic's cloud | Ask IT to allow the connector, or use exports and the drop folder |
| Claude Code: certificate errors ("self signed certificate in certificate chain") | The company inspects secure traffic | Ask IT how to make Claude Code trust the company certificate; the error decoder, `references/error-decoder.md`, has the wording |
| Claude Code: timeouts or `407` | A company proxy is required | Ask IT for the proxy address and how to point Claude Code at it; the error decoder, `references/error-decoder.md`, has the wording |
| Slack sign-in fails with `invalid_client` | Slack does not allow automatic app registration | Use the Slack connector the plugin lists, or Slack from Claude's connector directory |
| Claude Code: Asana or Box says it "does not support dynamic client registration" | These tools do not let apps register themselves | Connect it on claude.ai with the same Claude account; it then shows up in Claude Code's connector list |
| Claude Code: Gmail or Google Calendar shows "not configured" | They come from Claude's own connector directory | Connect them on claude.ai with the same Claude account; they then show up in Claude Code's connector list |
| The plugin lists tools the user does not use | The plugin pre-lists common connectors | Ignore them; nothing connects until the user signs in |
| A personal Microsoft account fails | The Microsoft 365 connector supports work and school accounts only | Use the work account |
| Signed in but results are empty | Wrong region, missing permission in the tool, or data hidden by policy | Check the region, check that the user can see it in the tool itself, then ask the admin |
| Worked yesterday, fails today | Expired sign-in, revoked consent, or a usage limit | Reconnect; if many users fail at once, the admin re-runs consent; check vendor usage limits |
| OneNote pages show up but cannot be read | Not supported by the connector | Export to PDF or Word and drop it |
| Gmail attachment contents missing | The connector returns attachment metadata only | Save the attachment and drop it |
| The tool keeps writing when it should not | Write tools are on | Set them to blocked or needs approval in the connector's tool settings, and update the guardrail profile |

## Briefing quality

| Symptom | Likely cause | Fix |
|---|---|---|
| Brief is too long | No word cap, or every section is filled | Set `word cap` in preferences; omit empty sections |
| Items the user already handled keep appearing | The thread was not re-checked | Open each thread once before surfacing it; replied or reacted means resolved |
| Group emails show up as "needs you" | Group aliases treated as personal asks | Only direct asks count; anyone-could-answer messages do not |
| Too many pings | No interruption budget | Set `interruption budget per day` and quiet hours; batch into the next brief |
| A quiet brief, but a connector was down | Silence looks like a quiet day | Always say once when a source was unavailable |
| Dates are off by a day | Date math done in the head, or the wrong timezone | Follow today's date and timezone in `references/by-hand.md` and the due list in `references/by-hand.md`; set `timezone` in preferences |

## Records and memory

| Symptom | Likely cause | Fix |
|---|---|---|
| Follow-ups missing from the due list | Lines do not match the format, or an HTML comment was left open | Follow the weekly check in `references/by-hand.md`; it reports both |
| Duplicate follow-ups | Captured twice from two sources | `/tidy` merges them |
| `/project-status` shows 0 / 0 for a project | Follow-ups are not tagged | Add `#project-slug` to the follow-up lines |
| A project row is flagged stale | Updated date is old | Confirm the status with the user, then update the date |
| The agent "remembers" something that is no longer true | An old note is impersonating current state | Rewrite the project's `current.md` forward; history stays in `decisions.md` |
| Workspace is getting slow to read | Too much raw material kept | Move processed drops out; keep notes short; retire unread pages |
| Restricted data found in the workspace | A raw paste or export went straight in | Follow the restricted-data read in `references/by-hand.md`; redact anything already filed; ask the user to remove the original drop |

## When in doubt

- Say what you could not do, in one line.
- Continue from files.
- Never guess to fill a gap.
- If it keeps happening, add a row to `Memory/lessons.md` with the cause and the fix.
