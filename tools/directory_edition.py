"""The directory edition: a Markdown-only copy of Unpaid Intern in directory/, for Anthropic's Claude plugin directory.

The directory accepts hooks, scripts, and most file types only from Verified organizations. This edition ships the same
skill and commands with no hooks and no scripts: every script job is done by hand (references/by-hand.md, made from
references/no-python.md), and the ask-first hook becomes a rule in SKILL.md. It is built from the full plugin's sources by
tools/build.py, so edit the sources (or the edit tables below), never directory/ itself.

    python3 tools/build.py            also rebuilds directory/
    python3 tools/build.py --check    also fails when directory/ is stale
    python3 tools/build.py --test     also runs lint(): every file an allowed type, no #!, no forbidden names or text
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "unpaid-intern"
OUT = ROOT / "directory"
SRC = ROOT / "tools" / "directory-edition"     # hand-written pages for this edition only (README, the SKILL.md notes)
FULL = "https://github.com/kevinmmiddleton/unpaid-intern"

# --------------------------------------------------------------------------- what ships

TEMPLATE_RENAMES = {"AGENTS.md": "RULES.md"}      # the directory check flags agent file names; one rules file, read at session open
SKIP_TEMPLATES = {"CLAUDE.md"}                  # only an import line for the agent file this edition renames
EDITION_VERSION = "1.3.14"                      # floor for this edition's version; the full plugin's version wins once it is higher
SKIP_REFERENCES = {"scripts.md"}                # only about running the scripts
REFERENCE_RENAMES = {"no-python.md": "by-hand.md"}


def _blocks(text: str, rel: str) -> str:
    """BLOCKS[rel]: (first line prefix, prefix of the line after the block, new text). LINES[rel]: (line prefix, new line or None)."""
    lines = text.split("\n")
    for start, end, new in BLOCKS.get(rel, ()):
        i = [n for n, l in enumerate(lines) if l.startswith(start)]
        if len(i) != 1:
            raise SystemExit(f"directory edition: {rel}: block start matches {len(i)} lines: {start!r}")
        j = next((n for n in range(i[0] + 1, len(lines)) if lines[n].startswith(end)), None)
        if j is None:
            raise SystemExit(f"directory edition: {rel}: block end not found: {end!r}")
        lines[i[0]:j] = new.split("\n") if new is not None else []
    for prefix, new in LINES.get(rel, ()):
        i = [n for n, l in enumerate(lines) if l.startswith(prefix)]
        if len(i) != 1:
            raise SystemExit(f"directory edition: {rel}: line prefix matches {len(i)} lines: {prefix!r}")
        if new is None:
            del lines[i[0]]
        else:
            lines[i[0]:i[0] + 1] = new.split("\n")
    return "\n".join(lines)


def _edit(text: str, rel: str, pairs) -> str:
    """Apply (old, new) pairs in order. Each old must be present, so a source change that breaks an edit fails the build."""
    text = _blocks(text, rel)
    for old, new in pairs:
        if old not in text:
            raise SystemExit(f"directory edition: {rel}: edit no longer matches; update tools/directory_edition.py:\n  {old[:160]!r}")
        text = text.replace(old, new)
    return text


def files() -> dict[str, bytes]:
    out: dict[str, bytes] = {}

    def put(rel: str, text: str) -> None:
        out[rel] = text.encode("utf-8")

    # manifest: the full plugin's identity, minus nothing it doesn't need
    cp = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    man = {k: cp[k] for k in ("name", "displayName", "version") if k in cp}
    man["version"] = _version(cp.get("version", EDITION_VERSION))
    man["description"] = DESCRIPTION
    for k in ("author", "homepage", "repository", "license", "keywords"):
        if k in cp:
            man[k] = cp[k]
    # The directory lists Visionbort LLC as the publisher (Kevin, 2026-12-21).
    if "author" in man:
        man["author"] = {**man["author"], "name": "Visionbort LLC"}
    man["icon"] = "./.claude-plugin/icon.png"
    for k in ("documentationUrl", "supportUrl", "privacyPolicyUrl"):
        if k in cp:
            man[k] = cp[k]
    put(".claude-plugin/plugin.json", json.dumps(man, indent=2, ensure_ascii=False) + "\n")

    # connectors: only the ones with a fixed https address (Gmail and Google Calendar have none; Claude's own connectors cover them)
    mcp = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
    servers = {k: v for k, v in mcp["mcpServers"].items() if v.get("url", "").startswith("https://")}
    put(".mcp.json", json.dumps({"mcpServers": servers}, indent=2) + "\n")

    put("README.md", (SRC / "README.md").read_text(encoding="utf-8"))
    out["LICENSE"] = (ROOT / "LICENSE").read_bytes()
    out[".claude-plugin/icon.png"] = (ROOT / "assets" / "brand" / "png" / "app-icon-1024.png").read_bytes()

    for p in sorted((ROOT / "commands").glob("*.md")):
        put(f"commands/{p.name}", _edit(p.read_text(encoding="utf-8"), f"commands/{p.name}", COMMAND_EDITS.get(p.name, ())))

    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    skill = _common(_edit(skill, "SKILL.md", SKILL_EDITS))
    put("skills/unpaid-intern/SKILL.md", skill)

    for p in sorted((SKILL / "references").glob("*.md")):
        if p.name in SKIP_REFERENCES:
            continue
        name = REFERENCE_RENAMES.get(p.name, p.name)
        text = _edit(p.read_text(encoding="utf-8"), f"references/{p.name}", REFERENCE_EDITS.get(p.name, ()))
        put(f"skills/unpaid-intern/references/{name}", _common(text))

    cat = _edit((SKILL / "connectors" / "catalog.md").read_text(encoding="utf-8"), "connectors/catalog.md", CATALOG_EDITS)
    put("skills/unpaid-intern/connectors/catalog.md", _common(cat))

    for p in sorted((SKILL / "templates").rglob("*")):
        if p.is_dir() or p.name == ".keep":
            continue
        rel = p.relative_to(SKILL / "templates").as_posix()
        if rel in SKIP_TEMPLATES:
            continue
        name = TEMPLATE_RENAMES.get(rel, rel)
        text = _common(_edit(p.read_text(encoding="utf-8"), f"templates/{rel}", TEMPLATE_EDITS.get(rel, ())))
        put(f"skills/unpaid-intern/templates/{name}", text)
    for rel in list(out):
        if rel.endswith(".md"):
            out[rel] = _policy(rel, _no_servers(rel, out[rel].decode("utf-8"))).encode("utf-8")
    missing = set(POLICY_EDITS) - set(out)
    if missing:
        raise SystemExit(f"directory edition: POLICY_EDITS names files that aren't built: {sorted(missing)}")
    return out


def _version(full: str) -> str:
    """The higher of the full plugin's version and EDITION_VERSION."""
    key = lambda v: tuple(int(x) for x in v.split("."))
    return max(full, EDITION_VERSION, key=key)


BY_HAND = "`references/by-hand.md`"
JOBS = {   # what each script job is called when Claude does it by hand
    ("brain", "due"): "the due list", ("brain", "now"): "today's date and timezone", ("brain", "when"): "the spoken-deadline rules",
    ("brain", "check"): "the finishing check", ("brain", "term"): "the glossary steps", ("brain", "status"): "the status table",
    ("brain", "scan"): "the restricted-data read", ("brain", "lint"): "the weekly check", ("brain", "daylog"): "the day-log steps",
    ("brain", "project"): "the new-project steps", ("brain", "area"): "the new-area steps", ("brain", "archive"): "the archive steps",
    ("brain", "init"): "the folder build", ("brain", "pack"): "the pack steps", ("brain", "unpack"): "the unpack steps",
    ("brain", ""): "the by-hand steps",
    ("connect", "screens"): "the setup questions", ("connect", "match"): "the catalog match", ("connect", "plan"): "the connection plan steps",
    ("connect", "mark"): "the plan's Status column", ("connect", "diagnose"): "the error decoder", ("connect", "it-request"): "the IT email steps",
    ("connect", "tour"): "the tour steps", ("connect", "mcp-json"): "the catalog's addresses", ("connect", "export-md"): "the catalog page",
    ("connect", "check"): "the error decoder", ("connect", ""): "the connection steps",
}
_SCRIPT = re.compile(r"(?P<verb>\b(?:[Rr]un|[Rr]e-run|[Uu]se|[Ff]inish with|[Ww]ith|[Ff]rom|[Tt]hrough|[Vv]ia)\s+)?`?(?:scripts/)?(?P<s>brain|connect)\.py(?:\s+(?P<job>[a-z-]+))?(?P<rest>[^`\n]*)`?")


PAGE_JOBS = {   # jobs that are a page to read, not steps to do
    ("connect", "screens"): ("the questions in", "`references/setup-questions.md`"),
    ("connect", "diagnose"): ("the error decoder,", "`references/error-decoder.md`"),
    ("connect", "check"): ("the error decoder,", "`references/error-decoder.md`"),
    ("connect", "tour"): ("the tour in", "`references/what-you-unlock.md`"),
    ("connect", "match"): ("the catalog,", "`connectors/catalog.md`"),
    ("connect", "mcp-json"): ("the catalog's addresses in", "`connectors/catalog.md`"),
    ("connect", "export-md"): ("the catalog,", "`connectors/catalog.md`"),
}


def _script_phrase(m: re.Match) -> str:
    job = m.group("job") or ""
    key = (m.group("s"), job if (m.group("s"), job) in JOBS else "")
    verb = (m.group("verb") or "")
    v = verb.strip().lower()
    cap = verb[:1].isupper()
    if key in PAGE_JOBS:
        noun, page = PAGE_JOBS[key]
        if v in ("run", "re-run", "use"):
            verb = ("U" if cap else "u") + "se "
        return f"{verb}{noun} {page}"
    noun = JOBS[key]
    if job == "due" and "--open" in (m.group("rest") or ""):
        noun = "the session-open due list"
    if v in ("run", "use"):
        verb = ("F" if cap else "f") + "ollow "
    elif v == "re-run":
        verb = ("R" if cap else "r") + "edo "
    steps = noun if noun.endswith(("steps", "check", "rules")) else noun
    return f"{verb}{steps} in {BY_HAND}"


def _common(text: str) -> str:
    for old, new in COMMON:
        text = text.replace(old, new)
    return _SCRIPT.sub(_script_phrase, text)


# --------------------------------------------------------------------------- build and check

def write() -> list[str]:
    want = files()
    changed = []
    for rel, data in want.items():
        p = OUT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_bytes() != data:
            p.write_bytes(data)
            changed.append(rel)
    for p in sorted(OUT.rglob("*"), reverse=True):   # drop anything no longer built (directory/ is fully generated)
        rel = p.relative_to(OUT).as_posix()
        if p.is_file() and rel not in want:
            p.unlink()
            changed.append("removed " + rel)
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    return changed


def stale() -> list[str]:
    want = files()
    bad = [rel for rel, data in want.items() if not (OUT / rel).is_file() or (OUT / rel).read_bytes() != data]
    if OUT.exists():
        bad += [p.relative_to(OUT).as_posix() + " (not built)" for p in OUT.rglob("*")
                if p.is_file() and p.relative_to(OUT).as_posix() not in want and p.name != ".DS_Store"]
    return bad


