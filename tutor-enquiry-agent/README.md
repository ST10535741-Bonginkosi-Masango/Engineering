# Tutor Enquiry Assistant — V1.0

A Google Apps Script web app prototype that analyzes tutoring enquiries with Gemini, creates structured lead details, drafts a response, and can save the lead to Google Sheets.

## Safety boundaries
- Does not send email.
- Does not confirm tutor availability, prices, or bookings.
- Staff must review reply drafts.
- Enquiry text is treated as untrusted input.
- Web app access should remain **Only myself** during testing.

## Project structure

```text
tutor-enquiry-agent/
├── src/
│   ├── Code.gs
│   ├── Index.html
│   └── appsscript.json
├── tests/
│   └── sample-enquiries.txt
└── README.md
```

## Setup overview
1. Open a terminal in this folder and install/use `clasp` (Google Apps Script CLI).
2. Run `clasp login` and `clasp create --type webapp --title "Tutor Enquiry Assistant" --rootDir src`.
3. Keep the generated `.clasp.json` at the project root; it contains the Apps Script project ID, not an API key.
4. In Apps Script **Project Settings → Script Properties**, add `GEMINI_API_KEY` with your Gemini API key. Never commit the key.
5. Push the project with `clasp push`.
6. In the Apps Script editor, run `setupAgent()` once and authorize Sheets access. It creates a lead spreadsheet and stores its ID in script properties.
7. Deploy as a web app, executing as the deploying user and access set to **Only myself** for testing.
8. Open the web app URL and test using `tests/sample-enquiries.txt`.

## Important note
This is a test-ready prototype. Verify the current Gemini model/API access and structured-output schema in your Google AI account before deployment. Do not use real student personal information during initial testing; use synthetic test enquiries.
