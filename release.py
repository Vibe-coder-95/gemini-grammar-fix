"""Build GeminiGrammarFix.exe + latest.json and publish them to the GitHub repository.
Users download   download/GeminiGrammarFix.exe   and every installed copy reads
latest.json   from the main branch to find updates. Run through release.bat."""
import datetime, hashlib, json, re, shutil, subprocess, sys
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

old = ROOT / "latest.json"
if old.exists():
    published = json.loads(old.read_text(encoding="utf-8")).get("version", "0")
    as_tuple = lambda v: tuple(int(x) for x in re.findall(r"\d+", v))
    if as_tuple(version) <= as_tuple(published):
        fail(f"Version {version} is not newer than the published {published}. "
             f"Raise VERSION in gemini_grammar_fix.py first.")
print(f"Publishing v{version} to github.com/{repo}  (mandatory={mandatory})\n")

extra = ""
gfile = ROOT / "google_config.txt"          # private, never committed (see .gitignore)
if gfile.exists():
    for line in gfile.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            if k.strip() in ("GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "USERS_ENDPOINT"):
                extra += f'{k.strip()} = "{v.strip()}"\n'
else:
    print("NOTE: google_config.txt not found - this build has no Google sign-in.")
(ROOT / "build_config.py").write_text(f'UPDATE_REPO = "{repo}"\nMANIFEST_URL = ""\n' + extra,
                                      encoding="utf-8")
print("[1/3] Building exe...")
r = subprocess.run([sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onefile",
                    "--noconsole", "--name", "GeminiGrammarFix", "--icon", "app.ico",
                    "--add-data", "app.ico;.", "--collect-all", "customtkinter",
                    "--hidden-import", "pystray._win32", "--hidden-import",
                    "keyring.backends.Windows", "--hidden-import", "build_config",
                    "gemini_grammar_fix.py"], cwd=ROOT)
if r.returncode:
    fail("PyInstaller failed - see messages above.")

print("[2/3] Writing download/, versions archive, latest.json and CHANGELOG.md...")
versions_dir = ROOT / "download" / "versions"
versions_dir.mkdir(parents=True, exist_ok=True)
exe = ROOT / "download" / "GeminiGrammarFix.exe"                  # always the newest
archived = versions_dir / f"GeminiGrammarFix_v{version}.exe"      # kept forever
shutil.copy2(ROOT / "dist" / "GeminiGrammarFix.exe", exe)
shutil.copy2(exe, archived)
manifest = {
    "version": version,
    "url": f"https://github.com/{repo}/raw/main/download/versions/{archived.name}",
    "sha256": hashlib.sha256(archived.read_bytes()).hexdigest(),
    "notes": notes,
    "mandatory": mandatory,
    "published": datetime.date.today().isoformat(),
}
old.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

hist_file = versions_dir / "versions.json"
history = json.loads(hist_file.read_text(encoding="utf-8")) if hist_file.exists() else []
history = [manifest] + [h for h in history if h.get("version") != version]
hist_file.write_text(json.dumps(history, indent=2), encoding="utf-8")
lines = ["# Version history", "",
         f"**Latest:** [Download GeminiGrammarFix.exe](https://github.com/{repo}/raw/main/"
         f"download/GeminiGrammarFix.exe)", "",
         "Older versions are kept here in case you need to go back. Installed apps update "
         "themselves automatically.", ""]
for h in history:
    lines += [f"## v{h['version']} - {h['published']}", "",
              f"[Download v{h['version']}]({h['url']}) · SHA-256: `{h['sha256']}`", ""]
    lines += h["notes"].splitlines() + [""]
(ROOT / "CHANGELOG.md").write_text("\n".join(lines), encoding="utf-8")

print("[3/3] Publishing...")
git = shutil.which("git")
if not git or not (ROOT / ".git").exists():
    print(f"""
Git isn't set up here, so upload by hand:
  1. Open https://github.com/{repo}/upload/main/download and upload download\\GeminiGrammarFix.exe
  2. Open https://github.com/{repo}/upload/main/download/versions and upload
     download\\versions\\{archived.name} and versions.json
  3. Open https://github.com/{repo}/upload/main and upload latest.json and CHANGELOG.md
     (and gemini_grammar_fix.py / release_notes.txt if you changed them)
  4. Click "Commit changes" each time.
""")
    sys.exit(0)
subprocess.run([git, "add", "download", "latest.json", "CHANGELOG.md",
                "gemini_grammar_fix.py", "release_notes.txt"], cwd=ROOT, check=True)
subprocess.run([git, "commit", "-m", f"Release v{version}"], cwd=ROOT, check=True)
if subprocess.run([git, "push"], cwd=ROOT).returncode:
    fail("Push failed - check that you're signed in to GitHub, then run release.bat again.")
print(f"""
Published v{version}!
Download link: https://github.com/{repo}/raw/main/download/GeminiGrammarFix.exe
Project page:  https://github.com/{repo}
Installed copies show the update popup at their next start, or within 6 hours.
""")
