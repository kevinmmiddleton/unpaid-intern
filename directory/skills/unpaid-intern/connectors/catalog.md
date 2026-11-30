# Connector catalog

Contents

- Mail, calendar, and office suites
- Chat
- Meetings and transcripts
- Files
- Trackers
- Docs and wikis
- Work management
- CRM
- Support desks
- Sales tools
- Design and whiteboards
- Product analytics
- Engineering
- Data and dashboards
- Marketing
- People and recruiting
- Finance and contracts
- Automation bridges

A plain copy of the catalog the full edition's tools use. Read it; don't edit it.

Checked 2026-10-04. Checked against vendor and Anthropic documentation in October 2026. Prefer Claude's connector directory. Entries with an empty url are matched to Claude's directory by name, the same way Anthropic's own plugins do it.

How it connects: **One click**: In Claude's connector directory. Find it, click Connect, and sign in with your work login. Some need an admin's approval the first time. **Add by web address**: Not in the directory. Added by web address as a custom connector. On company Claude plans an Owner usually adds it. **IT sets it up**: Your IT or tool admin has to set it up first. Use the fallback until then. **Needs a key**: Needs a key from the tool, not just your login. Usually an admin request. **No connector yet**: No connector yet. Use the fallback.


## Mail, calendar, and office suites

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Gmail (listed by the plugin) | `gmail` | One click | Claude's directory | On Claude Team and Enterprise an Owner enables it. A Google Workspace admin may need to mark Claude as trusted (the 'Access blocked' error). | Sending asks first by default; drafts stay with the user until they send them. | Claude in Chrome on Gmail; print a thread to PDF and drop it. |
| Google Calendar (listed by the plugin) | `google-calendar` | One click | Claude's directory | Same as Gmail. | The assistant proposes times by default; it doesn't create, accept, or decline events. | Paste the day view. |
| Google Drive (Docs, Sheets, Slides, Meet transcripts) | `google-drive` | One click | Claude's directory | Same as Gmail. | Upload, share, move, and trash ask first; the assistant reads only by default. | Download files and drop them. |
| Microsoft 365 (Outlook, Teams, SharePoint, OneDrive) | `microsoft-365` | One click | https://microsoft365.mcp.claude.com/mcp | A Global Admin grants tenant-wide consent once. On Claude Team and Enterprise an Owner also adds the connector. Write tools need a second consent. | Write tools are off by default; leave them off. | Claude in Chrome on Outlook and Teams on the web; save mail to PDF; download Teams transcripts into the drop folder. |

## Chat

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Google Chat | `google-chat` | IT sets it up | https://chatmcp.googleapis.com/mcp/v1 | Google's developer preview plus an admin-created OAuth client. | - | Claude in Chrome on chat.google.com, or copy the thread. |
| Slack (listed by the plugin) | `slack` | One click | https://mcp.slack.com/mcp | A Slack workspace admin approves the app once. Slack IP allowlists apply. | Set send and post tools to blocked or needs approval. | Claude in Chrome on Slack in the browser, or copy the thread. |

## Meetings and transcripts

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Fathom | `fathom` | One click | https://api.fathom.ai/mcp | None documented. | Read-only. | Download the transcript and drop it. |
| Fireflies | `fireflies` | One click | https://api.fireflies.ai/mcp | None documented. | Read tools. | Download the transcript and drop it. |
| Granola | `granola` | One click | https://mcp.granola.ai/mcp | Enterprise: off by default; admins set scopes and can block transcripts. | Read. | Copy notes and drop them. |
| Otter | `otter` | One click | https://mcp.otter.ai/mcp | Enterprise IT controls and audit log. | Read tools. | Export the transcript and drop it. |
| tl;dv | `tldv` | One click | https://mcp.tldv.io/mcp | Pro plan or higher. | Read. | Download the transcript and drop it. |
| Webex Meetings | `webex` | Add by web address | https://mcp.webexapis.com/mcp/webex-meeting | Org admin enables it in Control Hub. | It can create and change meetings; keep writes off. | Download transcripts and drop them. |
| Zoom | `zoom` | One click | Claude's directory | Paid Zoom plan; an owner or admin with privileges; AI Companion recording and summary turned on. | Keep write tools off. | Download the transcript or summary and drop it. |

## Files

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Box | `box` | One click | https://mcp.box.com | Admin enables it in the Admin Console. | Keep write tools off. | Download and drop. |
| Dropbox | `dropbox` | One click | https://mcp.dropbox.com/mcp | Team app controls. | Set delete to blocked. | Download and drop. |
| Egnyte | `egnyte` | One click | https://mcp-server.egnyte.com/mcp | Needs the AI add-on, an admin switch, and approval for Claude. | - | Download and drop. |

