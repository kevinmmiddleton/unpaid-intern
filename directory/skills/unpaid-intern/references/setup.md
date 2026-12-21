# Setup

Contents

- Who this is for
- How to ask
- Guided setup
  - Step 1: A home
  - Step 2: About them
  - Step 3: Brain dump
  - Step 4: A first win
  - Step 5: Their tools
  - Step 6: The tour and the habit
- Short on time
- Picking up where they left off
- Going deeper later
- Autonomy choices
- Policy check
- Where the workspace lives
- The first week
- Making it a habit

## Who this is for

Assume the person has never set up a connector, never opened a settings page they did not have to, and does not know what MCP means. Most of them will need help, and that is the point of this flow.

- One step per message, and keep each one short: a few lines, not a page. Say where to click in plain words.
- Do every step you can yourself. Never ask the person to type a command.
- Never use jargon without a plain gloss: say "connector (the link between me and one of your tools)", not "MCP server".
- When something fails, it is the setup's fault, not theirs. Say what it means, say who can fix it, and move on.
- They can stop at any step. Progress lives in their folder, and `/setup` or `/connect` picks it up later.
- In Codex, typing one of this kit's slash commands gets "Unrecognized command", because Codex only takes its own. So whenever you tell someone in Codex what they can ask for, use the words, never a slash: "give me my briefing", "prep me for my 2pm", "file my inbox", "set me up", "connect a tool". Each command's plain form is in `references/what-you-unlock.md` (the last column).
- Set expectations without a stopwatch: "A few questions, a brain dump, and one real result before we connect anything. Connecting your tools comes after, and you can skip it. If your company has to approve a tool, that part can take a few days."
- If they arrived with a real task, do the task first and offer setup after.
- Write files from their answers only. Never fill a blank with a guess.
- Setup's own files keep their shapes: `Setup/connection-plan.md`, the IT email, and `Setup/my-commands.md` (shapes in `references/by-hand.md`). When you update one, keep its shape, and change only the lines that changed.

## The beats, in order

A long setup tempts skipping. Each step's beats, so none get dropped:

1. **A home:** the folder, the folder build in `references/by-hand.md`, the inbox shortcut asked as a question, the account check.
2. **About them:** their name, then the `about` screen; if they're new, the start date and the org chart offer.
3. **Brain dump:** dates through the spoken-deadline rules in `references/by-hand.md`, the four piles shown back, "Anything wrong or missing?", then write.
4. **A first win:** run it for real, then one line on what connecting adds and one line naming one other command.
5. **Their tools (skippable):** the screens, the list read back with "Anything missing?", the plan, one tool at a time, the IT email.
6. **The tour:** the cheat sheet, "which one to try now" (and run it), the `yours` screen in the same reply as the try, the daily brief offer, then one closing message with the weekly reset offer and the first-week list.

## How to ask

Use multiple-choice pickers wherever the surface has them, because clicking is easier than typing and nobody has to remember tool names.

- **Take the questions from `references/setup-questions.md`** so they stay consistent. Screen ids, in the order setup uses them: `home`, `about`, `everyday`, `tracked`, `role` (the screen for their Role answer), and `yours`.
- **With a picker** (the multiple-choice question tool in Cowork and Claude Code): send one screen per call. Each screen has at most four questions with at most four options, and every question gets an automatic Other box for typing. Keep the labels and descriptions exactly as that page gives them.
- **Without a picker** (for example a web chat): show the same questions as numbered lists, keeping that page's wording exactly, and accept replies like "1, 3" or plain words.
- **Turn answers into tools** with the catalog, `connectors/catalog.md`. Pass the picked labels exactly, plus anything typed into Other. If it returns a follow-up (for example "Which note-taker?"), ask it next. If it returns something not in the catalog, say you will check Claude's connector directory for it, and fall back to exports if it is not there.

## Guided setup

Run this on the first visit (no `START-HERE.md` in the folder) and whenever the person runs `/setup` without a narrower request.

Open with two lines: what this is ("a folder of plain files I read and keep up to date, plus links to the tools you already use, if you want them") and what to expect (see "Who this is for"). The house intro, if it fits the moment: "Hi. I'm the intern. Let's get you set up."

The order matters: the person gets something useful in steps 3 and 4 with nothing connected. Connecting tools, the part most likely to stall on IT, comes after the first win.

### Step 1: A home

The second brain needs a folder that is still there tomorrow. Ask the `home` screen. It holds two questions: where the folder should live, and the account check.

