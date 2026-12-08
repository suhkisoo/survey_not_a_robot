// 〈Bear with Me〉 데모 플레이 설문 저장용 Apps Script
// 1. SHEET_ID를 스프레드시트 주소의 /d/ 뒤 문자열로 바꾼다.
// 2. 배포 → 새 배포 → 웹 앱, 실행 계정 "나", 액세스 "모든 사용자".
// 3. 나온 /exec 주소를 index.html의 CONFIG.ENDPOINT에 넣는다.

const SHEET_ID = '1mzePHhKzJBfg1rHJVlHslQIdyVdR4jciu7yebvrbtoQ';
const RESP_SHEET = 'responses';
const RESP_COLS = [
  'response_id', 'submitted_at', 'form_version', 'duration_sec',
  'q1_played',
  'q2_store', 'q2_cafe', 'q2_class',
  'q3_store', 'q3_cafe', 'q3_class',
  'q4_words', 'q5_stuck',
  'q6_methods', 'q7_phone_why', 'q7_other',
  'q8_context', 'q8_voice', 'q8_reaction', 'q8_bear', 'q8_phone', 'q8_quick', 'q8_gesture', 'q8_note', 'q8_caption',
  'q9_feedback', 'q9_how',
  'q10_method', 'q10_burden', 'q10_reuse',
  'q11_note', 'q11_why',
  'q12_store', 'q12_cafe', 'q12_class',
  'q13_change'
];

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    const raw = e && e.postData ? e.postData.contents : '';
    if (!raw || raw.length > 20000) return out({ ok: false, error: 'bad_request' });
    const data = JSON.parse(raw);
    if (data.hp) return out({ ok: true });
    lock.waitLock(20000);
    const ss = SpreadsheetApp.openById(SHEET_ID);
    if (data.kind === 'response') return out(saveResponse(ss, data));
    return out({ ok: false, error: 'unknown_kind' });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (ignore) {}
  }
}

function saveResponse(ss, data) {
  let sh = ss.getSheetByName(RESP_SHEET);
  if (!sh) sh = ss.insertSheet(RESP_SHEET);
  if (sh.getLastRow() === 0) sh.appendRow(RESP_COLS);
  const id = String(data.response_id || '');
  if (!id) return { ok: false, error: 'no_id' };
  const last = sh.getLastRow();
  if (last > 1) {
    const ids = sh.getRange(2, 1, last - 1, 1).getValues().map(function (r) { return r[0]; });
    if (ids.indexOf(id) !== -1) return { ok: true, duplicate: true };
  }
  const a = data.answers || {};
  const row = RESP_COLS.map(function (c) {
    if (c === 'response_id') return id;
    if (c === 'submitted_at') return new Date();
    if (c === 'form_version') return safe(data.form_version);
    return safe(a[c]);
  });
  sh.appendRow(row);
  return { ok: true };
}

function safe(v) {
  if (v === null || v === undefined) return '';
  if (Array.isArray(v)) v = v.join('; ');
  if (typeof v === 'number') return v;
  const s = String(v).slice(0, 2000);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function out(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