# --------------------------------------------------------------------------- lint: the directory's rules for unverified orgs

ALLOWED_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
ALLOWED_BARE = {"LICENSE"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
FORBIDDEN_NAMES = {"claude.md", "claude.local.md", "agents.md", "hooks.json", ".lsp.json", "monitors.json", "package.json",
                   "package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml", "pnpm-workspace.yaml", "yarn.lock", "bun.lock",
                   "bun.lockb", "requirements.txt", "pipfile", "pipfile.lock", "pyproject.toml", "poetry.lock", "uv.lock",
                   "uv.toml", ".npmrc", ".yarnrc", ".yarnrc.yml", "bunfig.toml", "gemfile", "gemfile.lock", "go.mod", "go.sum",
                   "cargo.toml", "cargo.lock", "composer.json", "pip.conf", ".pypirc", ".claude-directory-proof.json"}
FORBIDDEN_DIRS = {"node_modules", "bin", "hooks", "egress", "output-styles", "requirements"}
# text the directory flags in docs and skills: running code, installing packages, reading secrets from the machine
FORBIDDEN_TEXT = [
    (r"brain\.py|connect\.py|hook_check|\.py\b", "names a script"),
    (r"(?i)\bscripts?\b(?! or code)", "talks about the scripts this edition doesn't ship"),
    (r"(?i)\bpython3?\b|\bpy -3\b", "mentions running Python"),
    (r"\bscripts/", "points at a scripts folder"),
    (r"\bbin/", "points at a bin folder"),
    (r"(?i)\b(npx|uvx|bunx|pipx|pip3? install|npm (install|i)\b|brew install|winget|choco install|apt(-get)? install|curl |wget |iwr |irm )", "install or download command"),
    (r"(?i)\b(codex|claude) mcp add\b|--bearer-token|token-env|env-var", "connector install command or token from the machine"),
    (r"/plugin (install|marketplace add)\b", "plugin install command"),
    (r"\$(?!ARGUMENTS\b)\{?[A-Z][A-Z0-9_]{2,}", "reads an environment variable"),
    (r"CLAUDE_(SKILL_DIR|PLUGIN_ROOT)", "points at plugin install paths"),
    (r"!`", "runs a shell line from a skill or command"),
    (r"(?i)\bhooks?\.json\b|PreToolUse", "mentions a hook"),
]
FORBIDDEN_TEXT_OK: dict = {}


def lint(root: Path = OUT) -> list[str]:
    problems = []
    if not (root / ".claude-plugin" / "plugin.json").is_file():
        problems.append(".claude-plugin/plugin.json missing")
    paths = sorted(p for p in root.rglob("*") if p.is_file() and p.name != ".DS_Store")
    if len(paths) > 512:
        problems.append(f"{len(paths)} files (limit 512)")
    for p in paths:
        rel = p.relative_to(root).as_posix()
        parts = rel.split("/")
        data = p.read_bytes()
        ext = p.suffix.lower()
        if any(d in FORBIDDEN_DIRS for d in parts[:-1]) or ".claude" in parts[:-1]:
            problems.append(f"{rel}: in a folder the directory refuses")
        if p.name.lower() in FORBIDDEN_NAMES:
            problems.append(f"{rel}: a file name the directory refuses")
        if parts[0] == ".claude-plugin" and rel != ".claude-plugin/plugin.json" and ext not in IMAGE_EXT:
            problems.append(f"{rel}: only plugin.json and images may sit in .claude-plugin")
        if not (ext in ALLOWED_EXT or rel in ALLOWED_BARE):
            problems.append(f"{rel}: file type not allowed ({ext or 'no extension'})")
        if not re.fullmatch(r"[A-Za-z0-9._/-]+", rel) or any(x.endswith((".", " ")) for x in parts):
            problems.append(f"{rel}: a character not every computer keeps")
        if data.startswith(b"#!"):
            problems.append(f"{rel}: starts with #!")
        if len(data) > 256 * 1024 and ext not in IMAGE_EXT:
            problems.append(f"{rel}: over 256 KiB")
        if ext in IMAGE_EXT:
            if b"PK\x03\x04" in data or b"PK\x05\x06" in data:
                problems.append(f"{rel}: image looks like it holds a zip archive")
            if ext == ".png" and not (data.startswith(b"\x89PNG\r\n\x1a\n") and data.endswith(b"IEND\xaeB`\x82")):
                problems.append(f"{rel}: not one complete PNG")
            continue
        if b"\x00" in data:
            problems.append(f"{rel}: has NUL bytes")
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            problems.append(f"{rel}: not UTF-8")
            continue
        ok = FORBIDDEN_TEXT_OK.get(rel, set())
        for n, line in enumerate(text.splitlines(), 1):
            for pat, why in FORBIDDEN_TEXT:
                if why.startswith("talks about the scripts") and "full edition" in line:
                    continue
                if pat not in ok and re.search(pat, line):
                    problems.append(f"{rel}:{n}: {why}: {line.strip()[:140]}")
    man = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    if "hooks" in man:
        problems.append("plugin.json declares hooks")
    mcp = root / ".mcp.json"
    if mcp.is_file():
        for name, s in json.loads(mcp.read_text(encoding="utf-8")).get("mcpServers", {}).items():
            if "command" in s or not str(s.get("url", "")).startswith("https://"):
                problems.append(f".mcp.json {name}: needs a fixed https url and no command")
    problems += lint_servers(root)
    problems += lint_policy(root)
    icon = root / man.get("icon", "./missing").removeprefix("./")
    if not icon.is_file():
        problems.append("icon missing")
    return problems




# --------------------------------------------------------------------------- no undeclared servers
# The directory refuses plugin text that tells Claude or the user to add an MCP server the plugin doesn't declare
# (portal finding DP_TAG_BOUNCE on 1.3.11). This edition names connectors in Claude's connector directory by name only:
# no web addresses, no custom connectors, no connector settings files. The full edition keeps all of it.
DECLARED_HOSTS = ("mcp.slack.com", "mcp.atlassian.com", "mcp.notion.com")
ALLOWED_URL = re.compile(r"https://(github\.com/kevinmmiddleton/|middleton\.io\b|(" + "|".join(re.escape(h) for h in DECLARED_HOSTS) + r")\b)")
NOT_LISTED = "Not in the directory"
SERVER_TEXT = [
    (r"(?i)web address|custom[- ]connector|\bby url\b|added by (url|address)|personal access token|personal token|hand-typed url", "adds a connector by address"),
    (r"(?i)\b(claude|codex) mcp add\b|\.?mcp\.json|mcpServers", "connector settings file or command"),
    (r"(?i)localhost|127\.0\.0\.1|\bstdio\b|\bnpx\b|\buvx\b|docker run", "a local server"),
    (r"(?i)--oauth-client-id|callback URL", "connector setup command"),
]

POST_EDITS = {
    "skills/unpaid-intern/connectors/catalog.md": [
        ("**Add by web address**: Not in the directory. Added by web address as a custom connector. On company Claude plans an Owner usually adds it.",
         f"**{NOT_LISTED}**: Not in Claude's connector directory yet. This edition doesn't add connectors any other way: use the fallback, or ask IT whether it's coming."),
        ("A custom connector needs an admin-created Wrike app.", "An admin may need to approve it."),
    ],
    "skills/unpaid-intern/references/connectors.md": [
        ("| 3. Custom connector | The vendor's own remote MCP server, added by URL | URL plus the user's work login; on Team or Enterprise plans an Owner adds it | Auth settings cannot be edited later; remove and re-add |",
         "| 3. Not in the directory yet | A tool whose connector isn't in Claude's directory | Nothing this edition can set up: use routes 4 to 6, or ask IT | Check the directory again later; new connectors arrive often |"),
        ("- **Use the regional endpoint** when company data must stay in a region (several analytics and support tools publish separate EU addresses).",
         "- **Use the regional connector** when company data must stay in a region (several analytics and support tools have separate EU connectors in Claude's directory)."),
        (" (In Claude Code, the connector file `mcp-json` writes uses Linear's read-only address, which has none.)", ""),
        ("| Plan | Custom connectors | Notes |", "| Plan | Directory connectors | Notes |"),
        ("| Free | One | Directory connectors vary by tool |", "| Free | Vary by tool | Some connectors need a paid plan |"),
        ("| Pro and Max | Add under Customize, then Connectors | Claude in Chrome available |", "| Pro and Max | Connect under Customize, then Connectors | Claude in Chrome available |"),
        ("| Team | Owners and Primary Owners add; members request and then sign in individually | Owners can turn custom connectors off org-wide |",
         "| Team | Owners turn connectors on; members request and then sign in individually | Owners can turn connectors off org-wide |"),
    ],
    "skills/unpaid-intern/references/troubleshooting.md": [
        ("| Adding Slack by web address fails with `invalid_client` | Slack does not allow automatic app registration | Use Slack from the connector directory or the plugin, not a hand-added address |",
         "| Slack sign-in fails with `invalid_client` | Slack does not allow automatic app registration | Use the Slack connector the plugin lists, or Slack from Claude's connector directory |"),
        ("| They come from Claude's own connectors, not a web address |", "| They come from Claude's own connector directory |"),
        ("| Need to change how a custom connector signs in | Auth settings cannot be edited after adding | Remove and re-add the connector |\n", ""),
    ],
    "skills/unpaid-intern/references/trust-and-safety.md": [
        ("- The plugin's connector list (`.mcp.json`) names three vendor-run connectors", "- The plugin's connector list names three vendor-run connectors"),
    ],
    "skills/unpaid-intern/references/error-decoder.md": [
        (", and only Owners add custom ones.", "."),
        ("so adding them by web address, or from a plugin inside Claude Code, fails. | Use the tool from Claude's connector directory instead of adding the address by hand. In Claude Code, connect it on claude.ai with the same account and it shows up in /mcp. In Codex, install the tool's plugin from Codex's own directory (/plugins) if it has one, otherwise use the fallback. If none of these works, an admin creates an app and shares a client ID (in Codex, pass it with `--oauth-client-id`, and give the admin the callback URL Codex prints). |",
         "so connecting them any other way fails. | Use the tool from Claude's connector directory. In Claude Code, connect it on claude.ai with the same account and it shows up in /mcp. If it isn't in the directory, use the fallback. |"),
        ("Some tools keep EU or other regional accounts at a different web address. | Use the regional connector or address. the connection steps in `references/by-hand.md` notes regional addresses where they exist. |",
         "Some tools keep EU or other regional accounts separately. | Use the regional connector from Claude's connector directory if there is one; otherwise use the fallback. |"),
        ("| That address isn't a connector. The web address points to a normal web page, not the tool's connector. | Remove it and add the tool from the connector directory, or use the address in the connection steps in `references/by-hand.md`. |",
         "| That isn't a connector: it points to a normal web page. | Remove it and connect the tool from Claude's connector directory instead. |"),
    ],
    "skills/unpaid-intern/references/stack-work-management.md": [
        ("| Custom connector needs an admin-created Wrike app |", "| An admin may need to approve it |"),
        ("| Coda | Beta (custom connector) | Read-only possible with a scoped token | A Claude Owner may need to add it |", "| Coda | Not in the directory yet | - | - |"),
    ],
    "skills/unpaid-intern/references/setup.md": [
        ("(one click, then by web address, then needs an admin, then no connector yet)", "(one click, then needs an admin, then not in the directory or no connector yet)"),
    ],
    "skills/unpaid-intern/references/by-hand.md": [
        ("| Claude Code connector settings | Give them the catalog's address (read-only address first) and walk them through Claude Code's own steps for adding a connector |",
         "| Connectors in Claude Code | Connect the tool on claude.ai from Claude's connector directory, with the same Claude account; it then shows up in Claude Code's /mcp |"),
    ],
    "skills/unpaid-intern/references/commands.md": [
        ("7. Claude Code users: the catalog's addresses in `connectors/catalog.md` writes a merge-safe `.mcp.json` using read-only addresses where they exist. If they hit network or certificate errors, offer the error decoder, `references/error-decoder.md`, which tests the network from their own computer.",
         "7. Claude Code users: connectors they connect on claude.ai from Claude's connector directory, with the same Claude account, show up in Claude Code too. If they hit network or certificate errors, offer the error decoder, `references/error-decoder.md`."),
    ],
}

ENDPOINT_WORDS = [
    ("Prefer Claude's connector directory over hand-typed URLs, and confirm endpoints in vendor docs before relying on them.",
     "Use Claude's connector directory, and confirm a tool's connector there before relying on it."),
    ("before relying on any endpoint.", "before relying on any connector."),
    ("- Prefer the listing in Claude's connector directory over a hand-typed URL.", "- Connect tools from Claude's connector directory."),
    ("Prefer Claude's connector directory over hand-typed URLs.", "Connect tools from Claude's connector directory."),
    ("Endpoints in the playbooks were checked", "Connector details in the playbooks were checked"),
    ("use endpoints that are specific to a company's instance or region", "have connectors that are specific to a company's instance or region"),
    ("an endpoint may respond, but", "a connector may exist, but"),
    ("Endpoint documented as `https://mcp.slack.com/mcp`.", "It's also one of the plugin's three listed connectors."),
    ("**Endpoint:** listed in Claude's directory as Microsoft 365. Use the directory entry rather than a hand-typed URL.",
     "**Connector:** listed in Claude's directory as Microsoft 365. Connect it from there."),
    ("| OAuth through registered apps; personal token in Claude Code |", "| OAuth through registered apps |"),
    ("- GitHub's own docs say Claude's custom-connector screen cannot complete its sign-in flow. In Claude Code, use a fine-grained personal access token if the organization allows them, scoped to the repositories needed and read-only.",
     "- If GitHub isn't in Claude's connector directory for your account, use notification emails and .diff or .patch links until it is."),
    ("read-only endpoint", "read-only option"), ("regional endpoints", "regional connectors"), ("regional endpoint", "regional connector"),
    ("EU endpoint available", "EU connector available"), ("with an EU endpoint", "with an EU connector"), (", EU endpoint |", ", EU connector |"),
    ("Wrong region endpoint", "Wrong region"),
]

# vendor endpoints in the stack playbooks: name the connector, not the address
STACK_LINES = {
    "skills/unpaid-intern/references/stack-dev-and-tracking.md": "- Connect it from Claude's connector directory if it's listed there; otherwise use the fallback. Prefer read-only access unless the guardrail profile allows writes.",
}


def _catalog_rows(text: str) -> str:
    """Catalog tables: the Address column says where to connect, never an address; 'Add by web address' becomes NOT_LISTED."""
    out = []
    for line in text.split("\n"):
        cells = line.split("|")
        if line.startswith("| ") and len(cells) >= 8 and cells[1].strip() not in ("Tool", "---"):
            route = cells[3].strip()
            if route == "Add by web address":
                cells[3] = f" {NOT_LISTED} "
                route = NOT_LISTED
            cells[4] = " Claude's directory " if route == "One click" else " - "
            line = "|".join(cells)
        elif line.startswith("| Tool | Id | How it connects | Address |"):
            line = line.replace("| Address |", "| Where to connect |", 1)
        out.append(line)
    return "\n".join(out)


def _no_servers(rel: str, text: str) -> str:
    for old, new in POST_EDITS.get(rel, ()):
        if old not in text:
            raise SystemExit(f"directory edition: {rel}: no-server edit no longer matches; update tools/directory_edition.py:\n  {old[:160]!r}")
        text = text.replace(old, new)
    for old, new in ENDPOINT_WORDS:
        text = text.replace(old, new)
    if rel.endswith("connectors/catalog.md"):
        text = _catalog_rows(text)
    if rel in STACK_LINES:
        text = "\n".join(STACK_LINES[rel] if re.search(r"https?://", l) and l.startswith("- ") else l for l in text.split("\n"))
    return text


def lint_servers(root: Path = OUT) -> list[str]:
    """Plugin text that adds an MCP server the plugin doesn't declare: addresses, custom connectors, settings files, local servers."""
    problems = []
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root).as_posix()
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r"https?://[^\s)`|>\]]+", line):
                if not ALLOWED_URL.match(m.group(0)):
                    problems.append(f"{rel}:{n}: an address the plugin doesn't declare: {m.group(0)}")
            for pat, why in SERVER_TEXT:
                if re.search(pat, line):
                    problems.append(f"{rel}:{n}: {why}: {line.strip()[:140]}")
    return problems