- **Company OneDrive or Google Drive folder:** backed up and following company rules. Have them make a folder named `Second Brain` inside it.
- **Documents on this computer:** simplest, but only on this machine.
- **Not sure:** explain in two lines. A company-synced folder is backed up and follows company rules. Documents is simplest. Recommend the company folder if they have one, otherwise Documents.
- **Never** a personal cloud (personal iCloud, Dropbox, or Google Drive) for work files. Say why in one line: work files belong where the company keeps them.

Always make a dedicated `Second Brain` folder inside the place they picked. Never set up directly in Documents or in any folder that already holds other files.

Then connect it, by surface:

- **Cowork (in the Claude desktop app):** if no folder is connected, ask them to choose the folder. When the surface offers a folder-access request, use it so they get a folder picker instead of instructions. Otherwise walk them through it: open Finder (Mac) or File Explorer (Windows), go to the place they picked, make a folder called `Second Brain`, then select it in Claude.
- **Claude Code:** the folder Claude Code is running in, if it is a dedicated, empty folder. If it is a code repository or already holds other files, suggest `~/Documents/Second Brain` and starting Claude Code there.
- **Web chat:** files do not persist between chats. Explain the carry-forward routine in "Where the workspace lives", or suggest the desktop app if their company allows it.

Create the workspace: build the folders from `templates/` ("Build the folders by hand" in `references/by-hand.md`). Never overwrite anything that's already there.

Then one or two lines on what just appeared: 1-Inbox is where they drop things, Projects and Areas are where their work lives, and everything else is the assistant's record, explained in `START-HERE.md`.

Then offer the inbox shortcut as a question, because it's what turns the inbox into a habit: "Want a shortcut to 1-Inbox on your desktop? Then saving a transcript, a PDF, or a screenshot for me is one drag." A mention without the question doesn't count. If they want it:

- **Mac:** in Finder, hold Option and Command and drag 1-Inbox onto the desktop. (Or right-click 1-Inbox, choose Make Alias, and drag the alias to the desktop.)
- **Windows:** in File Explorer, right-click 1-Inbox, then Send to, then Desktop (create shortcut).

If you can run commands on their computer (Claude Code), offer to make it for them, and only after a yes, since it writes outside the workspace. Skippable; never block setup on it.

**The account check** (the second question on the `home` screen): is the account they're using here the one the company gave them for work?

- **Yes, company account:** continue.
- **No, it's my own, or Not sure:** keep going, but treat it as personal. Plan the tools, write the IT request, and hold off on connecting work systems until they confirm the company allows it. Connecting work mail or chat to a personal AI account is exactly the line most AI policies draw. Keep customer, confidential, and regulated data out. See "Policy check".

Record the answer and today's date in `Setup/setup-profile.md`, and where the folder lives on its Folder line. Together they settle whether this folder counts as company storage, so later commands never have to ask.

### Step 2: About them

First ask their name, in plain text since it isn't multiple choice: "What should I call you?" Write it to the `Owner:` line in `START-HERE.md` and the `name to use:` line in `Setup/preferences.md`. Debriefs use it to tell their own promises (`@me`) from other people's, and the IT email signs with it.

Then ask the `about` screen: their role, what they want help with first, and whether they're new to the job. Write the role to `START-HERE.md` and `Setup/setup-profile.md`, and the help-with answers to the `help first:` line in `Setup/preferences.md`. The role picks the tool screen in Step 5 and the role pack in `references/role-packs.md` (apply its projects meaning, briefing sections, and data cautions in Step 3). The help-with answers drive the first win and the tour.

**If they're new ("Yes, still ramping up"),** say one line about why this matters: ramping up means a flood of new names, acronyms, and projects, usually with an onboarding buddy who's too busy to help. Then:

- Add "Yes, still ramping up" to the `help first:` line, so the first win leads with `/who` and the tour keeps `/who` and `/explain` in view.
- Ask when they started, and copy `3-Areas/_ramp-up.md` to `3-Areas/ramping-up.md` with that start date and a review-by date about 30 days out. That's their 30-60-90 page.
- Offer the shortcut: "If you can see your org chart, take a screenshot and drop it in 1-Inbox. I'll learn who reports to whom." When one arrives, follow the org chart steps under `/who` in `references/commands.md`.

### Step 3: Brain dump

The fastest way to make the folders useful, and easier than a form.

