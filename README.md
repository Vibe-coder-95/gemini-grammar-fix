<div align="center">

<img src="docs/icon.png" width="96" alt="Gemini Grammar Fix icon">

# Gemini Grammar Fix: free AI grammar checker for Windows

**Select text in any Windows app, press `Ctrl + Shift + G`, and Google Gemini corrects the grammar, spelling and punctuation in place.**

It works in Outlook, Word, Excel, Teams, Chrome, Edge, WhatsApp Desktop, Notepad and any other app where you can select text.

<a href="https://github.com/Vibe-coder-95/gemini-grammar-fix/raw/main/download/GeminiGrammarFix.exe"><img src="https://img.shields.io/badge/%E2%AC%87%20Download%20for%20Windows-GeminiGrammarFix.exe-4C8DF6?style=for-the-badge&logo=windows&logoColor=white" alt="Download Gemini Grammar Fix for Windows" height="48"></a>

<a href="https://github.com/Vibe-coder-95/gemini-grammar-fix/raw/main/download/GeminiGrammarFix.exe"><b>Direct download (.exe, 17 MB)</b></a> ·
<a href="https://vibe-coder-95.github.io/gemini-grammar-fix/">Website</a> ·
<a href="CHANGELOG.md">Version history</a> ·
<a href="https://vibe-coder-95.github.io/gemini-grammar-fix/privacy.html">Privacy policy</a>

