# Publishing updates

**Download link to share:**
https://github.com/Vibe-coder-95/gemini-grammar-fix/raw/main/download/GeminiGrammarFix.exe

**Project page:** https://github.com/Vibe-coder-95/gemini-grammar-fix

## How updates reach users
- `download/GeminiGrammarFix.exe` is always the current app (the share link).
- `download/versions/` keeps every released version as `GeminiGrammarFix_vX.Y.exe`,
  plus `versions.json`. [CHANGELOG.md](CHANGELOG.md) lists them all with download links.
  Files are never deleted, so users can go back to an older version if needed.
- `latest.json` holds the newest version number, its download link, a SHA-256
  checksum and the "What's new" text.
- Every installed copy reads `latest.json` when it starts and every 6 hours after that.
  If the version there is newer, the user gets an **Update available** popup.
  Clicking **Update now** downloads the exe, checks the checksum, swaps the app and
  restarts it.

## Option A: ask Claude (easiest)
Tell Claude what to change, for example *"add a Spanish mode and publish it"*.
Claude edits the code, raises the version, builds, tests and pushes
`download/GeminiGrammarFix.exe` and `latest.json` to this repository.

## Option B: publish from your PC
One-time setup:
1. Install Python 3.11+ from python.org (tick **Add python.exe to PATH**).
2. Install Git: `winget install --id Git.Git`
3. Get the project:
   `git clone https://github.com/Vibe-coder-95/gemini-grammar-fix`

Each update:
1. Edit `gemini_grammar_fix.py` and raise `VERSION = "3.1"` → `"3.2"`.
2. Write the changes in `release_notes.txt`. This text appears in the users' popup.
3. Optional: set `MANDATORY=yes` in `publish_config.txt` for critical fixes.
   Users then can't skip the update.
4. Double-click **release.bat**. It builds the exe, archives it in `download/versions/`,
   updates `latest.json` and `CHANGELOG.md`, then commits and pushes.

## Good to know
- Each user enters their own free Gemini key. Never put your key in the code.
- *"Windows protected your PC"* appears because the exe isn't code-signed. Users click
  **More info → Run anyway**.
- To undo a bad update, publish a newer version that fixes it.
- Each exe adds about 17 MB to the repository's history. That's fine for dozens of
  updates; GitHub suggests keeping repositories under about 1 GB.
- The app installs to `%LOCALAPPDATA%\Programs\GeminiGrammarFix\`. Users can remove
  it with **Help → Uninstall**.

## Send an instant popup message to all users (v3.9+)
Open **https://vibe-coder-95.github.io/gemini-grammar-fix/send.html**, sign in with the
developer's Google account, type the message and click **Send to all users**. It pops up
on every running copy of the app within about a second; people who aren't running the
app see it the next time they start it. **Stop showing current message** switches it off.
Only the developer's Google account can send (enforced by the Firebase database rules).
Pick **Schedule** to send it later (v4.0+ apps wait until that time).

## Usage dashboard and feedback (v4.0+)
Open **https://vibe-coder-95.github.io/gemini-grammar-fix/dashboard.html** and sign in with the
developer's Google account to see installs, active users, versions in use, app languages and
every message sent with **Send feedback** (mark them done there). Only the developer's account
can read this data.

## Backup: popup message through GitHub (all versions, slower)
Edit `announcement.json` in the repository (on GitHub: open the file → pencil icon →
**Commit changes**), or ask Claude to do it:

```json
{
  "id": "2026-12-25-holiday",
  "active": true,
  "title": "Season's greetings!",
  "message": "Happy holidays from Gemini Grammar Fix.",
  "link": "",
  "link_text": ""
}
```

- Give each new message a **new `id`**. Each user sees a message once, and a new id
  makes it show again.
- `"active": false` switches the message off.
- `link` (optional, must start with https://) adds a button, such as a survey or news page.
- Apps check at start-up and every 6 hours. GitHub can take about 5 minutes to serve the
  new file after you commit it.
- Messages need version 3.4 or newer. Older copies get the update popup first.
