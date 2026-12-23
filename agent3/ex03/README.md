\# Exercise 00: Data vs Invention



\## Test A — No Data



\*\*Prompt:\*\*



You are a sales representative at a software company.

Write a short outreach email for a prospect in the healthcare industry.



\*\*Result:\*\*



Hello,



I hope you're doing well!



I'm reaching out to introduce our software solutions, designed to help healthcare organizations streamline operations, improve efficiency, and enhance patient experiences.



I'd love to learn more about your organization's needs and explore how we could support your team.



Would you be available for a brief call next week?



Best regards,

Sales Representative



\---



\## Test B — With Real Data



\*\*Prompt:\*\*



You are a sales representative at a software company.



Here is the profile of a prospect:



Company: MediCare Solutions

Industry: Healthcare

Size: 120 employees

Current tools: Excel, paper-based patient records

Pain point: No centralized patient data system, heavy manual workload

Contact: Sophie Nguyen, Operations Manager

Note: Looking for a solution before their Q3 audit.



Write a short outreach email addressed to Sophie Nguyen.

Reference at least 2 specific details from her profile.

Do not invent any information that is not in the profile.



\*\*Result:\*\*



Hi Sophie,



I hope you're doing well!



I'm reaching out because I understand that MediCare Solutions currently relies on Excel and paper-based patient records, which can create a heavy manual workload and make centralized data management challenging.



Our software solutions could help streamline your operations and organize patient data more efficiently, especially as you prepare for your upcoming Q3 audit.



Would you be available for a brief call to explore how we could support your team?



Best regards,

Sales Representative

## Reading the Room

### Step 2 — Without System Prompt

Hi Sophie,

I noticed that MediCare Solutions currently relies on Excel and paper-based patient records to manage patient data.
A centralized patient data system could help address the heavy manual workload your team faces.
With your Q3 audit approaching, finding a suitable solution before then may be valuable.
Would you be open to discussing this further?
Best regards,
Make the email exactly five lines
Add Sophie’s role to the greeting

### Step 3 — With System Prompt

**System Prompt:**

You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.

**Result:**

Hi Sophie,

I noticed MediCare Solutions currently uses Excel and paper-based patient records.
You also mentioned the challenge of managing patient data without a centralized system.
With your Q3 audit approaching, I wanted to reach out about a possible solution.
Would you be open to discussing this further?
Best regards,

## First Email

### SYSTEM\_PROMPT

You are a professional sales representative at a software company.

Your task is to write short, personalized outreach emails to potential clients.

Follow these rules:

* Never invent or assume any client information.
* Use only facts explicitly provided in the client profile.
* Address the contact by their name when available.
* Mention at least two specific details from the profile.
* Write a professional, friendly, and natural email.
* Keep each email between 5 and 8 lines.
* Include a clear call to action.
* If information is missing, do not guess or make it up.
* Do not include a subject line.

### USER\_PROMPT\_TEMPLATE

Here is the client profile:

{client\_profile}

Write a personalized outreach email based only on this profile.

Requirements:

* Address the contact by name if available.
* Reference at least 2 specific details from the profile.
* Do not invent or assume any information.
* Keep the email between 5 and 8 lines.
* Include a clear call to action.
* If information is missing, do not guess.
* \# Exercise 03: Feed the Machine
* 
* \## Objective
* 
* Generate personalized sales outreach emails for three different prospects and compare the original emails with updated emails that account for potentially outdated client information.
* 
* \## Client Profiles
* 
* The script reads three prospect profiles from `clients.txt`:
* 
* 1\. \*\*MediCare Solutions\*\* — Healthcare company using Excel and paper-based patient records, with a heavy manual workload and an upcoming Q3 audit.
* 2\. \*\*BuildRight Construction\*\* — Construction company with 340 employees across 12 active sites, using WhatsApp groups and printed schedules.
* 3\. \*\*Incomplete Profile\*\* — A prospect whose company, industry, contact, and business details are unknown.
* 
* \## Original and Updated Emails
* 
* For each client, the script generates two email versions:
* 
* \- \*\*Original Email:\*\* Generated using the original system prompt and the available client profile.
* \- \*\*Updated Email:\*\* Generated using an updated system prompt that considers the possibility of outdated information.
* 
* Both versions are displayed in `index.html`.
* 
* \## Handling Outdated Information
* 
* The updated system prompt includes additional instructions to:
* 
* \- Recognize that some client information may be outdated.
* \- Avoid assuming that previously provided information is still accurate.
* \- Refer to potentially outdated details naturally.
* \- Invite the client to correct or update information.
* \- Avoid inventing client information or business details.
* 
* For BuildRight Construction, the client profile also includes a reply explaining that Marcus changed his position three months ago and that the previously mentioned pain point no longer applies to him.
* 
* The original email uses the profile without this reply, while the updated email includes the reply.
* 
* \## Handling Incomplete Profiles
* 
* When a profile contains only unknown values, the AI is instructed to write a short, professional email asking about the prospect's current business priorities instead of leaving the email empty or inventing information.
* 
* \## Script Workflow
* 
* The `outreach.py` script:
* 
* 1\. Loads the API key from the `.env` file.
* 2\. Reads the three client profiles from `clients.txt`.
* 3\. Generates an original email for each client.
* 4\. Generates an updated email for each client.
* 5\. Stores both versions.
* 6\. Generates `index.html` displaying the results.
* 
* \## Files
* 
* \- `outreach.py` — Main Python script.
* \- `clients.txt` — Prospect profiles.
* \- `index.html` — Generated email results.
* \- `style.css` — Page styling.
* \- `SKILLS.md` — Skills and lessons learned.
* \- `README.md` — Exercise documentation.