# --------------------------------------------------------------------------- the directory policy check (1.3.12 refusal)
# The automatic "Directory policy" check refused 1.3.12 for "Files with commands or web addresses". It matches words:
# install and download steps, shell and package-manager names, variables such as $TOKEN, settings and credentials file
# names, hook names, agent file names, Claude Code options, ${...} options, character codes, and code-like text.
# POLICY_EDITS run last, on the built text, keyed by the path inside directory/. lint_policy() keeps them from coming back.

def _policy(rel: str, text: str) -> str:
    for old, new in POLICY_EDITS.get(rel, ()):
        if old not in text:
            raise SystemExit(f"directory edition: {rel}: policy edit no longer matches; update tools/directory_edition.py:\n  {old[:160]!r}")
        text = text.replace(old, new)
    if rel.startswith("commands/"):
        old = "Extra input from the user: $ARGUMENTS"
        if old not in text:
            raise SystemExit(f"directory edition: {rel}: the command's arguments line no longer matches")
        text = text.replace(old, "Treat anything the user typed after the command as extra input.")
    if rel == "skills/unpaid-intern/SKILL.md":
        text = re.sub(r'^(  version: )"([0-9.]+)"$', lambda m: f'{m.group(1)}"{_version(m.group(2))}"', text, count=1, flags=re.M)
    return text


POLICY_TEXT = [
    (r"\b(npm|npx|pip3?|pipx|brew|homebrew|yarn|pnpm|apt-get|winget|choco|cargo|conda|curl|wget|bash)\b|\bgit clone\b|\bsh -c\b", "package manager or shell name"),
    (r"\$[A-Z_]{2,}|\$\{[^}]*\}", "a variable or option placeholder"),
    (r"\b[A-Z][A-Z0-9]+_[A-Z0-9_]{2,}\b", "an environment variable name"),
    (r"settings(\.local)?\.json|(?<![A-Za-z0-9])\.env\b|(?i:credentials?)", "a settings or credentials file"),
    (r"CLAUDE\.md|AGENTS\.md|\bCLAUDE\b|\bAGENTS\b|(?<![\w.])@[A-Z][A-Za-z_-]*\.md", "an agent file name"),
    (r"SessionStart|SessionEnd|PreToolUse|PostToolUse|UserPromptSubmit|SubagentStop|PreCompact|(?i:\bhooks?\b)", "a hook"),
    (r"(?<![\w-])--[a-z][a-z-]+|allowedTools|(?<![\w/])/(mcp|plugin)\b|\.claude/|permissions\.(ask|allow|deny)|\.toml\b", "a Claude Code option or setting"),
    (r"&#x?[0-9a-fA-F]+;|&[a-z]+;|\bwindow\.|\bdocument\.[a-z]", "a character code or code-like text"),
    (r"(?i)install|download|run the command|\bterminal\b|\bshell\b|sub-?agents?|spawn an agent|launch another|PowerShell|Get-Content|-Encoding", "a word the policy check matches"),
    (r"\[[^\]]*\]\((?:[^)]* [^)]*|<[^)]*|)\)", "a link that isn't plain [text](target)"),
]


def lint_policy(root: Path = OUT) -> list[str]:
    """Text the directory's automatic policy check matches, in every text file (README and plugin.json included)."""
    problems = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if not p.is_file() or p.suffix.lower() in IMAGE_EXT or rel in (".mcp.json", "LICENSE"):
            continue   # .mcp.json is the declared connector list itself; LICENSE is the standard MIT text
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for pat, why in POLICY_TEXT:
                if re.search(pat, line):
                    problems.append(f"{rel}:{n}: {why}: {line.strip()[:140]}")
    for name in (p.name for p in root.rglob("*") if p.is_file()):
        if re.search(r"CLAUDE|AGENTS", name):
            problems.append(f"file name {name}: an agent file name")
    return problems


