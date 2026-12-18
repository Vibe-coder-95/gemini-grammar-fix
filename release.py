"""Build GeminiGrammarFix.exe + latest.json and publish them as a GitHub Release.
Run through release.bat."""
import hashlib, json, re, shutil, subprocess, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "gemini_grammar_fix.py"


def fail(msg):
    print("\nERROR: " + msg)
    sys.exit(1)


cfg = {}
for line in (ROOT / "publish_config.txt").read_text(encoding="utf-8").splitlines():
    if "=" in line and not line.strip().startswith("#"):
        k, v = line.split("=", 1)
        cfg[k.strip().upper()] = v.strip()
repo = cfg.get("GITHUB_REPO", "")
if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or repo.startswith("your-github-username"):
    fail("Open publish_config.txt and set GITHUB_REPO=yourname/yourrepo first.")
mandatory = cfg.get("MANDATORY", "no").lower() in ("yes", "true", "1")

version = re.search(r'^VERSION = "([^"]+)"', SRC.read_text(encoding="utf-8"), re.M).group(1)
notes = (ROOT / "release_notes.txt").read_text(encoding="utf-8").strip()
tag = f"v{version}"
print(f"Publishing {tag} to github.com/{repo}  (mandatory={mandatory})\n")

# check the tag doesn't exist yet
gh = shutil.which("gh")
if gh and subprocess.run([gh, "release", "view", tag, "-R", repo],
                         capture_output=True).returncode == 0:
    fail(f"Release {tag} already exists. Raise VERSION in gemini_grammar_fix.py first.")

(ROOT / "build_config.py").write_text(
    f'UPDATE_REPO = "{repo}"\nMANIFEST_URL = ""\n', encoding="utf-8")

print("[1/3] Building exe...")
r = subprocess.run([sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onefile",
                    "--noconsole", "--name", "GeminiGrammarFix", "--icon", "app.ico",
                    "--add-data", "app.ico;.", "--collect-all", "customtkinter",
                    "--hidden-import", "pystray._win32",
                    "--hidden-import", "keyring.backends.Windows",
                    "--hidden-import", "build_config", "gemini_grammar_fix.py"], cwd=ROOT)
if r.returncode:
    fail("PyInstaller failed - see messages above.")
exe = ROOT / "dist" / "GeminiGrammarFix.exe"

print("[2/3] Writing latest.json...")
sha = hashlib.sha256(exe.read_bytes()).hexdigest()
manifest = {
    "version": version,
    "url": f"https://github.com/{repo}/releases/download/{tag}/GeminiGrammarFix.exe",
    "sha256": sha,
    "notes": notes,
    "mandatory": mandatory,
    "published": datetime.date.today().isoformat(),
}
(ROOT / "dist" / "latest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

print("[3/3] Publishing...")
if not gh:
    print(f"""
GitHub CLI not found, so upload by hand:
  1. Open https://github.com/{repo}/releases/new
  2. Tag: {tag}   Title: Gemini Grammar Fix {version}
  3. Drag in BOTH files from the dist folder:
       GeminiGrammarFix.exe
       latest.json
  4. Paste the release notes, keep "Set as the latest release" ticked, click Publish.
""")
    sys.exit(0)
r = subprocess.run([gh, "release", "create", tag, str(exe), str(ROOT / "dist" / "latest.json"),
                    "-R", repo, "--title", f"Gemini Grammar Fix {version}",
                    "--notes", notes, "--latest"])
if r.returncode:
    fail("Upload failed. Run 'gh auth login' once, then run release.bat again.")
print(f"""
Published {tag}!
Download link for new users:  https://github.com/{repo}/releases/latest
Existing users get the update popup within 6 hours, or at their next start.
""")