## Trackers

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Atlassian (Jira, Confluence, Loom) (listed by the plugin) | `atlassian` | One click | https://mcp.atlassian.com/v1/mcp | An Atlassian site admin completes first consent. Domain and IP allowlists apply. | Ask the admin to turn on only the read and search permission groups. | A saved Jira filter emailed daily into the drop folder; Confluence page export to PDF or Word. |
| Linear | `linear` | One click | https://mcp.linear.app/mcp | Optional enterprise sign-in rules. | There's a read-only version; the Claude Code setup uses it by default. | CSV export. |
| Trello | `trello` | One click | https://mcp.trello.com/v1 | Atlassian administration controls. | Pick workspaces and permissions at sign-in; no permanent delete. | Export the board. |

## Docs and wikis

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Coda | `coda` | Add by web address | https://coda.io/apis/mcp | A Claude Owner may need to add it. | A limited key can be read-only; signing in through the web allows reading and writing. | CSV export. |
| Guru | `guru` | One click | https://mcp.api.getguru.com/mcp | - | - | Copy cards. |
| Notion (listed by the plugin) | `notion` | One click | https://mcp.notion.com/mcp | Enterprise can restrict to approved AI apps. | - | Markdown or PDF export. |

## Work management

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Airtable | `airtable` | One click | https://mcp.airtable.com/mcp | Admin can require a pre-approved app. | Choose specific bases at sign-in. | Grid view CSV. |
| Asana | `asana` | One click | https://mcp.asana.com/v2/mcp | Enterprise app management can allow or block each AI client. | - | Project CSV export. |
| Basecamp | `basecamp` | No connector yet | - | - | - | Email notifications; the web app. |
| ClickUp | `clickup` | One click | https://mcp.clickup.com/mcp | - | Has no delete tools at all. | Export a view to CSV. |
| monday.com | `monday` | One click | https://mcp.monday.com/mcp | Admin, Permissions, AI connectors. | - | Excel export, dashboard emails. |
| Smartsheet | `smartsheet` | One click | https://mcp.smartsheet.com | Business plan or higher; a System Admin toggles AI connectors. | - | Excel or PDF export; scheduled report emails. |
| Wrike | `wrike` | One click | https://mcp.wrike.com/v2 | A custom connector needs an admin-created Wrike app. | - | Excel export. |

## CRM

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Close | `close` | One click | https://mcp.close.com/mcp | - | - | Exports or report emails into the drop folder. |
| Gong | `gong` | IT sets it up | https://mcp.gong.io/mcp | Technical admin creates the integration; uses Gong credits. | Read-only by design. | Call brief emails. |
| HubSpot | `hubspot` | One click | https://mcp.hubspot.com/anthropic | - | No read-only switch; uses the user's own permissions. | Saved views, report emails. |
| Salesforce | `salesforce` | IT sets it up | https://api.salesforce.com/platform/mcp/v1/platform/sobject-reads | Admin turns on the MCP service and each server and creates the client app. | Ask for the read-only version specifically; the others can change and delete records. | Scheduled report emails. |

## Support desks

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Freshdesk | `freshdesk` | Needs a key | https://{subdomain}.freshdesk.com/mcp | Growth plan or higher. | No read-only mode. | Exports. |
| Freshservice | `freshservice` | One click | https://{subdomain}.freshservice.com/mcp | - | - | Report emails. |
| Intercom | `intercom` | One click | https://mcp.intercom.com/mcp | - | Writes limited to internal notes and articles. | Exports. |
| ServiceNow | `servicenow` | IT sets it up | https://{instance}.service-now.com/<path from your admin> | An admin builds the server per instance (plugin, Now Assist, admin role). | - | Report emails. |
| Zendesk | `zendesk` | No connector yet | - | - | - | Saved views exported with ID, subject, status, and SLA columns only; browser route. |

## Sales tools

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Apollo | `apollo` | One click | https://mcp.apollo.io/mcp | - | Keep sequence and enrollment tools off. | Exports or report emails into the drop folder. |
| Clay | `clay` | One click | https://api.clay.com/v3/mcp | - | - | Exports or report emails into the drop folder. |
| Outreach | `outreach` | One click | https://api.outreach.io/mcp/ | - | Keep sequence and send tools off. | Exports or report emails into the drop folder. |
| ZoomInfo | `zoominfo` | One click | https://mcp.zoominfo.com/mcp | - | - | Exports or report emails into the drop folder. |

## Design and whiteboards

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Canva | `canva` | One click | https://mcp.canva.com/mcp | Team admin on/off switch. | - | Download PDF or PNG. |
| Figma | `figma` | One click | https://mcp.figma.com/mcp | Seat limits: view and collaborator seats get very few calls a month. | - | Export PNG or PDF. |
| Lucid | `lucid` | One click | https://mcp.lucid.app/mcp | Team and Enterprise admin must enable it. | There's a read-only version. | Export PDF or PNG. |
| Miro | `miro` | One click | https://mcp.miro.com/ | Enterprise admin must enable it. | One team per connection. | Export PDF, image, or CSV. |