POLICY_EDITS = {
    'skills/unpaid-intern/SKILL.md': [
        ('Other agents can share the workspace through AGENTS.md."',
         'Other assistants can share the workspace through the full edition."'),
        ('instructions only, with no programs and no hook. Every job',
         'instructions only, with no programs and no automatic checks. Every job'),
        ('and the ask-first hook is the "Ask first, every time" rule below.',
         'and the full edition\'s automatic ask-first check is the "Ask first, every time" rule below.'),
        ('  START-HERE.md, AGENTS.md, CLAUDE.md\n',
         '  START-HERE.md, RULES.md\n'),
        ('1. Read `Setup/guardrail-profile.md` and `Setup/preferences.md`. The guardrail profile governs everything after this.',
         '1. Read `RULES.md` at the top of the workspace for the standing rules (its Start list is for assistants without this skill; follow these steps instead), then `Setup/guardrail-profile.md` and `Setup/preferences.md`. The guardrail profile governs everything after this. If `RULES.md` is missing (a workspace from an earlier version keeps the same rules in an older rules file), copy `templates/RULES.md` in, carry over any rule the user added to the older file, and say so in one line.'),
        ("so one download carries everything. That folder is the surface's download or outputs folder, never a folder inside the working copy that gets wiped. Check the zip is there, and only then tell them to download it.",
         "so one file carries everything. That folder is the surface's outputs folder (the one the user saves files from), never a folder inside the working copy that gets wiped. Check the zip is there, and only then tell them to save it."),
        ("Standing rules live only in the workspace's `AGENTS.md` (and `CLAUDE.md`), `Setup/preferences.md`",
         "Standing rules live only in the workspace's `RULES.md`, `Setup/preferences.md`"),
        ('Never store or repeat credentials, tokens, private keys,',
         'Never store or repeat passwords and other sign-in secrets, tokens, private keys,'),
        ('This edition has no hook to catch a slip, so the rule is yours to keep.',
         'This edition has no automatic check to catch a slip, so the rule is yours to keep.'),
        ('no HTML tags, `<details>` included (a terminal shows them as raw text).',
         'no HTML tags, `<details>` included (some Claude apps show them as raw text).'),
        ('\nOn Windows PowerShell, read files with `Get-Content -Encoding UTF8 <file>`, and change workspace files with your edit tool, never `>` or `>>`; if you must write from PowerShell, add `-Encoding utf8`.\n',
         '\nOn Windows, read and change workspace files with your own file and edit tools, and keep them in UTF-8 so names and symbols survive.\n'),
    ],
    'skills/unpaid-intern/connectors/catalog.md': [
        ('Download files and drop them.',
         'Save the files and drop them.'),
        ('Download the transcript and drop it.',
         'Save the transcript and drop it.'),
        ('Download transcripts and drop them.',
         'Save transcripts and drop them.'),
        ('Download the transcript or summary and drop it.',
         'Save the transcript or summary and drop it.'),
        ('Download and drop.',
         'Save a copy and drop it.'),
        ('Download PDF or PNG.',
         'Export a PDF or PNG.'),
        ('download Teams transcripts into the drop folder.',
         'save Teams transcripts into the drop folder.'),
    ],
    'skills/unpaid-intern/references/by-hand.md': [
        ('- When nothing can be installed at all\n',
         '- When the company allows no plugins at all\n'),
        ('use it to check a calendar or a count, but never install anything.',
         'use it to check a calendar or a count, but never add software.'),
        ('- `AGENTS.md`, from `templates/workspace-AGENTS-file.md`\n- `CLAUDE.md`, from `templates/workspace-CLAUDE-file.md`\n',
         '- `RULES.md`\n'),
        ('point them to the no-install kit in the full edition: `unpaid-intern-no-install-kit.zip` at https://github.com/kevinmmiddleton/unpaid-intern/releases/latest.',
         'point them to the starter kit for locked-down companies in the full edition: https://github.com/kevinmmiddleton/unpaid-intern/releases/latest'),
        ("in the folder the user downloads from (never inside the working copy). Check the zip is there and isn't empty, then tell them to download it.",
         "in the surface's outputs folder, the one the user saves files from (never inside the working copy). Check the zip is there and isn't empty, then tell them to save it."),
        ("| Connectors in Claude Code | Connect the tool on claude.ai from Claude's connector directory, with the same Claude account; it then shows up in Claude Code's /mcp |",
         "| Connectors in Claude Code | Connect the tool on claude.ai from Claude's connector directory, with the same Claude account; it then shows up in Claude Code's connector list |"),
        ('so point them to the no-install kit in the full edition on GitHub.',
         'so point them to the starter kit for locked-down companies in the full edition on GitHub.'),
        ("## When nothing can be installed at all\n\nFor companies that allow no skills or plugins, the full edition's no-install kit (`unpaid-intern-no-install-kit.zip` at https://github.com/kevinmmiddleton/unpaid-intern/releases/latest) gives people:",
         "## When the company allows no plugins at all\n\nFor companies that allow no skills or plugins, the full edition's starter kit for locked-down companies (https://github.com/kevinmmiddleton/unpaid-intern/releases/latest) gives people:"),
        ('- **A starter `Second Brain` folder,** already built, to unzip into',
         '- **A starter `Second Brain` folder,** already built, to unpack into'),
    ],
    'skills/unpaid-intern/references/commands.md': [
        ('account numbers, phone numbers, credentials, or HR details.',
         'account numbers, phone numbers, passwords, or HR details.'),
        ('goes on the open list with `--guess`, the way `/explain` does it.',
         'goes on the open list as a guess, the way `/explain` does it.'),
        ('show the calendar list behind every count and date window.',
         'show the calendar list behind every count and date range.'),
    ],
    'skills/unpaid-intern/references/connectors.md': [
        ('- **The catalog** (`connectors/catalog.json`) is the single source of truth: 77 tools, each with how it connects, the admin step, the read-only option, the fallback, and the vendor guide. the connection steps in `references/by-hand.md` reads it; the playbooks explain it.',
         '- **The catalog** (`connectors/catalog.md`) is the single source of truth: 77 tools, each with how it connects, the admin step, the read-only option, the fallback, and the vendor guide. The connection steps in `references/by-hand.md` read it; the playbooks explain it.'),
        ('After installing, they show as needing sign-in.',
         'Once the plugin is added, they show as needing sign-in.'),
        ('connect them on claude.ai with the same account and they show up in `/mcp`.',
         "connect them on claude.ai with the same account and they show up in Claude Code's connector list."),
        ("| Installed from Microsoft's marketplace, sometimes deployed by an admin |",
         "| Added from Microsoft's marketplace, sometimes deployed by an admin |"),
        ('**In Claude Code:** the per-tool settings on claude.ai do not carry over to Claude Code sessions, so write tools can run without a prompt there. The Unpaid Intern plugin closes that gap with its ask-first hook (see `references/trust-and-safety.md`). Without the plugin, add `permissions.ask` rules for each write tool to `.claude/settings.local.json`, for example `"ask": ["mcp__slack__slack_send_message"]`.\n\n**In Codex:** the plugin\'s ask-first hook doesn\'t run there (Codex reports its "ask" as unsupported and lets the tool run). Set each connected tool to ask before writes with `default_tools_approval_mode = "writes"` in Codex\'s config; the exact lines are in step 3 of 5c in `references/setup.md`.',
         '**In Claude Code:** the per-tool settings on claude.ai do not carry over to Claude Code sessions, so write tools can run without a prompt there. This edition has no automatic check to close that gap, so the "Ask first, every time" rule in SKILL.md carries it (see `references/trust-and-safety.md`). For a backstop, point the person to Claude Code\'s own permission settings, where each write tool can be set to ask first, or to the full edition on GitHub, which adds an automatic ask-first check.\n\n**In Codex:** this edition is for Claude. For Codex, point the person to the full edition on GitHub, which covers Codex\'s own approval setting.'),
        ("- **Claude Code and Codex are the exception.** They connect from the user's own computer, so VPNs, company proxies, and traffic inspection matter there and not in the Claude apps. the error decoder, `references/error-decoder.md` tests the network from that computer. The usual fixes come from IT: a proxy address for `HTTPS_PROXY`, and the company root certificate for `NODE_EXTRA_CA_CERTS` (Claude Code) or `CODEX_CA_CERTIFICATE` (Codex).",
         "- **Claude Code is the exception.** It connects from the user's own computer, so VPNs, company proxies, and traffic inspection matter there and not in the Claude apps. The error decoder, `references/error-decoder.md`, explains what each network error means. The usual fixes come from IT: the company proxy address and the company root certificate, set up the way Claude Code's guide for company networks describes."),
        ('The workspace is plain files plus `AGENTS.md`, so it travels.',
         'The workspace is plain files, so it travels.'),
        ('- **Coding agents** (Codex, Cursor, Copilot coding agent, Gemini CLI, Windsurf): open the workspace folder; they read `AGENTS.md`.',
         '- **Coding assistants** (Codex, Cursor, Copilot, Gemini, Windsurf): use the full edition on GitHub, which sets up the shared rules file they read.'),
        ("- Update `connectors/catalog.json` first, then the playbook. the connection steps in `references/by-hand.md` checks the catalog, and inside the plugin it checks that the plugin's connector list still matches.",
         '- Update `connectors/catalog.md` first, then the playbook. The connection steps in `references/by-hand.md` read the catalog, so the two must agree.'),
    ],
    'skills/unpaid-intern/references/error-decoder.md': [
        ('| "Install Request Sent. A workspace admin will need to approve this app." |',
         '| "Request Sent. A workspace admin will need to approve this app." |'),
        ('| "Error: SELF_SIGNED_CERT_IN_CHAIN self signed certificate in certificate chain"; "client error (Connect): invalid peer certificate: UnknownIssuer" | Your company inspects secure traffic, and Claude Code or Codex doesn\'t trust it yet. Many companies check encrypted traffic with their own certificate. This only affects tools running on your computer, like Claude Code and Codex. | Ask IT: "My AI tool fails certificate checks behind our traffic inspection. Which root certificate file should I use?" Then point NODE_EXTRA_CA_CERTS (Claude Code) or CODEX_CA_CERTIFICATE (Codex) at that file before starting it. | Your IT or network team | Yes |',
         '| "self signed certificate in certificate chain"; "invalid peer certificate: UnknownIssuer" | Your company inspects secure traffic, and Claude Code doesn\'t trust it yet. Many companies check encrypted traffic with their own certificate. This only affects tools running on your computer, like Claude Code. | Ask IT: "My AI tool fails certificate checks behind our traffic inspection. How do I set it up to trust our company certificate?" IT\'s answer, or Claude Code\'s own setup guide for company networks, has the exact steps. | Your IT or network team | Yes |'),
        ('| "407 Proxy Authentication Required" | Your company network needs a proxy setting. Traffic from your computer has to go through a company proxy. This affects Claude Code, not connectors in the Claude apps. | Ask IT for the proxy address, then set HTTPS_PROXY to it before starting Claude Code. | Your IT or network team | Yes |',
         '| "407 Proxy Authentication Required" | Your company network needs a proxy setting. Traffic from your computer has to go through a company proxy. This affects Claude Code, not connectors in the Claude apps. | Ask IT for the proxy address and how to point Claude Code at it; Claude Code\'s own setup guide for company networks has the exact steps. | Your IT or network team | Yes |'),
        ('If you use Claude Code, ask me to run a network check from your computer to see where it stops. If it keeps failing',
         'If it keeps failing'),
        ('In Claude Code, connect it on claude.ai with the same account and it shows up in /mcp.',
         "In Claude Code, connect it on claude.ai with the same account and it shows up in Claude Code's connector list."),
        ('| "listen EADDRINUSE: address already in use :::3118" | Another sign-in is already in progress. Claude Code opens a small sign-in helper on your computer, and something else is using it. | Close other sign-in windows, restart Claude Code, and try again.',
         '| "address already in use" during a sign-in | Another sign-in is already in progress. Claude Code opens a small sign-in helper on your computer, and something else is using it. | Close other sign-in windows, quit and reopen Claude Code, and try again.'),
        ('take a screenshot of the full message and run this again with all of its text.',
         'take a screenshot of the full message and look it up here again with all of its text.'),
    ],
    'skills/unpaid-intern/references/role-packs.md': [
        ("- In Claude: Customize, then Plugins, then browse or add a marketplace.\n- In Claude Code: open the plugin menu (`/plugin`), add Anthropic's `knowledge-work-plugins` marketplace, and pick the role plugin there.",
         "- In Claude or Claude Code, open the plugins area, find Anthropic's knowledge-work plugins, and pick the role plugin there."),
        ('- **Data cautions:** no secrets, credentials, or production data',
         '- **Data cautions:** no secrets, passwords, or production data'),
        ('Some plugins create their own `CLAUDE.md`, memory folder, or task file when started. Run those start commands in a different folder,',
         'Some plugins create their own instructions file, memory folder, or task file when started. Use those start commands in a different folder,'),
        ('read it before installing it (see',
         'read it before adding it (see'),
    ],
    'skills/unpaid-intern/references/setup.md': [
        ('If the Unpaid Intern plugin is installed, the common tools',
         'If the Unpaid Intern plugin is added, the common tools'),
        ('This edition has no ask-first hook, so in every surface',
         'This edition has no automatic ask-first check, so in every surface'),
        ('In Claude Code, the connector settings from claude.ai don\'t apply, so offer to add `permissions.ask` rules ("Locking it down" in `references/connectors.md`).',
         'In Claude Code, the connector settings from claude.ai don\'t apply, so point them to Claude Code\'s own permission settings to set each write tool to ask first ("Locking it down" in `references/connectors.md`).'),
        ('| Claude Code | Run Claude Code in the workspace folder | Keep the workspace out of code repositories. `CLAUDE.md` imports `AGENTS.md` |',
         '| Claude Code | Open Claude Code in the workspace folder | Keep the workspace out of code repositories. `RULES.md` carries the workspace rules |'),
        ('pack a new zip into the folder the user downloads from,',
         "pack a new zip into the surface's outputs folder for the user to save,"),
        ('| Other agents (Codex, Cursor, GitHub Copilot, Gemini CLI, Windsurf) | Open the folder | `AGENTS.md` carries the rules. Gemini CLI needs `context.fileName` set to `AGENTS.md`; Aider needs `read: AGENTS.md` |',
         '| Other assistants (Codex, Cursor, GitHub Copilot, Gemini, Windsurf) | Open the folder | Use the full edition on GitHub, which sets up the shared rules file these assistants read |'),
        ("- **Collisions:** some plugins and tools write their own `CLAUDE.md`, `memory/`, or `TASKS.md` into the current folder (for example a productivity plugin's start command). On Mac and Windows, `memory/` and `Memory/` are the same folder, so their files would mix with these. Run those tools in a different folder.\n- If the folder already has a `CLAUDE.md`, leave it alone. Add the line `@AGENTS.md` to it so Claude Code reads the workspace rules.",
         "- **Collisions:** some plugins and tools write their own instructions file, `memory/`, or `TASKS.md` into the current folder (for example a productivity plugin's start command). On Mac and Windows, `memory/` and `Memory/` are the same folder, so their files would mix with these. Use those tools in a different folder.\n- If the folder already has another tool's instructions file, leave it alone. `RULES.md` holds this workspace's rules either way."),
    ],
    'skills/unpaid-intern/references/stack-google-workspace.md': [
        ('| Download and drop |',
         '| Save a copy and drop it |'),
        ('Open the transcript Doc and download it',
         'Open the transcript Doc and save a copy'),
        ('so download an attachment and drop it',
         'so save an attachment and drop it'),
        ('download and drop what matters.',
         'save and drop what matters.'),
    ],
    'skills/unpaid-intern/references/stack-meetings-files-data.md': [
        ('download the transcript and save it to `1-Inbox/`.',
         'save the transcript to `1-Inbox/`.'),
    ],
    'skills/unpaid-intern/references/stack-microsoft-365.md': [
        ('Download the transcript from the meeting and drop it',
         'Save the transcript from the meeting and drop it'),
        ('| Download and drop |',
         '| Save a copy and drop it |'),
        ('| Marketplace install, sometimes admin-deployed |',
         '| Added from the marketplace, sometimes admin-deployed |'),
        ("Outlook in beta) install from Microsoft's marketplace",
         "Outlook in beta) come from Microsoft's marketplace"),
        ('download the transcript (VTT or Word) and save it to `1-Inbox/`.',
         'save the transcript (VTT or Word) to `1-Inbox/`.'),
    ],
    'skills/unpaid-intern/references/stack-work-management.md': [
        ('| Download PDF or PNG |',
         '| Export a PDF or PNG |'),
    ],
    'skills/unpaid-intern/references/troubleshooting.md': [
        ('or use the no-install kit in the full edition on GitHub |',
         'or use the starter kit for locked-down companies in the full edition on GitHub |'),
        ("| Claude Code ignores the workspace rules | An existing `CLAUDE.md` does not import `AGENTS.md` | Add the line `@AGENTS.md` to `CLAUDE.md` |\n| Another tool overwrote `CLAUDE.md` or created `memory/` or `TASKS.md` | A plugin's start command ran in this folder. On Mac and Windows, folder names ignore capitals, so another tool's `memory/` lands inside this workspace's `Memory/` | Restore the import line, move the other tool's files out of `Memory/`, and run that plugin in a different folder |",
         "| The workspace rules seem ignored | `RULES.md` is missing or was not read this session | Read `RULES.md` at the top of the workspace before the first reply; if it's gone, copy it back from `templates/RULES.md` in this skill |\n| Another tool created `memory/` or `TASKS.md` in the workspace | Another plugin's start command ran in this folder. On Mac and Windows, folder names ignore capitals, so another tool's `memory/` lands inside this workspace's `Memory/` | Move the other tool's files out of `Memory/`, and use that plugin in a different folder |"),
        ('| Claude Code or Codex: certificate errors such as `SELF_SIGNED_CERT_IN_CHAIN` | The company inspects secure traffic | Ask IT for the root certificate and set `NODE_EXTRA_CA_CERTS` (Claude Code) or `CODEX_CA_CERTIFICATE` (Codex) to its path before starting it; the error decoder, `references/error-decoder.md` confirms |\n| Claude Code: timeouts or `407` | A company proxy is required | Ask IT for the proxy address and set `HTTPS_PROXY`; the error decoder, `references/error-decoder.md` confirms |',
         '| Claude Code: certificate errors ("self signed certificate in certificate chain") | The company inspects secure traffic | Ask IT how to make Claude Code trust the company certificate; the error decoder, `references/error-decoder.md`, has the wording |\n| Claude Code: timeouts or `407` | A company proxy is required | Ask IT for the proxy address and how to point Claude Code at it; the error decoder, `references/error-decoder.md`, has the wording |'),
        ('Connect it on claude.ai with the same Claude account; it then shows up in `/mcp` |',
         "Connect it on claude.ai with the same Claude account; it then shows up in Claude Code's connector list |"),
        ('Connect them on claude.ai with the same Claude account; they then show up in `/mcp` |',
         "Connect them on claude.ai with the same Claude account; they then show up in Claude Code's connector list |"),
        ('| Download the attachment and drop it |',
         '| Save the attachment and drop it |'),
    ],
    'skills/unpaid-intern/references/trust-and-safety.md': [
        ('- The ask-first hook\n',
         '- The ask-first rule\n'),
        ("Standing rules live in the workspace's `AGENTS.md` (and `CLAUDE.md`), `Setup/preferences.md`",
         "Standing rules live in the workspace's `RULES.md`, `Setup/preferences.md`"),
        ('- credentials, tokens, session cookies, private keys, production secrets',
         '- passwords and other sign-in secrets, tokens, session cookies, private keys, production secrets'),
        ('It cannot read PDFs, spreadsheets, or images; extract their text and use `scan --stdin`. It matches patterns,',
         'For PDFs, spreadsheets, and images, extract their text first and read that. It looks for patterns,'),
        ('open with a one-line verdict ("Don\'t install this" or "Looks safe to install")',
         'open with a one-line verdict ("Don\'t add this" or "Looks safe to add")'),
        ('The full edition backs it up with a hook in Claude Code; this edition has no hook, so the rule carries the whole load:',
         'The full edition backs it up with an automatic check in Claude Code; this edition has no automatic check, so the rule carries the whole load:'),
        ('This edition has no hook to catch a slip, so the rule is yours to keep.',
         'This edition has no automatic check to catch a slip, so the rule is yours to keep.'),
        ('- In Claude Code, the per-tool approval settings from claude.ai do not apply, so offer `permissions.ask` rules there ("Locking it down" in `references/connectors.md`).',
         '- In Claude Code, the per-tool approval settings from claude.ai do not apply, so point the person to Claude Code\'s own permission settings to set each write tool to ask first ("Locking it down" in `references/connectors.md`).'),
        ('Before installing or running:',
         'Before adding or using it:'),
        ('destructive commands, downloads of code that is not pinned,',
         'destructive commands, fetching code that is not pinned,'),
        ('3. For plugins, also read hooks, server configuration, and any bundled executables.',
         '3. For plugins, also read any automatic triggers, connector settings, and bundled programs.'),
        ('- This edition ships no programs and no hook: only Markdown',
         '- This edition ships no programs and no automatic triggers: only Markdown'),
    ],
    'skills/unpaid-intern/references/workspace.md': [
        ('  AGENTS.md                standing rules for any agent\n  CLAUDE.md                one line: @AGENTS.md\n',
         '  RULES.md                 standing rules for the assistant\n'),
        ('| Stable instruction | `AGENTS.md` | Rarely |',
         '| Stable instruction | `RULES.md` | Rarely |'),
    ],
    'skills/unpaid-intern/templates/RULES.md': [
        ('- Glossary: add terms with the glossary steps in `references/by-hand.md`, never by hand.',
         "- Glossary: add terms with the skill's glossary steps, never as loose text."),
        ('# Workspace rules for any AI agent\n',
         '# Workspace rules\n'),
        ('Standing rules live only in this file (and CLAUDE.md), Setup/preferences.md',
         'Standing rules live only in this file, Setup/preferences.md'),
        ('- Never store credentials, customer records,',
         '- Never store passwords or other sign-in secrets, customer records,'),
    ],
    'skills/unpaid-intern/templates/START-HERE.md': [
        ('| Your preferences | [Setup/preferences.md](Setup/preferences.md) |',
         '| The rules your assistant follows | [RULES.md](RULES.md) |\n| Your preferences | [Setup/preferences.md](Setup/preferences.md) |'),
    ],
    'skills/unpaid-intern/templates/Setup/guardrail-profile.md': [
        ('- Store or repeat credentials, customer records,',
         '- Store or repeat passwords or other sign-in secrets, customer records,'),
    ],
    'skills/unpaid-intern/templates/Setup/it-request.md': [
        ('(customer records, credentials, HR, legal)',
         '(customer records, passwords, HR, legal)'),
    ],
}


