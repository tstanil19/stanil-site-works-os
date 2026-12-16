# Stanil Site Works OS

A Python command-line tool for reviewing construction bid excerpts with Claude. It prepares a bid summary, scope review or follow-up draft. It reads standard input and has no direct access to inboxes or cloud files.

## Try a local preview

Use Python 3.10 or later. No additional packages or API key are needed for previews or tests.

```sh
python3 -B -m unittest discover
printf '%s' 'Sample project. Bid due Friday at noon. Time zone unknown.' | python3 claude.py bid --account office
```

Choose `bid`, `scope` or `followup`. The account labels `office` and `secondary` identify the source locally. They do not authenticate or select Gmail accounts. Keep the actual account mapping private.

## Enable Claude

Configure the runtime to request `ANTHROPIC_API_KEY` from a secure vault and allow HTTPS to `api.anthropic.com`. Never paste credentials into code, issues or commit messages. The optional `ANTHROPIC_MODEL` setting overrides the default Claude Sonnet 4.6 model.

Run `python3 check_access.py` to check model access without submitting a prompt. This does not test billing.

## Review and submit

Use a private terminal. Select up to 12,000 characters of redacted text and review the printed request. With explicit authorization, repeat the same command and input with `--approve DIGEST`, substituting the digest from the preview. This makes a billable API request. The digest checks for changes and does not authenticate the reviewer.

Treat the result as a draft. Read [AGENTS.md](AGENTS.md) for handling rules and the construction workflow.

## Recruitment outreach

Open [outreach.html](outreach.html) locally in a browser. Choose job seekers or
subcontractors, paste the approved public HTTPS signup link for that audience,
and select a channel. Each audience keeps its own link until reload. The page
works offline without Claude. Share the copied message, not the internal tool.

Use **Check signup page** to verify the form before requesting approval to
share. Optional campaign tags replace the UTM source, medium and campaign.
Leave tags off for signed links. If the destination records UTMs on completed
forms, compare signups by campaign (audience) and medium (channel). This tool
does not measure clicks or submissions.

Use direct messages only for opted-in contacts, honor opt-outs, and use the
follow-up only when someone requested a link. Keep applicant data in the
authorized private system. Never put personal details in tracking parameters.

## 2027 operating plan

Open [plan.html](plan.html) alongside outreach.html. Read the [operating review](OPERATIONS.md)
for attribution, staffing and cash controls. Figures start as fictional examples.
Keep exported plans outside the checkout. The planner runs independently of Claude.

Run the optional browser checks with `python3 -B checks/plan.py` in the cloud
environment with Playwright and Chromium. The standard Python suite needs neither.
