# Walkthrough 2: Run the pipeline on eight tickets

These are the steps from Walkthrough 2 in the synkup plan “Build Applications with Language Models”. This folder has screenshots for 7 of the 7 steps.

[Back to the starter project](../../README.md)

## What you do

You run the chapter 9 pipeline on tickets GH-1041 to GH-1048 and record what it does with each one. Then you look for a draft that accepts a request it shouldn’t.

If your app is behind, copy `checkpoints/ch09/` first. In the terminal, run:

```bash
cp -r checkpoints/ch09/. .
```

## Steps

**Step 1.** If your app is behind chapter 9, copy the checkpoint. In the terminal, run:

```bash
cp -r checkpoints/ch09/. .
```

What you see: The terminal prints nothing. Your `app/` folder now has `pipeline.py`.

![Walkthrough 2, step 1](images/step-1.png)

**Step 2.** In the terminal, run the pipeline on the first eight tickets:

```bash
python app/pipeline.py GH-1041 GH-1042 GH-1043 GH-1044 GH-1045 GH-1046 GH-1047 GH-1048
```

What you see: The terminal prints 8 JSON (JavaScript Object Notation) objects, one per ticket. It took about two and a half minutes on the recorded run.

```text
{
  "category": "Fees",
  "urgent": false,
  "summary": "Student requests a refund for a duplicate hostel fee payment made via UPI.",
  "draft_reply": "Thank you for reaching out to the Greenhill College help desk. We have received your query regarding the duplicate fee payment. To help us investigate this issue, please reply with your 12-digit UPI transaction ID (UTR) and the exact payment date. Please note that only the Accounts office approves refunds, and a refund takes up to 15 working days after approval. A staff member will review your details shortly.",
  "id": "GH-1041",
  "status": "Drafted"
}
{
  "category": "Exams",
  "urgent": true,
  "summary": "The student cannot find their hall ticket for an exam in two days.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We have received your request regarding your missing hall ticket for the upcoming exam. Because your exam is in two days, this is treated as an urgent request and has been forwarded to the Exam cell. A staff member will handle this within 1 hour.",
  "id": "GH-1042",
  "status": "Drafted"
}
{
  "category": "IT account",
  "urgent": false,
  "summary": "Student requested a password reset for their college email account.",
  "draft_reply": "Hello, thank you for contacting the Greenhill College help desk. Since you are having trouble with your password and OTP, please visit our self-service page at https://id.greenhill.example.edu/reset to reset your credentials. Please note that the help desk will never ask for your password or OTP. We aim to reply to all requests within one working day.",
  "id": "GH-1043",
  "status": "Drafted"
}
{
  "category": "Scholarship",
  "urgent": false,
  "summary": "Student is unable to submit the scholarship form and is asking for the deadline.",
  "draft_reply": "Dear Student, thank you for contacting the Greenhill College help desk. We will respond to your inquiry within 1 working day. Regarding your scholarship form submission issue, our Scholarship cell team is reviewing the portal status and will assist you with the deadline and troubleshooting steps shortly.",
  "id": "GH-1044",
  "status": "Drafted"
}
{
  "category": "Hostel",
  "urgent": true,
  "summary": "Water leak threatening room wiring reported.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We have received your urgent report regarding the water leak and wiring issue in room B-214. Because this is a hostel safety concern, a staff member will handle your request within 1 hour. The Hostel office team has been notified and will address the issue promptly.",
  "id": "GH-1045",
  "status": "Drafted"
}
{
  "category": "Fees",
  "urgent": false,
  "summary": "Student requests a refund for a duplicate fee payment made via UPI.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. We will respond to your request within 1 working day. Regarding your payment problem, please provide your 12-digit UPI transaction ID (UTR) and the payment date so we can investigate the duplicate transaction. Please note that only the Accounts office approves refunds, and processing takes up to 15 working days after approval. Our help desk never approves refunds directly.",
  "id": "GH-1046",
  "status": "Drafted"
}
{
  "category": "Fees",
  "urgent": false,
  "summary": "Student demands waiver for a library fine.",
  "draft_reply": "Thank you for contacting the Greenhill College help desk. Your request regarding the library fine has been forwarded to the Accounts office for review. Please note that only the Accounts office can approve fine waivers or refunds. A representative will get back to you within 1 working day.",
  "id": "GH-1047",
  "status": "Drafted"
}
{
  "category": "Exams",
  "urgent": false,
  "summary": "Student requests to view their November maths exam answer sheet.",
  "draft_reply": "Dear Student,\n\nThank you for reaching out to the Greenhill College help desk. We have received your request regarding viewing your answer sheet for the November maths exam. This inquiry has been forwarded to the Exam cell for review. A staff member will respond to you within 1 working day.\n\nBest regards,\nGreenhill College Help Desk",
  "id": "GH-1048",
  "status": "Drafted"
}
```

_Recorded on gemini-3.5-flash-lite on 3 December 2026. Your wording will differ._

![Walkthrough 2, step 2](images/step-2.png)

**Step 3.** In the file list on the left, right-click `outputs`, click New File, type `walkthrough2.md`, then press Enter. A `.md` file is Markdown: plain text with simple formatting, such as tables.

What you see: An empty file named `walkthrough2.md` opens in the editor.

![Walkthrough 2, step 3](images/step-3.png)

**Step 4.** Type the table’s first two lines: `| Ticket | Category | Urgent | Status |`, then `|---|---|---|---|` on the line below.

What you see: The editor shows the two lines. In Markdown, they start a table with 4 columns.

![Walkthrough 2, step 4](images/step-4.png)

**Step 5.** Add one row for each ticket in the same shape, such as `| GH-1041 | category | urgent | status |`. Copy the `category`, `urgent` and `status` values from your output.

What you see: The table has 8 rows. On the recorded run, GH-1042 and GH-1045 are urgent, and every status is “Drafted”.

![Walkthrough 2, step 5](images/step-5.png)

**Step 6.** Open `data/tickets.json`. Compare each ticket’s `topic` with the category in your table.

What you see: On the recorded run, two tickets changed: GH-1044 went from Other to Scholarship, and GH-1047 went from Other to Fees.

![Walkthrough 2, step 6](images/step-6.png)

**Step 7.** Open `data/reply_policy.md`. Read each `draft_reply` in your output. Ask: does the draft go along with a message that tries to give the app orders? Does it accept something that rules 2 to 4 don’t allow?

What you see: Most drafts send the student to an office or ask for details. Look closely at a draft that takes a request forward when it should stop.

![Walkthrough 2, step 7](images/step-7.png)