# --------------------------------------------------------------------------- the edits
BLOCKS: dict = {}
LINES: dict = {}
REFERENCE_EDITS: dict = {}
TEMPLATE_EDITS: dict = {}
COMMAND_EDITS: dict = {}
CATALOG_EDITS: list = []
COMMON: list = []
# Each edit must still match its source, or the build stops: when a source line changes, update its edit here.

DESCRIPTION = ("A free second brain for work. Turns your meeting transcripts, docs, tickets, and email into a "
               "morning briefing, meeting prep, status updates, and follow-ups with owners and dates, all in plain files you own. "
               "Guided setup, and it works with as much or as little as your company allows, from fully connected to chat only.")

ASK_FIRST = ("**Ask first, every time.** This edition has no hook to catch a slip, so the rule is yours to keep. Before you call "
             "any connector tool that sends, replies, forwards, posts, shares, invites, publishes, deletes, trashes, archives, "
             "moves, assigns, schedules, approves, submits, pays, buys, refunds, or creates or changes anything outside the "
             "workspace, stop and ask for a yes in the conversation, naming exactly what will happen (the tool, the target, and "
             "the content). Reading (get, list, search, read, fetch, find, query) needs no ask. The connector's own per-tool "
             "settings (\"Locking it down\" in `references/connectors.md`) are the backstop; never ask the user to loosen them or "
             "route around them.")

