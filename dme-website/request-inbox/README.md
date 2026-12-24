# Request inbox

This lets the website's request form go straight to the store. Each request is saved as a row in a private Google Sheet, and the store gets a short email with a link to the list. The email never includes the customer's name, phone number or notes.

**It is off until the steps below are done.** Until then the form prepares a message for the customer to email or copy.

## What you need first

1. **Google Workspace** for the business, with email at your own web address. A free Gmail account cannot be used: Google's HIPAA agreement does not cover it.
2. **Google's HIPAA agreement, accepted.** In admin.google.com, open Account, Account settings, Legal and compliance, Security and Privacy Additional Terms. Accept the HIPAA Business Associate Amendment. Do this before any real request comes in.
3. **The website at its own web address.** The claude.ai preview cannot send to other places, so the form can only be switched on at your own address.

Have your compliance person confirm that this setup, and who can open the Sheet, fits your policies.

## Setting it up

1. Signed in to the Workspace account, open sheets.new and name the Sheet "Website requests". Share it only with staff who call customers back. Never use "Anyone with the link".
2. In the Sheet, open Extensions, Apps Script. Delete what is there, paste in everything from `Code.gs`, and save.
3. Choose `setup` next to the Run button and press Run. Allow the access it asks for. A "Requests" tab appears and a test email arrives.
4. Press Deploy, New deployment, and choose Web app. Set "Execute as" to **Me** and "Who has access" to **Anyone** (not "Anyone with Google account"). Press Deploy and copy the web app link, which ends in `/exec`.
5. Open that link in a private browser window. It should say "The request inbox is on."
6. In `index.html`, put the link between the quotes after `sendTo:`.
7. On the website, send one test request of each kind: equipment, a repair and a rental pickup. Check that all three rows and emails arrive, then delete the test rows.

If "Anyone" is not offered, or the link asks for a sign-in, check in admin.google.com that Drive sharing outside the organization and Apps Script are turned on.

## Using it

- Tick "Called back" when a request is done.
- Look at the Sheet once a day even if no email came. A request is always saved first; the email is only a reminder.
- To change who gets the email, edit `NOTIFY` in the script. After any change to the script, press Deploy, Manage deployments, Edit, choose New version, and Deploy. The link stays the same.
- If junk requests start coming in, make a new deployment, put its link in `sendTo`, and archive the old one.

If a request cannot be saved for any reason, the website tells the customer it did not go through and shows the phone number. It says "We got your request" only after the Sheet has it.
