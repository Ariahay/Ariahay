/* All Time Healthcare: private inbox for requests sent from the website.
   Each request becomes one row in this Google Sheet, and the store gets a short email saying a request came in.
   Setup steps are in the README next to this file. */

const NOTIFY = '';   // who gets the short email. Leave empty to use the account that sets this up. For two people: 'one@example.com,two@example.com'

const TYPES = {'Equipment or supplies':'New request from the website','Repair':'New repair request from the website','Rental pickup':'New rental pickup request from the website'};   // each kind of request and the subject of its email
const TAB = 'Requests', ZONE = 'America/Los_Angeles';
const HEADINGS = ['Received','Called back','Type','Name','Phone','Best time to call','Who it is for','Items','Note','Language','Request number'];

/* Run this once from the editor. It makes the Requests tab, remembers this Sheet and sends a test email. */
function setup() {
  const book = SpreadsheetApp.getActiveSpreadsheet();
  book.setSpreadsheetTimeZone(ZONE);
  const sheet = book.getSheetByName(TAB) || book.insertSheet(TAB,0);
  if (!sheet.getLastRow()) {
    sheet.appendRow(HEADINGS);
    sheet.setFrozenRows(1);
    sheet.getRange(1,1,1,HEADINGS.length).setFontWeight('bold');
  }
  PropertiesService.getScriptProperties().setProperty('SHEET',book.getId());
  notify('Test: your website inbox is ready','This is a test. When a customer sends a request, you will get an email like this one with a link to the list.',book);
}

/* The website sends each request here. It answers ok only after the request is saved. */
function doPost(e) {
  let ok = false;
  try {ok = save(JSON.parse(e.postData.contents));} catch (err) {console.error('Request not saved: ' + err.name);}   // never log what the customer wrote
  return ContentService.createTextOutput(JSON.stringify({ok})).setMimeType(ContentService.MimeType.JSON);
}

/* Opening the link in a browser shows whether the inbox is on. */
function doGet() {
  const on = PropertiesService.getScriptProperties().getProperty('SHEET');
  return ContentService.createTextOutput(on ? 'The request inbox is on.' : 'Almost ready. Run "setup" once in the editor.');
}

function save(r) {
  // the ' in front makes Google Sheets keep the words exactly as typed, never as a formula or a date
  const text = (v,max) => {const t = String(v ?? '').trim().slice(0,max); return t && "'" + t;};
  const name = text(r.name,120), phone = text(r.phone,40), id = String(r.id ?? '');
  if (!name || phone.replace(/\D/g,'').length < 10 || !/^[a-z0-9]{8,40}$/.test(id)) return false;
  const now = new Date(), type = Object.keys(TYPES).includes(r.type) ? r.type : 'Equipment or supplies', lock = LockService.getScriptLock();
  let book;
  lock.waitLock(20000);
  try {
    book = SpreadsheetApp.openById(PropertiesService.getScriptProperties().getProperty('SHEET'));
    const sheet = book.getSheetByName(TAB);
    if (sheet.createTextFinder(id).matchEntireCell(true).findNext()) return true;   // already saved: the customer pressed Send again
    sheet.appendRow([now,'',type,name,phone,text(r.time,40),text(r.who,60),text(r.items,1000),text(r.note,3000),text(r.language,20),"'" + id]);
    const row = sheet.getLastRow();
    sheet.getRange(row,1).setNumberFormat('ddd, mmm d, yyyy h:mm am/pm');
    sheet.getRange(row,2).insertCheckboxes();
    SpreadsheetApp.flush();
  } finally {lock.releaseLock();}
  // The email says only that a request came in. Names, phone numbers and notes stay in the Sheet.
  try {notify(TYPES[type],'A request came in on ' + Utilities.formatDate(now,ZONE,"EEEE, MMMM d 'at' h:mm a") + '.',book);}
  catch (err) {console.error('Request saved, but the email did not go out: ' + err.name);}
  return true;
}

function notify(subject,words,book) {
  MailApp.sendEmail({to:NOTIFY || Session.getEffectiveUser().getEmail(),subject,body:words + '\n\nOpen the list:\n' + book.getUrl(),name:'All Time Healthcare website'});
}