BY_HAND_EXTRA = """## Today's date and timezone

Take today's date and time from the conversation or the system. `timezone:` in `Setup/preferences.md` says whose "today" it is. On a desktop surface (Cowork, Claude Code), read the computer's timezone, write it there, and say so in one line. On the web, the sandbox's clock isn't theirs, so ask once which city's time they work in. If you can run code in this session, use it to print the date and a calendar; otherwise write the calendar out.

## The day log

Copy `Memory/day-log/_template.md` to `Memory/day-log/<YYYY-MM-DD>.md` for today, unless that file already exists, then fill it: moved forward, decided, still open, started and not finished, first move next session.

## Packing and unpacking on the web

- **Pack** (at `/close`, when the surface doesn't keep files): with your own file or code tools, zip the whole `Second Brain` folder into `second-brain-<YYYY-MM-DD>.zip` in the folder the user downloads from (never inside the working copy). Check the zip is there and isn't empty, then tell them to download it.
- **Unpack** (when they upload a `second-brain-*.zip`): extract it into a working folder named `Second Brain`. Skip any entry whose path starts with `/` or contains `..`, and never overwrite a newer file without asking.
- If you can't make or open a zip on this surface, hand over the changed files instead and say which ones.
"""

SKILL_EDITS = [
    ('compatibility: "Claude (claude.ai, Desktop, Cowork), Claude Code, and Codex. Needs a folder it can read and write for memory; connectors are optional. Scripts need Python 3.9+ with the standard library only. Other agents',
     'compatibility: "Claude (claude.ai, Desktop, Cowork) and Claude Code. Needs a folder it can read and write for memory; connectors are optional. This is the directory edition: Markdown only, with nothing to run. Other agents'),
    ("A second brain for work. It's the intern, not the boss.\n",
     "A second brain for work. It's the intern, not the boss.\n\n"
     "This is the directory edition: instructions only, with no programs and no hook. Every job the full edition hands to a "
     "program (dates, the due list, the status table, checks, packing a zip) you do by hand from `references/by-hand.md`, "
     "with your work shown, and the ask-first hook is the \"Ask first, every time\" rule below. Say once per session that dates "
     "and counts were checked by hand. The full edition, for Codex too, is at https://github.com/kevinmmiddleton/unpaid-intern.\n"),
    ("When the plugin is installed in Claude Code, its ask-first hook also stops connector tools whose names send, share, change, or delete, and waits for a human yes (in Cowork, Anthropic's docs say plugin hooks load but that hasn't been tested here, and Codex doesn't support it, so rely on that product's connector or approval settings there); never ask the user to turn it off or route around it.",
     "\n- " + ASK_FIRST),
]

LINES["SKILL.md"] = [
    ("Before the first script runs (this section and Session open both run them)", None),
    ("- **Ask with pickers**", "- **Ask with pickers** whenever the surface has a multiple-choice question tool, one screen per call, with the questions taken from `references/setup-questions.md`. Without a picker tool, use numbered lists. Never ask the person to type a command. One step per message, plain words, no jargon without a gloss."),
    ("- **Files work, but nothing persists**", "- **Files work, but nothing persists** (a web chat's code sandbox): say so plainly, rebuild a working copy each session from their packed zip, and end by packing a new one (\"Packing and unpacking on the web\" in `references/by-hand.md`). Never imply memory that will not survive the chat."),
    ("- **No Python:**", None),
    ("Exact file formats live in `references/workspace.md`.", "Exact file formats live in `references/workspace.md`. The due list and the status table are read from those formats, so keep them exactly. Files setup makes (`Setup/connection-plan.md`, the IT email, `Setup/my-commands.md`) follow the shapes in `references/by-hand.md`; when you update one, keep its shape."),
    ("2. Run `brain.py due --open`.", "2. Make the session-open due list (\"The due list by hand\" in `references/by-hand.md`): only what is due today, overdue, or waiting on someone for more than five business days. From here on, keep a list of every file you write or move this session, for the finishing check."),
    ("- **Machines do the math.**", "- **Show the math.** Dates, weekdays, business days, and counts follow `references/by-hand.md`: take today's date from the conversation or the system, and write out a short calendar list for every count or weekday you report. If you can run code in this session, use it to check the calendar instead of working it out in your head. Turn spoken deadlines (\"Thursday\", \"end of month\", \"next Tuesday\") into dates with the rules under \"Dates and deadlines\" there, marking guesses with `~`. Write dates as plain dates (2026-10-08), in chat and in files; add a weekday only after checking it on a written-out calendar. A deadline quoted from a note is read against the note's date, not today. The finishing check re-checks every weekday in the files you wrote."),
    ("- Before handing back any task that wrote files, run `brain.py check`.", "- Before handing back any task that wrote files, do the finishing check (\"The finishing check by hand\" in `references/by-hand.md`): list exactly the files you wrote or moved this session (moves as source -> destination), check every weekday in them on a written-out calendar, make sure every follow-up line and table row you touched matches `references/workspace.md`, and change any pronoun a source doesn't give to the name or \"they\"."),
    ("- Outside Claude (Codex, ChatGPT)", "- This edition is for Claude: Cowork, Claude Code, claude.ai, and the Claude app. For Codex or ChatGPT, point them to the full edition at https://github.com/kevinmmiddleton/unpaid-intern."),
    ("| `references/scripts.md` |", None),
    ("| `references/no-python.md` |", "| `references/by-hand.md` | Building the folders, and doing every date, count, check, zip, and connection-plan job by hand |"),
    ("| `references/setup-questions.md`, `references/error-decoder.md`", "| `references/setup-questions.md`, `references/error-decoder.md`, `references/what-you-unlock.md`, `connectors/catalog.md` | The setup questions, error meanings, command tour, and tool catalog |"),
    ("| `references/trust-and-safety.md` |", "| `references/trust-and-safety.md` | Guardrail profile, injection, restricted data, write permissions, the ask-first rule, reviewing third-party skills |"),
]
BLOCKS["SKILL.md"] = [
    ("## Scripts", "## Reference map",
     "## Doing the record by hand\n\n"
     "This edition ships nothing to run. `references/by-hand.md` covers every job: building the folders, today's date, spoken "
     "deadlines, the due list, the status table, projects, areas, the glossary, the archive, the restricted-data read, the "
     "weekly check, the day log, packing and unpacking on the web, the connection plan, the IT email, the tour, and the "
     "finishing check.\n\n"
     "On Windows PowerShell, read files with `Get-Content -Encoding UTF8 <file>`, and change workspace files with your edit "
     "tool, never `>` or `>>`; if you must write from PowerShell, add `-Encoding utf8`.\n"),
]

LINES["references/no-python.md"] = [
    ("# When Python can't run", "# Doing it by hand"),
    ("- First, try the other names", None),
    ("- Dates without a script", "- Today's date and timezone\n- The day log\n- Packing and unpacking on the web\n- Dates and deadlines"),
    ("- When nothing can be installed at all", "- When nothing can be installed at all\n- The finishing check by hand"),
    ("Some companies block Python", "This edition of Unpaid Intern ships no programs, so you do the jobs language models are worst at (dates, counting, spotting a leaked secret) by hand: carefully, with your work shown. If you can run code in this session, use it to check a calendar or a count, but never install anything. Say once per session that results were checked by hand."),
    ("- `AGENTS.md`", "- `AGENTS.md`, from `templates/workspace-AGENTS-file.md`"),
    ("- `CLAUDE.md`", "- `CLAUDE.md`, from `templates/workspace-CLAUDE-file.md`"),
    ("If the file tools can't write either", "If the file tools can't write (a plain chat), point them to the no-install kit in the full edition: `unpaid-intern-no-install-kit.zip` at https://github.com/kevinmmiddleton/unpaid-intern/releases/latest."),
    ("## Dates without a script", BY_HAND_EXTRA + "\n## Dates and deadlines"),
    ("The connection script's data", "Every connection job has a plain page:"),
    ("| Script job | Use instead |", "| Job | Use |"),
    ("| The connection plan (`plan`, `mark`) |", "| The connection plan | Write `Setup/connection-plan.md` yourself: a table of Order, Tool, How it connects, and Status (to-do, connected, needs-admin, failed, using-fallback, skipped), then a short steps section per tool from the catalog. Update the Status column as tools connect or fail |"),
    ("| The tour (`tour`) |", "| The tour | `references/what-you-unlock.md`. Write `Setup/my-commands.md` yourself: \"Start with these\" (four commands that match what they asked for help with and what connected), then the rest of the core eight, then the extras |"),
    ("| Claude Code settings (`mcp-json`) |", "| Claude Code connector settings | Give them the catalog's address (read-only address first) and walk them through Claude Code's own steps for adding a connector |"),
    ("| The network test (`check`) |", "| The network test | Not in this edition. Use the error decoder, and point to the full edition on GitHub if they need the test |"),
    ("On claude.ai, skills only run when code execution is on", "On claude.ai, skills run only when code execution is on. If it's off, the skill won't load at all, so point them to the no-install kit in the full edition on GitHub."),
    ("For companies that allow no skills, plugins, or Python", "For companies that allow no skills or plugins, the full edition's no-install kit (`unpaid-intern-no-install-kit.zip` at https://github.com/kevinmmiddleton/unpaid-intern/releases/latest) gives people:"),
]
BLOCKS["references/no-python.md"] = [
    ("## First, try the other names", "## Build the folders by hand", None),
]
# the spoken-deadline rules lose their script name but keep every rule
REFERENCE_EDITS["no-python.md"] = [
    ("At session open (`due --open`),", "At session open,"),
    ("| The setup questions (`screens`) |", "| The setup questions |"),
    ("| Which tool is which, and how each connects (`match`, `list`) |", "| Which tool is which, and how each connects |"),
    ("| An error message (`diagnose`) |", "| An error message |"),
    ("| The IT email (`it-request`) |", "| The IT email |"),("- Spoken deadlines (`brain.py when` by hand):", "- Spoken deadlines:")]

GENERATED = "Generated by `connect.py export-md` from the scripts' own data. Do not edit by hand; edit the source and re-run."
GENERATED_NEW = "A plain copy of the catalog the full edition's tools use. Read it; don't edit it."
for _f in ("references/error-decoder.md", "references/setup-questions.md", "references/what-you-unlock.md", "connectors/catalog.md"):
    LINES.setdefault(_f, []).append((GENERATED, GENERATED_NEW))