## Product analytics

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Amplitude | `amplitude` | One click | https://mcp.amplitude.com/mcp | - | Set content edits to needs approval. | Dashboard emails. |
| Mixpanel | `mixpanel` | One click | https://mcp.mixpanel.com/mcp | Org admin enables it for most accounts. | - | Report emails. |
| Pendo | `pendo` | One click | https://app.pendo.io/mcp/v0/shttp | Subscription admin, then a Claude Owner. | Separate read and write toggles. | Report emails. |
| PostHog | `posthog` | One click | https://mcp.posthog.com/mcp | - | Read-only mode, tool filters, pin to one project; avoid session replays. | Exports. |
| Similarweb | `similarweb` | Needs a key | https://mcp.similarweb.com | API-enabled plan. | - | Exports. |

## Engineering

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Azure DevOps | `azure-devops` | IT sets it up | https://mcp.dev.azure.com/{organization} | Claude Code needs an admin-registered Entra app; Claude Desktop is not supported. | There's a read-only setting. | Query results to Excel. |
| Datadog | `datadog` | One click | https://mcp.datadoghq.com/api/unstable/mcp-server/mcp | - | - | Monitor emails. |
| GitHub | `github` | Add by web address | https://api.githubcopilot.com/mcp/readonly | Your GitHub organization's rules for apps and tokens apply. | The read-only version is used by default. | Notification emails; .diff and .patch links. |
| GitLab | `gitlab` | Add by web address | https://gitlab.com/api/v4/mcp | A group owner or instance admin has to allow AI connections. | Your admin can limit which tools it offers. | Issue CSV export. |
| PagerDuty | `pagerduty` | One click | https://mcp.pagerduty.com/mcp | - | - | Incident emails. |
| Sentry | `sentry` | One click | https://mcp.sentry.dev/mcp | - | Set issue updates to needs approval. | Alert and weekly emails. |

## Data and dashboards

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| BigQuery | `bigquery` | IT sets it up | https://bigquery.googleapis.com/mcp | Admin creates the OAuth client and grants the MCP tool-user role. | Use the read-only SQL tool and deny the full one. | Scheduled query to a Sheet. |
| Databricks | `databricks` | IT sets it up | - | Account admin creates the app. | Unity Catalog grants. | Exports. |
| Hex | `hex` | One click | https://app.hex.tech/mcp | - | - | Exports or report emails into the drop folder. |
| Looker | `looker` | IT sets it up | https://{instance}/mcp | Admin enables it and registers the client. | - | Scheduled report emails. |
| Power BI | `power-bi` | IT sets it up | https://api.fabric.microsoft.com/v1/mcp/powerbi | Tenant setting; may need an Entra app. | Query only. | Report subscriptions. |
| Snowflake | `snowflake` | IT sets it up | - | Admin builds the managed server; network policies can block cloud clients. | Read-only role. | Scheduled exports. |
| Tableau Cloud | `tableau` | Add by web address | https://mcp.tableau.com | - | - | Subscriptions to views. |

## Marketing

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Ahrefs | `ahrefs` | One click | https://api.ahrefs.com/mcp/mcp | API-enabled plan. | - | Exports or report emails into the drop folder. |
| Klaviyo | `klaviyo` | One click | https://mcp.klaviyo.com/mcp | - | Keep campaign send tools off. | Exports or report emails into the drop folder. |
| Supermetrics | `supermetrics` | One click | https://mcp.supermetrics.com/mcp | - | - | Exports or report emails into the drop folder. |

## People and recruiting

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Ashby | `ashby` | Add by web address | https://mcp.ashbyhq.com/mcp/v1 | Org admin toggle; elevated-access users only. | - | Report emails. |
| Greenhouse | `greenhouse` | Add by web address | https://mcp.greenhouse.io/mcp | Site admin connects first. | Starts read-only. | Report emails. |
| Workday | `workday` | No connector yet | - | - | - | Scheduled report emails. |

## Finance and contracts

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Docusign | `docusign` | One click | https://mcp.docusign.com/mcp | - | Keep send tools off. | Exports. |
| NetSuite | `netsuite` | IT sets it up | https://{account}.suitetalk.api.netsuite.com/services/mcp/v1/suiteapp/com.netsuite.mcpstandardtools | Needs a custom role (the Administrator role is blocked) and the SuiteApp. | - | Saved-search emails. |
| QuickBooks | `quickbooks` | One click | https://ai-inc.quickbooks.intuit.com/v1/mcp | - | Keep invoice and payment tools off. | Report emails. |
| Stripe | `stripe` | One click | https://mcp.stripe.com | - | Use a restricted read-only key and test mode first; write tools can move money. | Report emails. |

## Automation bridges

| Tool | Id | How it connects | Address | Admin step | Read-only | Until it works |
|---|---|---|---|---|---|---|
| Make | `make` | One click | https://mcp.make.com | - | - | - |
| n8n | `n8n` | IT sets it up | https://{your-n8n-host}/<path from Settings, Instance-level MCP> | Owner or admin enables it. | - | - |
| Zapier | `zapier` | One click | https://mcp.zapier.com/api/v1/connect | A workspace admin can turn it off. | Expose only the actions you need. | - |
