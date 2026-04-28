# investor-briefing

A Claude Code skill that researches and delivers a weekly HTML investor briefing by email — fund performance, market news, speculative outlook, and UK tax deadlines, all compiled and sent automatically.

## How it works

1. You trigger the `/investor-briefing` skill inside Claude Code.
2. Claude searches the web for fund performance data, market news, and UK tax deadlines.
3. Claude composes a styled HTML email (inline CSS, colour-coded returns, source links).
4. `send_email.py` delivers it via the [Mailtrap](https://mailtrap.io) sending API.

## Prerequisites

- [Claude Code](https://claude.ai/code) CLI
- Python 3 (standard library only — no packages to install)
- A Mailtrap account with a verified sending domain

## Setup

1. **Clone the repo**

   ```bash
   git clone https://github.com/Tom-Fawcett/investor-briefing.git
   cd investor-briefing
   ```

2. **Configure environment variables**

   The skill requires various environment variables. Set these in your Claude Code routine configuration (or project environment settings):

   | Variable | Description |
   |---|---|
   | `MAILTRAP_API_TOKEN` | API token from your Mailtrap account |
   | `MAILTRAP_FROM` | Verified sender address (e.g. `no-reply@yourdomain.com`) |
   | `MAILTRAP_FROM_NAME` | Sender display name shown in the inbox (optional) |
   | `MAILTRAP_TO` | Recipient email address for the report |
   | `REPORT_ISINS` | Comma-separated list of fund ISINs to cover (e.g. `IE000JZ473P7,IE00B4L5Y983`) |

3. **Point Claude Code at the project**

   Open the project directory in Claude Code. It will auto-discover the skill from `.claude/skills/investor-briefing/SKILL.md`.

## Deployment — Claude Code routine (preferred)

The easiest way to run this weekly is as a **Claude Code routine**, which runs in the cloud on a schedule without your local machine needing to be on.

Routines are in research preview so this README does not intend to provide full deployment steps.

Follow instructions at:

https://code.claude.com/docs/en/routines

**Tips:**

* Fork this repo and specify your fork in the routine setup.
    * Avoid giving Claude write access to your fork unless you are certain it won't push anything sensitive.
* Be sure to configure a new environment that contains your env vars.
    * Note that secrets aren't fully supported yet by Routines so access controls are limited.
* You'll likely want the environment to have full network access so that Claude can perform its research.
* For the mandatory prompt try: `Use the investor-briefing skill.`

## Manual usage

To trigger a one-off report locally, first set your env vars and then:

```bash
# Interactive
claude
/investor-briefing

# or one-shot
claude -p "/investor-briefing"
```
