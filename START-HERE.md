# Stanil Site Works OS 2027

Download and extract the entire ZIP. Open plan.html in a browser. Keep outreach.html in the same folder.
If using Google Drive, keep a private backup there. Run the interactive dashboard from an extracted copy.
Use Export plan to save a scenario and Import plan to restore it. The included figures are illustrative.

## Local environment

Use Python 3.10 or newer. From the extracted directory run python3 start.py (Windows py start.py).
The launcher serves only the two HTML pages on a local port. Press Ctrl+C to stop.
No third-party packages are necessary for the dashboard, CLI previews or unit tests.
Run python3 -B -m unittest discover to check the CLI.
The optional checks/plan.py browser suite uses Python Playwright and /usr/bin/chromium on Linux.
The original cloud machine used Python 3.12.14.

## Restoring project context

Read AGENTS.md before handling data. See OPERATIONS.md for weekly reviews and README.md for the CLI.
Use an approved secret manager to bind ANTHROPIC_API_KEY and permit HTTPS to api.anthropic.com only if using the optional integration.
Check access with python3 -B check_access.py. Never put credentials in Drive.
No cloud account settings, sessions, runtime secrets, private business records, Git history or unsaved browser edits are included.
Keep the archive in a restricted folder. Check folder sharing before uploading.