1. Get today's date and timezone ("Today's date and timezone" in `references/by-hand.md`). On a desktop surface (Cowork, Claude Code), write the timezone to `Setup/preferences.md` and say so in one line ("I've set your timezone to New York; tell me if that's wrong"). On the web, the sandbox's clock isn't theirs, so ask once which city's time they work in; if they skip it, note that in the day log and don't ask again this session. Leave the other preferences on their defaults until Step 6.
2. Say: "Tell me everything on your plate at work. Projects, things you owe people, things you're waiting on, the parts of your job that never end, people I should know. Talk or type, messy is fine. Ten minutes is plenty." Suggest dictation if they prefer to talk. If they're new, add: "Who have you met so far, and what do they do? Which acronyms have you been nodding along to?"
3. Turn the deadlines they actually said into dates in one call before you show anything, passing only their words, hedges included (for example "Thursday I think", "end of month"); a hedge like "I think" or "maybe" comes back as a guess. For a waiting item with no date at all, write a placeholder with `~` and call it that. Anything that's a guess keeps its `~`, and show the calendar line you used.
4. Sort what they said into four piles and show the piles back in one short list before writing anything:
   - **Projects** (has a finish line): name, whether they own it, help with it, or keep an eye on it, and whether it's under way if they said so. Don't guess a status; a project nobody described stays "unconfirmed".
   - **Areas** (no end date): hiring, a weekly review, a team they support.
   - **Follow-ups**: what they owe and what they're waiting on, with an owner and the date from step 3. A `~` guess stays a `~` guess, in the follow-up line and in the project's next checkpoint alike.
   - **People**: who owns or decides what. Acronyms go on the glossary's open list, with the Best guess column left empty unless they offered one.
   - **From the role pack**: if it has data cautions or briefing sections, show the never-list line and the brief sections you'd add, so they confirm them with the rest.
