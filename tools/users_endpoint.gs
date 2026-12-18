// Gemini Grammar Fix - user registration endpoint.
// Receives a Google ID token from the app, checks it with Google, and adds one row per
// user to the "Users" sheet. Users already in the sheet are not added again.
const CLIENT_ID = 'YOUR_CLIENT_ID.apps.googleusercontent.com';
const SHEET_ID = 'YOUR_SHEET_ID';
const SHEET_NAME = 'Users';
const HEADERS = ['Email', 'Name', 'Photo', 'Google ID', 'First sign-in'];

function doPost(e) {
  try {
    const body = JSON.parse(e.postData.contents || '{}');
    const res = UrlFetchApp.fetch('https://oauth2.googleapis.com/tokeninfo?id_token=' +
        encodeURIComponent(body.id_token || ''), {muteHttpExceptions: true});
    if (res.getResponseCode() !== 200) return reply({ok: false, error: 'bad token'});
    const t = JSON.parse(res.getContentText());
    if (t.aud !== CLIENT_ID || !t.email) return reply({ok: false, error: 'wrong app'});

    const lock = LockService.getScriptLock();
    lock.waitLock(20000);
    try {
      const ss = SpreadsheetApp.openById(SHEET_ID);
      let sh = ss.getSheetByName(SHEET_NAME);
      if (!sh) {
        sh = ss.insertSheet(SHEET_NAME);
        sh.appendRow(HEADERS);
        sh.setFrozenRows(1);
        sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
      }
      const emails = sh.getLastRow() > 1 ?
          sh.getRange(2, 1, sh.getLastRow() - 1, 1).getValues().map(r => r[0]) : [];
      const i = emails.indexOf(t.email);
      if (i < 0) {
        sh.appendRow([t.email, t.name || '', t.picture || '', t.sub || '', new Date()]);
      }
    } finally {
      lock.releaseLock();
    }
    return reply({ok: true});
  } catch (err) {
    return reply({ok: false, error: String(err)});
  }
}

function doGet() {
  return reply({ok: true, service: 'Gemini Grammar Fix users'});
}

function reply(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
      .setMimeType(ContentService.MimeType.JSON);
}
