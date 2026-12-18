# Publishing Gemini Grammar Fix

Downloads and automatic updates both come from **GitHub Releases**, which is free.
Every copy of the app checks your GitHub page for a new version when it starts and
every 6 hours after that. When you publish a new version, each user gets an
"Update available" popup. Clicking **Update now** downloads the new version, checks
it, replaces the app and restarts it.

---

## One-time setup (about 15 minutes)

### 1. Create the GitHub repository
1. Sign up or sign in at https://github.com
2. Click **+ → New repository**
3. Name: `gemini-grammar-fix`
4. Visibility: **Public**. This is required, because users download from it without logging in.
5. Tick **Add a README file**, then click **Create repository**.

Your repo name is `YOURNAME/gemini-grammar-fix`.

### 2. Install the tools on your PC
1. **Python 3.11+**: https://www.python.org/downloads/ (tick **Add python.exe to PATH**)
2. **GitHub CLI**: open Command Prompt and run
   `winget install --id GitHub.cli`
3. Sign in to GitHub once (close and reopen Command Prompt first):
   `gh auth login`  → choose GitHub.com → HTTPS → Login with a web browser

### 3. Point the project at your repository
Open `publish_config.txt` and change:

    GITHUB_REPO=YOURNAME/gemini-grammar-fix

---

## Publish the first version
Double-click **release.bat**. It will:
1. Install the build tools (first time only, about 2 minutes)
2. Build `GeminiGrammarFix.exe` with your repo name built in
3. Create `latest.json` (version number, download link, SHA-256 checksum, release notes)
4. Upload both files to a new GitHub Release

**Share this link with users:**
`https://github.com/YOURNAME/gemini-grammar-fix/releases/latest`

They download `GeminiGrammarFix.exe` and double-click it. The app installs itself
(Start menu + desktop shortcut) and asks for their own free Gemini key.

> Users who have the older v3.0 exe (no updater) must download v3.1 once by hand.
> After that, every update arrives automatically.

---

## Publish an update (every time)
1. Make your changes to `gemini_grammar_fix.py`, or ask Claude to make them.
2. Raise the version near the top of the file:
   `VERSION = "3.1"`  →  `VERSION = "3.2"`
3. Write what changed in `release_notes.txt`. This text appears in the users' popup.
4. Optional: set `MANDATORY=yes` in `publish_config.txt` for critical fixes.
   Users then can't skip the update. Set it back to `no` afterwards.
5. Double-click **release.bat**.

Users see the popup the next time they start the app, or within 6 hours if it's
already running. They can also use **Help → Check for updates** or the tray menu.

---

## If you don't want to use the GitHub CLI
`release.bat` still builds everything and then prints manual steps:
1. Open `https://github.com/YOURNAME/gemini-grammar-fix/releases/new`
2. Tag: `v3.2` (must match VERSION), Title: `Gemini Grammar Fix 3.2`
3. Upload **both** `dist\GeminiGrammarFix.exe` and `dist\latest.json`
4. Keep **Set as the latest release** ticked → **Publish release**

Do not rename the files. The app looks for `latest.json` in the latest release.

---

## Good to know
- **API keys:** each user enters their own free Gemini key, so it's stored on their PC
  only. Never build your own key into the app; anyone could extract it.
- **"Windows protected your PC" warning:** this appears because the exe isn't code-signed.
  Users click **More info → Run anyway**. To remove the warning you need a paid
  code-signing certificate (or Microsoft's Trusted Signing service).
- **Undoing a bad release:** publish a newer version with the fix (e.g. 3.3).
  Don't delete releases that people may already be downloading.
- **Where it installs:** `%LOCALAPPDATA%\Programs\GeminiGrammarFix\`.
  The settings and log are in `%APPDATA%\GeminiGrammarFix\`.
  Users can remove it with **Help → Uninstall**.
- **Safety check:** every update is verified against the SHA-256 checksum in
  `latest.json` before it's installed. A damaged download is rejected.