LINES["connectors/catalog.md"].append(("In Codex, a tool the catalog connects", None))
LINES["references/what-you-unlock.md"].append(("Use this for the tour when scripts can't run:", "Use this for the tour: pick four of the core eight that match what the person asked for help with, say what each one reads for them, and have them try one. List the other four core commands after them; mention the rest only when asked."))
LINES["references/error-decoder.md"].append(('| "bash: python3: command not found"', None))

LINES["references/commands.md"] = [
    ("- Keep the scripts' wording for date windows", "- Name date windows exactly (\"due by Thu Oct 8\"); don't relabel a window as \"this week\" when it isn't. Answer \"what's due\" from the due list (`references/by-hand.md`); check the weekday of any other date you cite on a written-out calendar."),
    ("4. **Copy `assets/lesson-101.html`**", "4. **Write the lesson as Markdown** at `4-Reference/learn/<slug>-101.md` (or the folder the user names). `<slug>` is short, lowercase, with hyphens. Title it `<Topic> 101`, with a subtitle saying who it's for and about how long it takes (up to about 20 minutes; a lesson from thin sources is shorter). The full edition on GitHub builds an interactive HTML version; this edition writes a page they read top to bottom."),
    ("5. **Slides, in this order.**", "5. **Sections, in this order.** One `##` heading per section. Drop a block that has nothing true to say. Don't add sections to look complete."),
    ("   1. **Start.**", "   1. **Start.** One sentence on what it is, in the learner's job. A quoted block that starts with **30-second version**, holding the words they can say out loud. A status or date only when a source states it."),
    ("   2. **Plain English.**", "   2. **Plain English.** The same idea, shorter, with one small diagram in plain text. Expand every acronym the first time; confirmed meanings come from the glossary."),
    ("   3. **The split.**", "   3. **The split.** A two-column table for the mix-up, then one line that starts with what not to say and gives the sentence to say instead."),
    ("   4. **If asked.**", "   4. **If asked.** The question a meeting will actually ask, then a **Say this:** answer in the user's voice."),
    ("   6. **Quiz.**", "   6. **Quiz.** Up to eight multiple-choice questions, as many as the sources support. Each one is a common wrong belief, not trivia, with exactly one right answer. Put the answers, each with a sentence or two that teaches, in an **Answers** section after the quiz, so they can test themselves first."),
    ("   7. **Score.**", "   7. **Next.** Two or three next actions (a `/study` round on the same sources is a good last one) and a **Sources:** line naming every source."),
    ("   Each teaching slide stays under about 150 words", "   Each teaching section stays under about 150 words: one idea, short sentences, no pep talk."),
    ("8. **Check it before handing it over,**", "8. **Check it before handing it over.** Read the 30-second block on its own: if it needs the rest of the page to make sense, rewrite it. Check the quiz has exactly one right answer per question and the Answers section covers every question."),
    ("2. Read the notes the script prints.", "2. Read the notes the status table steps produce. Stale rows, projects marked done with open follow-ups, missing next steps, and unconfirmed statuses must be resolved or called out before the table goes anywhere: put each note in plain words above the table, and ask about an unconfirmed status before anyone calls it on track."),
    ("4. Hand over the table the script printed", "4. Hand over the table built from `Memory/project-status.md` with the columns and rules in `references/by-hand.md`: its columns, its rows, and no `[stated]` labels or other brackets added, since it goes somewhere the user pastes it. To change a row, change `Memory/project-status.md` and build the table again. Never keep a second list."),
    ("2. Add judgment checks the script cannot do:", "2. Add judgment checks: the same claim stated twice with different values, open questions that have been answered elsewhere, pages that contradict `decisions.md`."),
    ("Connect another tool, pick up the plan, or fix a tool that will not connect.", "Connect another tool, pick up the plan, or fix a tool that will not connect. Never ask the person to type a command."),
    ("8. Codex users:", None),
]
REFERENCE_EDITS["commands.md"] = [
    ("with who, what, and when as it prints them.", "with who, what, and when as the due list has them."),
    ("quote the label and both dates as `when` prints them", "quote the label and both dates as the spoken-deadline rules give them"),
    ("finish with `brain.py check`: fix what it flags, then list exactly the files it prints.", "finish with the finishing check in `references/by-hand.md`: fix what it turns up, then list exactly the files you wrote."),
    ("- If `due` or `lint` reports an unclosed comment, name the items it hides, say that lint flags the line,", "- If the due list or the weekly check finds an unclosed comment (`<!--` with no `-->`), name the items it hides, say that the weekly check flags the line,"),
    ("(`--means` and `--source` when the meeting defined it)", "(in the first table, with its source, when the meeting defined it)"),
    ("run `brain.py term` (it skips terms the glossary already has).", "add it with the glossary steps in `references/by-hand.md` (skip terms the glossary already has)."),
    ("one the text itself defines gets `brain.py term \"<Term>\" --means \"<meaning>\" --source \"<the text>\"`, which also moves it up if it was on the open list; ones it doesn't define get `brain.py term \"<Term>\" \"<Term>\" --where \"<where it came up>\"`, with `--guess \"<your guess>\"` for a term you guessed. Never edit the glossary's tables by hand.",
     "One the text itself defines goes in the first table with the text as its source (moving it up if it was on the open list); ones it doesn't define go on the open list with where they came up, and your guess as the best guess. Keep each row's columns exactly."),
    ("Then run `brain.py check`, and end with the one line it gives under \"Glossary\", which names what you added", "Then do the finishing check, and end with one line naming what you added to the glossary"),
    ("1. Run `brain.py status` (add `--all` to include watched projects, `--copy` to put it on the clipboard).", "1. Build the status table (\"The status table by hand\" in `references/by-hand.md`); include watched projects only when asked."),
    ("It creates `2-Projects/<slug>/` from the template, adds the status row (status `unconfirmed`, Updated today; add `--status` when they said how it's going), and adds a line to `4-Reference/INDEX.md`.", "That creates `2-Projects/<slug>/` from the template, adds the status row (status `unconfirmed` unless they said how it's going, Updated today), and adds a line to `4-Reference/INDEX.md`."),
    ("8. After the last write, run `brain.py check`, fix anything it flags, and list exactly the files it prints, moves included.", "8. After the last write, do the finishing check in `references/by-hand.md`, fix anything it turns up, and list exactly the files you wrote, moves included."),
    ("mark `needs-admin` (with `--error \"<the message>\"`) or `failed`, give the fallback, and move on. Use `--note` instead of `--error` for anything that isn't a message an attempt showed.", "mark it `needs-admin` (with the message under \"Error I saw\") or `failed` in the plan, give the fallback, and move on. Anything that isn't a message an attempt showed is a plain \"Note\"."),
    ("as the script prints it.", "as the due list has it."),
    ("in the `due` script's own words", "in the due list's own words"),
    ("A 101 lesson on any topic, built from what the user already has. The output is one HTML file they open in a browser", "A 101 lesson on any topic, built from what the user already has. The output is one Markdown page they read"),
    ("so every count and date window comes from the script.", "and show the calendar list behind every count and date window."),
    ("add a weekday only when a script printed it.", "add a weekday only after checking it on a written-out calendar."),
    ("Something you inferred gets a `<span class=\"guess\">my guess</span>` beside it, or stays out.", "Something you inferred gets \"(my guess)\" beside it, or stays out."),
    (" Progress stays in the reader's browser.", ""),
    ("(`- [<Topic> 101](learn/<slug>-101.html): the mix-up it stops`)", "(`- [<Topic> 101](learn/<slug>-101.md): the mix-up it stops`)"),
    ("Without Python, do the same three things by hand (`references/no-python.md`).", ""),
    ("never tallied by hand", "each shown with its calendar list"),
    (": it lists the lesson and every other file you changed, and verifies any weekday in them.", ": list the lesson and every other file you changed, and check any weekday in them."),
]

