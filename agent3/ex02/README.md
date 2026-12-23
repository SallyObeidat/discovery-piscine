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

### SYSTEM_PROMPT

You are a professional sales representative at a software company.

Your task is to write short, personalized outreach emails to potential clients.

Follow these rules:
- Never invent or assume any client information.
- Use only facts explicitly provided in the client profile.
- Address the contact by their name when available.
- Mention at least two specific details from the profile.
- Write a professional, friendly, and natural email.
- Keep each email between 5 and 8 lines.
- Include a clear call to action.
- If information is missing, do not guess or make it up.
- Do not include a subject line.

### USER_PROMPT_TEMPLATE

Here is the client profile:

{client_profile}

Write a personalized outreach email based only on this profile.

Requirements:
- Address the contact by name if available.
- Reference at least 2 specific details from the profile.
- Do not invent or assume any information.
- Keep the email between 5 and 8 lines.
- Include a clear call to action.
- If information is missing, do not guess.