![Version](https://img.shields.io/badge/version-4.0-9B72F5?style=flat-square)
![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-0078D6?style=flat-square&logo=windows)
![AI](https://img.shields.io/badge/AI-Google%20Gemini-4C8DF6?style=flat-square&logo=googlegemini&logoColor=white)
![Price](https://img.shields.io/badge/price-free-22C55E?style=flat-square)
![Auto update](https://img.shields.io/badge/updates-automatic-F2994A?style=flat-square)

<img src="docs/screenshots/home.png" alt="Gemini Grammar Fix main window: AI grammar correction for Windows" width="820">

</div>

---

## Contents

- [Why Gemini Grammar Fix?](#why-gemini-grammar-fix)
- [Features](#features)
- [Screenshots](#screenshots)
- [Download and install](#download-and-install)
- [Get a free Gemini API key](#get-a-free-gemini-api-key)
- [How to use it](#how-to-use-it)
- [Writing styles](#writing-styles)
- [Settings](#settings)
- [Automatic updates](#automatic-updates)
- [Privacy and security](#privacy-and-security)
- [System requirements](#system-requirements)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)
- [Build from source](#build-from-source)
- [Author and support](#author-and-support)

---

## Why Gemini Grammar Fix?

Most grammar checkers only work inside one browser or one app. **Gemini Grammar Fix works everywhere in Windows.** It is a small app that runs in the system tray and listens for one keyboard shortcut. When you press it:

1. The selected text is copied.
2. The text is sent to **Google Gemini** (an AI model) with an instruction to correct it.
3. The corrected text is pasted back over your selection, usually within a second or two.

You never switch windows, copy and paste into a website, or install a browser extension. That makes it handy for emails, reports, chat messages, Excel comments, tender documents and social media posts.

> 💡 It works like a **Grammarly alternative** or **QuillBot alternative** for the whole desktop, and it's free: you use your own free Gemini API key from Google AI Studio.

## Features

| | Feature | What it does |
|---|---|---|
| ⌨️ | **Fix shortcut** | `Ctrl + Shift + G`: corrects the selected text in any app, even when the window is closed. |
| 🌐 | **Translate shortcut** | `Ctrl + Shift + T`: translates the selection into your chosen language (Arabic, Hindi, Tamil, Sinhala, Urdu, French and more) and pastes it in place. |
| 🧭 | **Quick menu** | `Ctrl + Shift + Space`: a small menu at the mouse to fix, change the style, translate, write a reply or insert a snippet. Press a number key or click. |
| 🎨 | **Writing styles + your own** | Grammar, Professional, Concise and Friendly, plus custom styles you write yourself, e.g. *"formal business English with British spelling"*. |
| 👀 | **Preview before replacing** | Optional: see before and after side by side, with changes highlighted in red and green, then **Replace** or **Keep original**. |
| 💬 | **Write a reply** | Select a message you received and get a polite, ready-to-send reply. |
| 🎓 | **Explain my mistakes** | Click **Why?** on any fix in History and Gemini explains each correction in simple words. |
| 📖 | **Personal dictionary** | Names, company terms and abbreviations Gemini must never change. |
| 📋 | **Text snippets** | Save phrases like `;thx` or `;addr`. Select the code and press the Fix shortcut, or pick it from the Quick menu. |
| 📊 | **Statistics** | Total fixes, words written, a 14-day chart and your most common mistakes. Kept on your PC. |
| 🕘 | **History** | Before/after for every fix. Optionally kept after closing the app (last 100). |
| 🔑 | **Backup API key** | If your main key hits its free limit, the app switches to a second key by itself. |
| 📶 | **Offline notice** | A clear "You're offline" message instead of a confusing error. |
| 🔊 | **Success sound** | A soft chime when text is fixed, with an on/off switch. |
| 🌗 | **Light, Dark or Auto theme** | Auto follows your Windows theme. |
| 🌍 | **App in English or Arabic** | Switch the window language in Settings. |
| 📣 | **Instant messages** | News from the developer pops up on every running copy within about a second. |
| ✉️ | **Send feedback** | Tell the developer about ideas or problems from inside the app. |
| 🌈 | **Animated splash screen** | A colourful welcome screen while the app starts. |
| 🫧 | **Floating status bubble** | Shows *Fixing…*, *Corrected ✓* or an error next to your mouse. |
| 🔄 | **Automatic updates** | Checks at start-up, every 30 minutes and whenever you open the window. |
| 🔐 | **Secure key storage** | API keys are kept in Windows Credential Manager. |
| 🚀 | **Starts with Windows** | Runs quietly in the system tray from login. |

## Screenshots

<p align="center"><img src="docs/screenshots/splash.png" alt="Gemini Grammar Fix animated splash screen" width="560"><br><b>Splash screen:</b> a flowing colour gradient, glowing logo and progress bar while the app starts.</p>

<table>
<tr>
<td width="50%"><img src="docs/screenshots/home.png" alt="Home page with status, model, shortcuts and Try-it box"><br><b>Home:</b> status, model, your three shortcuts and a Try-it box.</td>
<td width="50%"><img src="docs/screenshots/quick-menu.png" alt="Quick menu at the mouse: fix, styles, translate, reply, snippets"><br><b>Quick menu:</b> fix, styles, translate, reply and snippets at the mouse.</td>
</tr>
<tr>
<td><img src="docs/screenshots/preview.png" alt="Preview changes with deletions in red and additions in green"><br><b>Preview:</b> changes highlighted before your text is replaced.</td>
<td><img src="docs/screenshots/stats.png" alt="Statistics: total fixes, 14-day chart and most common mistakes"><br><b>Statistics:</b> a 14-day chart and your most common mistakes.</td>
</tr>
<tr>
<td><img src="docs/screenshots/status-bubble.png" alt="Floating status bubble after a grammar fix"><br><b>Status bubble:</b> confirms each fix next to your mouse.</td>
<td><img src="docs/screenshots/arabic.png" alt="Gemini Grammar Fix in Arabic"><br><b>Arabic:</b> the whole window in Arabic.</td>
</tr>
<tr>
<td><img src="docs/screenshots/settings.png" alt="Settings: Gemini API key, model and writing style"><br><b>Settings:</b> keys, model, styles, shortcuts, dictionary, snippets and more.</td>
<td><img src="docs/screenshots/history.png" alt="History of grammar corrections in Outlook, Word, Teams and Chrome"><br><b>History:</b> before and after, plus <b>Why?</b> to learn from each fix.</td>
</tr>
<tr>
<td><img src="docs/screenshots/sign-in.png" alt="Sign in with Google screen"><br><b>Sign-in:</b> one click with your Google account.</td>
<td><img src="docs/screenshots/help.png" alt="Built-in help and troubleshooting"><br><b>Help:</b> tips, troubleshooting, update check and a <b>GitHub page</b> button.</td>
</tr>
</table>

## Download and install

<a href="https://github.com/Vibe-coder-95/gemini-grammar-fix/raw/main/download/GeminiGrammarFix.exe"><img src="https://img.shields.io/badge/%E2%AC%87%20Download-GeminiGrammarFix.exe-4C8DF6?style=for-the-badge&logo=windows&logoColor=white" alt="Download GeminiGrammarFix.exe"></a>

1. **Download** `GeminiGrammarFix.exe` with the button above. The download starts straight away, with no sign-up page.
2. **Run it.** It installs itself to `%LOCALAPPDATA%\Programs\GeminiGrammarFix` and adds Start menu and desktop shortcuts. No admin rights are needed.
3. If Windows SmartScreen shows **"Windows protected your PC"**, click **More info → Run anyway**. This appears because the app is new and not code-signed.
4. **Sign in with Google.**
5. Paste your **free Gemini API key** (see the next section) and click **Test connection**.
6. Done. The app now lives in the system tray, next to the clock.

Older versions are kept in [`download/versions`](download/versions) and listed in the [version history](CHANGELOG.md).

## Get a free Gemini API key

1. Open **[Google AI Studio → API keys](https://aistudio.google.com/apikey)** and sign in with any Google account.
2. Click **Create API key** and copy it (it starts with `AIza…`).
3. In Gemini Grammar Fix, go to **Settings → Gemini API key**, paste it and click **Test connection**.

The free tier is enough for normal daily use. The key belongs to you and is only sent to Google.

## How to use it

1. **Select** text in any app: an email in Outlook, a paragraph in Word, an Excel cell you are editing, a Teams or WhatsApp message, a text box in Chrome.
2. Press **`Ctrl + Shift + G`**.
3. The bubble shows *Fixing…*, then your text is replaced with the corrected version.
4. Don't like the result? Press **`Ctrl + Z`** in that app to undo it.

**More shortcuts**

- **`Ctrl + Shift + T`**: translate the selection into the language set in Settings (default English).
- **`Ctrl + Shift + Space`**: open the Quick menu at the mouse, then press **1–9** or click:
  - fix in your current style
  - fix in another style, including your custom ones
  - translate
  - write a reply
  - insert a snippet
- **Snippets:** type a code such as `;thx`, select it and press `Ctrl + Shift + G`. It becomes your saved text.

All three shortcuts can be changed or switched off in **Settings → Keyboard shortcuts**.

**Example (Grammar style)**

| Before | After |
|---|---|
| hi team, i wanted to let you know that the meeting have been moved to friday. please bring you're updated reports and let me know if their is any questions. | Hi team, I wanted to let you know that the meeting has been moved to Friday. Please bring your updated reports, and let me know if there are any questions. |

## Writing styles

| Style | Best for | What changes |
|---|---|---|
| **Grammar** | Everything | Fixes grammar, spelling and punctuation only. Keeps your wording and tone. |
| **Professional** | Business emails, reports, letters | Fixes errors and polishes the wording into a clear business tone. |
| **Concise** | Long emails, summaries | Fixes errors and removes filler without losing information. |
| **Friendly** | Chats, social posts | Fixes errors and makes the tone warm and friendly. |

## Settings

- **Google account:** see who is signed in, or sign out.
- **Gemini API keys:** your main key, plus an optional **backup key** used automatically when the main one reaches its free limit. Test the connection or get a free key.
- **Model and writing style:** choose a Gemini model (↻ loads every model your key can use), the default style, and the **Translate into** language.
- **Keyboard shortcuts:** record Fix, Translate and Quick menu shortcuts. Leave Translate or Quick menu empty to turn them off.
- **Custom styles:** one per line as `Name: instruction`.
- **Personal dictionary:** words and terms Gemini must never change, one per line.
- **Text snippets:** one per line as `;code = text` (write `\n` for a new line).
- **Behaviour:**
  - Start automatically with Windows
  - Show the floating status bubble near the mouse
  - Show a preview before replacing my text
  - Play a sound when text is fixed
  - Keep history after closing the app
  - Also show Windows tray notifications
  - Put my previous clipboard back afterwards, and how long to wait before restoring it
- **App language:** English or العربية (Arabic). The app restarts to apply it.
- **Theme** (bottom of the side bar): Light, Dark or Auto (follows Windows).

## Automatic updates

You never need to download a new version manually. The app checks this repository:

- when it starts,
- every **30 minutes** while running, and
- whenever you open the window (if the last check was over 10 minutes ago).

When a new version is out, a popup shows what's new. Click **Update** and the app downloads the new version, **checks its SHA-256 checksum**, replaces itself and restarts. Your settings, key and sign-in are kept.

## Privacy and security

- **The text you correct is never collected.** It goes straight from your PC to Google Gemini using your own API key.
- Signing in stores only your **name, email address and profile photo** and the date you first signed in, so the developer has a list of users.
- Your API key is stored in **Windows Credential Manager**.
- History, statistics, your dictionary and snippets stay **on your PC**. History is saved to disk only if you turn on *Keep history*.
- An **anonymous usage count** (random ID, app version, language and number of fixes, never any text) helps the developer see how many copies are in use.
- **Send feedback** sends only what you type, plus your email if you tick the box.
- Full details: **[Privacy policy](https://vibe-coder-95.github.io/gemini-grammar-fix/privacy.html)**.

## System requirements

| | |
|---|---|
| OS | Windows 10 or Windows 11 (64-bit) |
| Internet | Required (Gemini API) |
| Account | A Google account and a free Gemini API key |
| Disk | About 20 MB |
| Admin rights | Not needed |

## Troubleshooting

<details>
<summary><b>Nothing happens when I press the shortcut</b></summary>

Open the window and check the **Home** page: it says whether the shortcut is active. If another program has taken the shortcut, quit that program or record a new shortcut in **Settings**.
</details>

<details>
<summary><b>"No text selected"</b></summary>

The app didn't receive any copied text. Make sure the text is highlighted. If the target app runs as Administrator, run Gemini Grammar Fix as Administrator too.
</details>

<details>
<summary><b>The old text gets pasted instead of the corrected text</b></summary>

Some apps paste slowly. In **Settings**, raise **Wait before restoring clipboard** to 2 seconds, or turn off clipboard restore.
</details>

<details>
<summary><b>"Windows protected your PC" when installing</b></summary>

Click **More info → Run anyway**. SmartScreen warns about any new app that isn't code-signed.
</details>

<details>
<summary><b>API key error, or quota exceeded</b></summary>

Click **Test connection** in Settings. If the key is invalid, create a new one in [Google AI Studio](https://aistudio.google.com/apikey). If you've hit the free quota, wait a minute or pick another model.
</details>

<details>
<summary><b>Where is the log file?</b></summary>

Every step is written to a log. Open it from **Help → Open log file** or from the tray menu. It is in `%APPDATA%\GeminiGrammarFix\log.txt`.
</details>

## FAQ

**Is Gemini Grammar Fix free?**
Yes. The app is free, and Google's Gemini API has a free tier that covers normal use.

**Does it work offline?**
No. Corrections are made by Google Gemini, so you need an internet connection.

**Which apps does it work in?**
Any Windows app where you can select and paste text, including Microsoft Outlook, Word, Excel, PowerPoint, Teams, OneNote, Google Chrome, Microsoft Edge, Firefox, Gmail, WhatsApp Desktop, Slack, Notepad and Visual Studio Code.

**Is it a Grammarly alternative?**
It covers the main job, correcting grammar and rewording in a chosen tone, across every app with one shortcut and no subscription. It doesn't underline mistakes as you type.

**Does it support other languages?**
Gemini understands many languages, and the app corrects text in the language you wrote it in.

**Can I change the shortcuts?**
Yes. Open **Settings → Keyboard shortcuts** and record new ones, or leave Translate / Quick menu empty to turn them off.

**Can it translate?**
Yes. Select text and press `Ctrl + Shift + T`, or pick *Translate* in the Quick menu. Choose the language in **Settings → Translate into**.

**Can I check the changes before they're pasted?**
Turn on **Settings → Show a preview before replacing my text**. You'll see both versions with changes highlighted, and can replace or keep the original.

**How do I uninstall it?**
Quit it from the tray icon, then delete `%LOCALAPPDATA%\Programs\GeminiGrammarFix` and its shortcuts.

## Build from source

Requires Python 3.12 on Windows.

```bash
git clone https://github.com/Vibe-coder-95/gemini-grammar-fix.git
cd gemini-grammar-fix
pip install -r requirements.txt
python gemini_grammar_fix.py
```

To build the `.exe` and publish a release, see [PUBLISHING.md](PUBLISHING.md) (`release.bat`).

**Built with:** Python · CustomTkinter · pystray · Pillow · keyring · Win32 API (ctypes) · Google Gemini API · PyInstaller.

## Author and support

Developed by  ([@Vibe-coder-95](https://github.com/Vibe-coder-95)) .

- In the app, click **Help → GitHub page ↗** (or right-click the tray icon → **GitHub page**) to come straight here.
- 🐞 Found a bug or have an idea? [Open an issue](https://github.com/Vibe-coder-95/gemini-grammar-fix/issues).
- ⭐ If it saves you time, **star the repo** so others can find it.
- ✉️ Contact: -

---

<sub>**Keywords:** AI grammar checker for Windows, free grammar fixer, Gemini grammar correction, Google Gemini desktop app, grammar correction shortcut, fix grammar in any app, Grammarly alternative, QuillBot alternative, AI writing assistant, spell checker, punctuation checker, rewrite text with AI, professional email writer, paraphrasing tool, Outlook grammar check, Word grammar check, Excel grammar check, Teams grammar check, system tray app, hotkey text correction, Windows 10, Windows 11.</sub>