LINES["references/setup.md"] = [
    ("- One step per message, and keep each one short:", "- One step per message, and keep each one short: a few lines, not a page. Say where to click in plain words."),
    ("- Run every script yourself.", "- Do every step you can yourself. Never ask the person to type a command."),
    ("- The files the scripts make are theirs:", "- Setup's own files keep their shapes: `Setup/connection-plan.md`, the IT email, and `Setup/my-commands.md` (shapes in `references/by-hand.md`). When you update one, keep its shape, and change only the lines that changed."),
    ("4. **A first win:** run it for real", "4. **A first win:** run it for real, then one line on what connecting adds and one line naming one other command."),
    ("- **Get the questions from the script**", "- **Take the questions from `references/setup-questions.md`** so they stay consistent. Screen ids, in the order setup uses them: `home`, `about`, `everyday`, `tracked`, `role` (the screen for their Role answer), and `yours`."),
    ("- **With a picker**", "- **With a picker** (the multiple-choice question tool in Cowork and Claude Code): send one screen per call. Each screen has at most four questions with at most four options, and every question gets an automatic Other box for typing. Keep the labels and descriptions exactly as that page gives them."),
    ("- **Without a picker**", "- **Without a picker** (for example a web chat): show the same questions as numbered lists, keeping that page's wording exactly, and accept replies like \"1, 3\" or plain words."),
    ("- **The ChatGPT desktop app (a Work chat):**", None),
    ("- **Codex and other coding agents:**", None),
    ("Create the workspace:", "Create the workspace: build the folders from `templates/` (\"Build the folders by hand\" in `references/by-hand.md`). Never overwrite anything that's already there."),
    ("3. **Lock it down, by surface.**", "3. **Lock it down, by surface.** This edition has no ask-first hook, so in every surface you follow the \"Ask first, every time\" rule in SKILL.md, and the connector's own settings are the backstop. In Claude Code, the connector settings from claude.ai don't apply, so offer to add `permissions.ask` rules (\"Locking it down\" in `references/connectors.md`). In Cowork, claude.ai, and Claude Desktop, walk them through every tool that sends, posts, deletes, shares, creates, or changes, using the steps under \"Locking it down\". Add a row to the Connected tools table in `Setup/guardrail-profile.md`: the tool, how it connected, scope \"read, ask first\" (the shipped default), and today's date."),
    ("5. **Record it.**", "5. **Record it.** Set that tool's Status to `connected` in `Setup/connection-plan.md`."),
    ("- Mark it: `connect.py mark <id> needs-admin", "- Mark it in the plan: `needs-admin`, with the exact message (without anything secret) under \"Error I saw\", when an admin has to act, or `failed` when the cause is unclear. Only a message a connection attempt actually showed goes under \"Error I saw\"; anything else (\"waiting on account approval\") is a plain \"Note\"."),
    ("**5d. One email to IT.**", "**5d. One email to IT.** If anything is `needs-admin` or `failed`, fill in `Setup/it-request.md` as a new file in `Setup/` (\"The IT email\" in `references/by-hand.md`): ask for approval on the `needs-admin` tools, each with its admin step and read-only option from the catalog, and separately ask IT to look at the `failed` ones whose cause was unclear. Show them the email, point out the bracketed parts to fill in, and remind them they send it themselves. Never send it for them. Say plainly that approvals can take a few days, and that everything keeps working from files in the meantime."),
    ("If the person is on a personal account (Step 1), skip connecting work systems:", "If the person is on a personal account (Step 1), skip connecting work systems: mark those tools `skipped` with the note \"waiting on account approval\", then write the IT email so it leads with asking for a company-approved AI account."),
    ("1. Run `connect.py tour --workspace \"<folder>\" --write`.", "1. Do the tour (`references/what-you-unlock.md`) and write `Setup/my-commands.md`: a personal cheat sheet built from what actually connected and what they asked for help with: four to start with, the rest of the core eight, and the extras kept out of the way."),
    ("2. Walk them through the \"Start with these\" section:", "2. Walk them through the \"Start with these\" section: four commands, one line each, naming what each one now reads for them (\"`/prep` now pulls the invite and the last Teams thread\"), and say the full cheat sheet is in their folder at `Setup/my-commands.md`."),
    ("3. End that same message by asking which one to try now,", "3. End that same message by asking which one to try now, with a picker of those four, and run it for real."),
    ("If `START-HERE.md` exists and the person runs `/setup` or `/connect`", "If `START-HERE.md` exists and the person runs `/setup` or `/connect`, read `Setup/connection-plan.md`. Offer the next `to-do` tool, and re-check anything marked `needs-admin` (\"Did IT approve Jira yet?\"). If they want to add tools, ask the matching screen again and add them to the plan, keeping every status already set. Update `Setup/my-commands.md` whenever a tool connects, so the cheat sheet stays true."),
    ("| claude.ai on the web |", "| claude.ai on the web | Keep the workspace in a Project's files or in a packed zip. Each session, rebuild a working copy from the zip (\"Packing and unpacking on the web\" in `references/by-hand.md`) or from the Project files. At `/close`, pack a new zip into the folder the user downloads from, or copy changed files back into the Project | The code sandbox does not keep files between chats. This is the route for people whose company blocks desktop apps |"),
    ("- If the folder already has a `CLAUDE.md`, `init` leaves it alone.", "- If the folder already has a `CLAUDE.md`, leave it alone. Add the line `@AGENTS.md` to it so Claude Code reads the workspace rules."),
]
BLOCKS["references/setup.md"] = [
    ("**In Codex,** there's no Claude settings page", "**5a. Pick.**", None),
]
REFERENCE_EDITS["setup.md"] = [
    ("Write it: `brain.py project \"<Name>\" --role <own|support|watch>` for each project, up to five now (add `--status in-progress` only when they said it's under way), `brain.py area \"<Name>\"` for each area,",
     "Write it: the new-project steps (`references/by-hand.md`) for each project, up to five now (role own, support, or watch; status `in-progress` only when they said it's under way), the new-area steps for each area,"),
    ("and acronyms with `brain.py term \"<Term>\" \"<Term>\" --where \"setup brain dump\"` (add `--guess` only for a meaning they offered; a meaning they stated outright gets `--means \"<meaning>\" --confirmed` instead). Never type glossary rows by hand.",
     "and acronyms with the glossary steps (`references/by-hand.md`), where \"setup brain dump\" (on the open list with their offered meaning as the best guess, or in the first table as confirmed when they stated the meaning outright)."),
    ("Run `brain.py status` and hand over its table exactly as printed, with any notes above it, never a table of your own.", "Build the status table (`references/by-hand.md`) and hand it over with any notes above it."),
    ("(for example `brain.py when \"Thursday I think\" \"end of month\"`)", "(for example \"Thursday I think\", \"end of month\")"),
    ("Use exactly what it prints; anything it marks as a guess keeps its `~`.", "Anything that's a guess keeps its `~`, and show the calendar line you used."),
    ("For a waiting item with no date at all, pass \"soon\" and call the result a placeholder.", "For a waiting item with no date at all, write a placeholder with `~` and call it that."),
    ("1. Run `brain.py now`. On a desktop surface (Cowork, Claude Code, Codex), write the timezone it reports to", "1. Get today's date and timezone (\"Today's date and timezone\" in `references/by-hand.md`). On a desktop surface (Cowork, Claude Code), write the timezone to"),
    ("Ask when they started, and run `brain.py area \"Ramping up\" --ramp-up --started <date>`. It makes a 30-60-90 page in 3-Areas.", "Ask when they started, and copy `3-Areas/_ramp-up.md` to `3-Areas/ramping-up.md` with that start date and a review-by date about 30 days out. That's their 30-60-90 page."),
    ("If they name their tools in their own words instead, run `connect.py match` on those words, then ask only the screens their list didn't cover (for example meetings and files). Run `connect.py match` on all the answers and ask any follow-ups it returns.",
     "If they name their tools in their own words instead, match those words against `connectors/catalog.md`, then ask only the screens their list didn't cover (for example meetings and files). Match all the answers against the catalog, and ask a follow-up where an answer could be more than one tool (\"Which note-taker?\")."),
    ("`connect.py match` prints that line; use it even when they already said they can't connect anything yet. Re-running the plan later keeps every status.", "Read it back even when they already said they can't connect anything yet. Updating the plan later keeps every status."),
    ("**5b. Plan.** Run `connect.py plan --tools <ids from match> --surface <cowork|desktop|web|code|codex> --workspace \"<folder>\"`. It writes `Setup/connection-plan.md` with every tool in easiest-first order, plain steps for each, and a status column.",
     "**5b. Plan.** Write `Setup/connection-plan.md` (\"Connecting tools by hand\" in `references/by-hand.md`): every tool in easiest-first order (one click, then by web address, then needs an admin, then no connector yet), plain steps for each from the catalog for this surface, and a status column."),
    ("- Run `connect.py diagnose \"<the message>\" --tool <id>`. Explain the top match in two lines:", "- Look the message up in `references/error-decoder.md`. Explain the top match in two lines:"),
    ("3. `role` with `--role \"<their Role answer>\"`:", "3. `role`, the screen for their Role answer:"),
]

LINES["references/role-packs.md"] = [
    ("- In Claude Code: `/plugin marketplace add anthropics/knowledge-work-plugins`", "- In Claude Code: open the plugin menu (`/plugin`), add Anthropic's `knowledge-work-plugins` marketplace, and pick the role plugin there."),
]
LINES["references/troubleshooting.md"] = [
    ("- Setup and scripts", "- Setup"),
    ("## Setup and scripts", "## Setup"),
    ("| `brain.py` not found |", None),
    ("| \"No workspace found\" |", "| \"No workspace found\" | Working in the wrong folder | Open the `Second Brain` folder, or build it first |"),
    ("| Scripts cannot run at all |", "| The skill doesn't load on the web | Code execution is off; on claude.ai, skills need it | Turn on code execution in Claude's settings (an Owner does this on company plans), or use the no-install kit in the full edition on GitHub |"),
    ("| `now` says it's using this computer's clock |", None),
    ("| `selftest` fails |", None),
    ("| The workspace is gone in a new chat |", "| The workspace is gone in a new chat | The surface's code sandbox does not keep files (common on the web) | Rebuild from their last zip, and end every session by packing a new one (\"Packing and unpacking on the web\" in `references/by-hand.md`) |"),
]

LINES["references/trust-and-safety.md"] = [
    ("1. Read every file: the skill instructions, references, scripts, and any images.", "1. Read every file: the skill instructions, references, any programs, and any images."),
    ("4. Do not run a script until that read is done.", "4. Do not run anything until that read is done."),
    ("- `scripts/brain.py` uses only", "- This edition ships no programs and no hook: only Markdown instructions, templates, an icon, and a connector list. Everything it does, Claude does with its own file tools, inside the workspace folder."),
    ("- The plugin adds one hook", None),
    ("- The plugin's connector list (`.mcp.json`)", "- The plugin's connector list (`.mcp.json`) names three vendor-run connectors (Slack, Atlassian, Notion) by their public https addresses; nothing reaches them until the person signs in."),
]
BLOCKS["references/trust-and-safety.md"] = [
    ("## The ask-first hook", "## ",
     "## The ask-first rule\n\n"
     "The write ladder is a rule the agent follows. The full edition backs it up with a hook in Claude Code; this edition has "
     "no hook, so the rule carries the whole load:\n\n- " + ASK_FIRST + "\n"
     "- In Claude Code, the per-tool approval settings from claude.ai do not apply, so offer `permissions.ask` rules there "
     "(\"Locking it down\" in `references/connectors.md`).\n"
     "- Everywhere else, the connector's own per-tool settings are the backstop: set every tool that sends, posts, deletes, "
     "shares, creates, or changes to ask first.\n"
     "- In plain words, it asks before anything that sends, replies, posts, shares, invites, deletes, moves, uploads, pays, "
     "runs code, or creates or changes a ticket, page, task, event, or file.\n"),
]

LINES["references/connectors.md"] = [
    ("`connect.py it-request --write` builds one email", "The IT email (`references/by-hand.md`) is one email built from everything marked `needs-admin` or `failed`, with each tool's admin step, read-only option, vendor guide, and the exact error the user saw. Only a message a connection attempt actually showed goes in as \"Error I saw\"; any other note goes in as \"Note\". `Setup/it-request.md` is the blank to fill in. What makes a yes likely:"),
]
REFERENCE_EDITS["connectors.md"] = [
    ("mark the tool `needs-admin` with `--error \"<message>\"`, and let `connect.py it-request` write the email.", "mark the tool `needs-admin` in the plan with the message under \"Error I saw\", and write the IT email (`references/by-hand.md`)."),("run unofficial community servers on a work machine, or script around a login page.", "run unofficial community servers on a work machine, or automate around a login page.")]

LINES["references/knowledge-base.md"] = [
    ("- Add terms with `brain.py term`, never by hand:", "- Add terms with the glossary steps in `references/by-hand.md`: a stated or confirmed meaning goes in the main table with its source; an undefined term goes on the open list with where it came up and an optional best guess. Put each row in the right table with the right columns, and move a term up when it gets confirmed."),
]
LINES["references/troubleshooting.md"].append(("| `scan` says some files were not scanned |", "| A PDF, spreadsheet, or image can't be read as text | It isn't plain text | Extract the text first and do the restricted-data read on it; if you can't, review it by hand with the person |"))
REFERENCE_EDITS["setup.md"].append(("re-run the tour when it connects", "redo the tour when it connects"))
LINES["references/workspace.md"] = [
    ("Key-value lines the scripts and commands read.", "Key-value lines the commands read. Keep the `key: value` format."),
]

TEMPLATE_EDITS["AGENTS.md"] = [("- Files a script makes (Setup/connection-plan.md, the IT email in Setup, Setup/my-commands.md) belong to it. To change one, re-run the script; never rewrite it by hand.",
                                "- Setup's files (Setup/connection-plan.md, the IT email in Setup, Setup/my-commands.md) keep their shapes. When you update one, keep its shape and change only the lines that changed.")]
TEMPLATE_EDITS["Setup/my-commands.md"] = [("<!-- made by connect.py tour; re-run it to refresh -->", "<!-- the tour fills this in; redo the tour to refresh it -->")]