5. Ask: "Anything wrong or missing?" Fix it. Nothing they didn't say gets added.
6. Write it: the new-project steps (`references/by-hand.md`) for each project, up to five now (role own, support, or watch; status `in-progress` only when they said it's under way), the new-area steps for each area, follow-up lines in `Memory/followups.md` (with `since:` for waiting items and `accepted: false` unless they said the other person agreed), rows in `4-Reference/people.md`, and acronyms with the glossary steps (`references/by-hand.md`), where "setup brain dump" (on the open list with their offered meaning as the best guess, or in the first table as confirmed when they stated the meaning outright).
7. Tell them where it all went in two lines, in folder names they can see: "Your projects are in 2-Projects, the ongoing stuff in 3-Areas, and what you owe in Memory/followups.md."

If they'd rather not do a brain dump, ask the plain question instead: "Name up to five things you're working on. For each, do you own it, help with it, or keep an eye on it?"

If the dump includes restricted details (someone's pay, a performance plan, a health issue), keep the ordinary work items and leave the details out, with one line: "Left out: the pay and performance details. Those belong in your HR system." When the work item is itself an HR, performance, or pay action about a named person (documenting someone's plan, setting someone's raise), don't log it at all; if they want a reminder, log it without the name or the detail ("weekly 1:1 notes, kept in your HR system").

Leave `Setup/guardrail-profile.md` on its safe defaults, except for the never-list line they confirmed. Leave the numbered questions in `Setup/setup-profile.md` blank until "Going deeper later" asks them.

### Step 4: A first win

Prove it works before asking for anything else.

Don't spend a turn asking which command to try. In the same message that confirms the brain dump was written, run the best match for what they asked help with, on what they just told you:

- Status updates, or nothing specific: `/project-status` on the projects from the brain dump. Build the status table (`references/by-hand.md`) and hand it over with any notes above it.
- Tracking follow-ups: what's due this week, from the due list in `references/by-hand.md`.
- Ramping up: `/who` on someone they named.
- Meeting prep and notes: `/prep` for their next meeting (ask them to paste the invite), or `/debrief` if they have a transcript handy. If there's no invite to paste, don't stall: prep the recurring meeting from the brain dump with what's known (who's in it, open items both ways, the outcome to seek), then list the two or three things to paste that would fill it in, like the invite, the last notes, or the agenda. Or offer `/briefing` as the first win instead.
- A morning brief: a first `/briefing` from the brain dump.

Then one line on what it adds once their tools are connected ("With your calendar connected, /prep finds the invite on its own"), and one line naming one other command they could try.

### Step 5: Their tools

Ask first: "Want to connect your work tools now, or later? Most take a minute or two. Anything your company has to approve, I'll put in one email to IT." Later is a fine answer: mark nothing, and `/connect` picks it up.

**5a. Pick.** Say: "Pick everything you use, even if you think IT won't allow it. I'll sort out what works." Then ask, one screen at a time:

1. `everyday`: email and calendar, chat, meetings, files.
2. `tracked`: tasks and tickets, the team wiki, design tools, customer tools.
3. `role`, the screen for their Role answer: tools specific to their kind of work. If they typed their own role into Other, skip this screen; the "Anything missing?" in the read-back covers it.

If they name their tools in their own words instead, match those words against `connectors/catalog.md`, then ask only the screens their list didn't cover (for example meetings and files). Match all the answers against the catalog, and ask a follow-up where an answer could be more than one tool ("Which note-taker?"). Then go straight to the plan (5b) in the same turn: read the list back in one line and ask "Anything missing?" there, rather than in a turn of its own. Read it back even when they already said they can't connect anything yet. Updating the plan later keeps every status. Fill "Tools I actually use" in `Setup/preferences.md` from the answers.

**5b. Plan.** Write `Setup/connection-plan.md` ("Connecting tools by hand" in `references/by-hand.md`): every tool in easiest-first order (one click, then needs an admin, then not in the directory or no connector yet), plain steps for each from the catalog for this surface, and a status column. Translate its summary into three lines at most: ready to connect now; needs an admin first ("I'll write the email to IT for you at the end"); no connector yet ("We'll use exports or the browser for these").

**5c. Connect, one at a time.** Go down the plan in order. One tool per message. If they ask what a connector is, answer in one sentence. Before the first tool, always say what each connection involves, in this one complete line: "For each tool: you sign in, I walk you through setting anything that could send or delete to ask first, and then I'll ask before one small test read."

1. **Show the way in.** In Cowork, if a connector suggestion tool is available, search the connector directory for the tool and suggest it, so the person gets a Connect button instead of instructions. If the Unpaid Intern plugin is added, the common tools are already listed under its connectors; tell them to ignore the ones they do not use. Otherwise give the plan's steps for that tool, numbered and short.
2. **Wait for "done".** Do not stack the next tool on top.
3. **Lock it down, by surface.** This edition has no automatic ask-first check, so in every surface you follow the "Ask first, every time" rule in SKILL.md, and the connector's own settings are the backstop. In Claude Code, the connector settings from claude.ai don't apply, so point them to Claude Code's own permission settings to set each write tool to ask first ("Locking it down" in `references/connectors.md`). In Cowork, claude.ai, and Claude Desktop, walk them through every tool that sends, posts, deletes, shares, creates, or changes, using the steps under "Locking it down". Add a row to the Connected tools table in `Setup/guardrail-profile.md`: the tool, how it connected, scope "read, ask first" (the shipped default), and today's date.
4. **Test it gently.** Every tool gets a test, including the last one. End the lock-down message with the question ("Okay if I do one small test read?") and wait for their "done" on the lock-down and a yes to the test, even if they okayed the test earlier, then do one harmless read that proves access without pulling much content: calendar, the titles of the next three meetings; mail, how many unread messages arrived today; chat, the names of three channels they are in; tracker, how many open items are assigned to them; wiki or files, the name of one recently edited page or file. Say what you found in one line.
5. **Record it.** Set that tool's Status to `connected` in `Setup/connection-plan.md`.

When a tool will not connect:

- Ask them to paste the exact message or share a screenshot. Never ask for passwords, codes, or tokens.
- Look the message up in `references/error-decoder.md`. Explain the top match in two lines: what it means and who can fix it.
- Mark it in the plan: `needs-admin`, with the exact message (without anything secret) under "Error I saw", when an admin has to act, or `failed` when the cause is unclear. Only a message a connection attempt actually showed goes under "Error I saw"; anything else ("waiting on account approval") is a plain "Note".
- Tell them the fallback for that tool, then move on: "Let's not let this one hold up the rest."
- A greyed-out connector or a Request button means the company's Claude Owner has to turn it on. Mark `needs-admin`.

**5d. One email to IT.** If anything is `needs-admin` or `failed`, fill in `Setup/it-request.md` as a new file in `Setup/` ("The IT email" in `references/by-hand.md`): ask for approval on the `needs-admin` tools, each with its admin step and read-only option from the catalog, and separately ask IT to look at the `failed` ones whose cause was unclear. Show them the email, point out the bracketed parts to fill in, and remind them they send it themselves. Never send it for them. Say plainly that approvals can take a few days, and that everything keeps working from files in the meantime.

If the person is on a personal account (Step 1), skip connecting work systems: mark those tools `skipped` with the note "waiting on account approval", then write the IT email so it leads with asking for a company-approved AI account.

### Step 6: The tour and the habit

This is the payoff, and it teaches them what they now have.

1. Do the tour (`references/what-you-unlock.md`) and write `Setup/my-commands.md`: a personal cheat sheet built from what actually connected and what they asked for help with: four to start with, the rest of the core eight, and the extras kept out of the way.
2. Walk them through the "Start with these" section: four commands, one line each, naming what each one now reads for them ("`/prep` now pulls the invite and the last Teams thread"), and say the full cheat sheet is in their folder at `Setup/my-commands.md`.
3. End that same message by asking which one to try now, with a picker of those four, and run it for real.
4. In the same reply as that first try's result, ask the `yours` screen; don't wait for them to ask what's next: brief length, what the brief always covers, when the day starts, and whether they want it every weekday morning. If a reply leaves one of the four unanswered, ask that one before writing. Write `Setup/preferences.md` (brief length as the word cap: Three lines is 60, Short is 150, Fuller is 300; always include; working hours from the day-start answer). Never skip this screen.
5. Close with two lines: plain words work as well as commands, and the cheat sheet lives at `Setup/my-commands.md`.
6. If they said yes to a daily brief and the surface supports scheduled tasks, set up a weekday `/briefing` just before their day starts. Tell them in one line that a brief that reads their folder works only while the computer is awake and the Claude desktop app is open; pick a time it's usually on. Set it up from the desktop app, since a task made in Cowork on the web or phone can't use local folders. First make sure send, delete, and share tools are blocked or need approval in each connector. Then ask which connected tools the brief may read without asking, and mark only those as yes in the guardrail profile. A scheduled brief reads and briefs. It never sends or changes anything.
7. In the closing message, offer a weekly reset: Friday afternoon, `/week` for the week ahead, plus a short list of what's waiting in 1-Inbox and which projects look finished. It only proposes. Filing (`/sync-kb`) and archiving (`/tidy`) happen when the person says yes.
8. In that same closing message, hand them the first week (below) as five short lines, days 1 to 5, and offer the deeper setup next week: voice, partners, and exactly what the agent is allowed to do. Keep every guardrail on its default for now; don't invite them to loosen reads or writes on day one.

## Short on time

If they say they only have a few minutes: Step 1, the `about` screen, then a first win on whatever they paste (`/explain`, or `/prep` for their next meeting). Say: "The brain dump and your tools can wait. Ask me to finish setup whenever you're ready."

## Picking up where they left off

If `START-HERE.md` exists and the person runs `/setup` or `/connect`, read `Setup/connection-plan.md`. Offer the next `to-do` tool, and re-check anything marked `needs-admin` ("Did IT approve Jira yet?"). If they want to add tools, ask the matching screen again and add them to the plan, keeping every status already set. Update `Setup/my-commands.md` whenever a tool connects, so the cheat sheet stays true.

## Going deeper later

Ask one question at a time. Accept "skip".

1. What are the three responsibilities that matter most?
2. Which recurring meetings should be prepped, and how deep (three lines or the full block)?
3. Who are your main partners, and what does each one own or decide?
4. What should the morning brief never include?
5. Paste three to five sentences you wrote, or describe your writing voice.
6. Which kinds of data must never be stored here, beyond the standard restricted list?

Then the autonomy questions, below. Then summarize the whole profile in plain language and wait for a yes. Only after the yes, write `Setup/setup-profile.md`, `Setup/guardrail-profile.md`, `Setup/preferences.md`, and `4-Reference/people.md`.

## Autonomy choices

Choose autonomy on purpose. Ask each one, offer the default, and record the answer in `Setup/guardrail-profile.md`.

| # | Question | Default |
|---|---|---|
| 7 | May the agent read connected systems without asking each time? Answer per system. A scheduled brief can only use systems marked yes | Ask first, until the user says yes for a system |
| 8 | May it update this workspace when asked to capture, debrief, close, or build? | Yes |
| 9 | Tracker and wiki: local draft only, or may a live yes authorize a named write? | Local draft only |
| 10 | Want one finishing word that confirms an external update the agent just listed in full, without a second pause? It never sends anything | None |
| 11 | Keep a backup copy before changing anything in an external system? | Yes |
| 12 | Mail and chat: read, draft, and send are three separate permissions. Which ones? | Read only, with drafts kept in the conversation; never send without the exact message approved |
| 13 | Tasks and notes: read only, or create and update after confirmation? | Read only |
| 14 | Calendar: propose only, or create events after a yes? | Propose only |
| 15 | Which actions always pause, no matter what? | Anything external, sending or sharing anything about money, contracts, legal, HR, or security, or anything irreversible (reading and filing notes about those don't pause) |
| 16 | Interruption budget: how many proactive pings per day, and quiet hours? | 3 per day; no pings outside working hours |

Recommended path: start with the defaults for two weeks, then loosen one permission at a time when the user has seen it work. Never loosen the "never" list in the guardrail profile.

## Policy check

Before any work data flows in, confirm:

- Does the company have an AI policy, and which tools and accounts does it approve?
- Is this the company-provided account (for example a Team or Enterprise workspace), or a personal one? Putting work data into a personal AI account is one of the most common policy violations. If it is personal, keep to non-sensitive material only (no customer, confidential, or regulated data) until the company approves an account, and suggest the IT request.
- Where may work files be stored? The workspace inherits that storage's retention and sharing rules.
- Are any data classes banned from AI tools (customer data, source code, regulated data)? Add them to the guardrail profile's never list.

Record the date and answer in `Setup/setup-profile.md`. If the user does not know, say so plainly and suggest they ask before connecting anything.

## Where the workspace lives

| Surface | How | Notes |
|---|---|---|
| Cowork, in the Claude desktop app | Connect a folder the agent can read and write | Best experience. Scheduled tasks can run `/briefing` while the computer is awake and the desktop app is open (a task needs the app open to read local files) |
| Claude Desktop chat (not Cowork) | Same as claude.ai on the web: a skill upload and a code sandbox | Files don't persist between chats; carry the workspace as a zip |
| Claude Code | Open Claude Code in the workspace folder | Keep the workspace out of code repositories. `RULES.md` carries the workspace rules |
| claude.ai on the web | Keep the workspace in a Project's files or in a packed zip. Each session, rebuild a working copy from the zip ("Packing and unpacking on the web" in `references/by-hand.md`) or from the Project files. At `/close`, pack a new zip into the surface's outputs folder for the user to save, or copy changed files back into the Project | The code sandbox does not keep files between chats. This is the route for people whose company blocks desktop apps |
| Company-synced folder (OneDrive, Google Drive, Dropbox, Box) | Point the desktop app at the synced folder | Only with company approval. Inherits company retention and sharing |
| Other assistants (Codex, Cursor, GitHub Copilot, Gemini, Windsurf) | Open the folder | Use the full edition on GitHub, which sets up the shared rules file these assistants read |

Rules for every option:

- One workspace per person. `4-Reference/people.md` holds working notes that should not become a team document.
- The team's tracker and wiki stay the system of record. The workspace points to them.
- **Collisions:** some plugins and tools write their own instructions file, `memory/`, or `TASKS.md` into the current folder (for example a productivity plugin's start command). On Mac and Windows, `memory/` and `Memory/` are the same folder, so their files would mix with these. Use those tools in a different folder.
- If the folder already has another tool's instructions file, leave it alone. `RULES.md` holds this workspace's rules either way.

## The first week

A ramp so nobody stares at an empty folder.

| Day | Do | Why |
|---|---|---|
| 1 | Guided setup, including one real result before connecting anything | The first win comes from their own brain dump |
| 2 | `/prep` before one meeting and `/debrief` after it | Meetings become sources |
| 3 | `/capture` every commitment you hear; `/close` at the end of the day | The follow-up list becomes trustworthy |
| 4 | `/project-status` before a one-on-one | The table you used to rebuild takes minutes |
| 5 | `/week` for the next week, then `/tidy` | The habit sticks when the record stays clean |
| Week 2 | Check on anything still `needs-admin`; redo the tour when it connects | Live reads replace pasting |

## Making it a habit

- If the surface supports scheduled tasks, offer a weekday `/briefing` at the start of the user's working hours. A scheduled task that reads files on their computer works only while the computer is awake and the Claude desktop app is open (Anthropic's help, updated 2026-10-06). Pick a time it's usually on, and create the task in the desktop app; one created in the cloud can't use local folders. Scheduled runs read and brief; they never send or change external systems. Before scheduling, make sure send, delete, and share tools are set to blocked in the connector settings, because an unattended run reads mail nobody has checked. Ask which systems the scheduled brief may read, and mark only those as yes in the guardrail profile; it skips the rest and says so.
- Offer one command per week, not all of them. Each one should replace a prompt the user already types.
- Once a month, suggest `/kb-lint` and a review of `Setup/guardrail-profile.md`.
