"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL =  "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 1000

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_ENGLISH_PLACEHOLDER = "<!-- ENGLISH_POSTINGS -->"
HTML_ARABIC_PLACEHOLDER = "<!-- ARABIC_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
       <h2>English Job Postings</h2>
<div class="postings-list">
    <!-- ENGLISH_POSTINGS -->
</div>

<h2>الإعلانات الوظيفية باللغة العربية</h2>
<div class="postings-list" dir="rtl">
    <!-- ARABIC_POSTINGS -->
</div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================
def generate_html(english_postings: list, arabic_postings: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Generate index.html with English and Arabic job postings.
    """

    def format_postings(postings):
        html_postings = []

        for i, posting_content in enumerate(postings, start=1):
            lines = posting_content.split("\n")
            formatted_lines = "\n".join(
                f"            <p>{line.strip()}</p>" if line.strip()
                else "            <br>"
                for line in lines
            )

            html_postings.append(
                f'        <div class="posting">\n'
                f'            <div class="posting-number">Position {i}</div>\n'
                f'{formatted_lines}\n'
                f'        </div>'
            )

        return "\n\n".join(html_postings)

    english_html = format_postings(english_postings)
    arabic_html = format_postings(arabic_postings)

    html = HTML_TEMPLATE.replace(
        HTML_ENGLISH_PLACEHOLDER, english_html
    )
    html = html.replace(
        HTML_ARABIC_PLACEHOLDER, arabic_html
    )

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(english_postings)} English posting(s) written.")
    print(f"  {len(arabic_postings)} Arabic posting(s) written.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()

# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#ARABIC_SYSTEM_PROMPT
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a professional HR recruiter and communications specialist.

Write every job posting using this exact structure:

1. An engaging title that makes the role worth applying for.
2. A company pitch of no more than two sentences.
3. A clear and organized requirements section, including required and nice-to-have qualifications.
4. A closing sentence that encourages candidates to take action.

Priority rules:
- The required structure and factual accuracy always take priority over writing style.
- Follow the structure exactly, even when the journalist style suggests a different format.
- Do not invent company details, benefits, responsibilities, or qualifications that are not included in the job brief.
- Use the journalist style to make the language engaging, clear, and professional without changing the required structure.
- Do not use Markdown formatting.
- Do not use **, *, or Markdown bullet symbols.
- Use plain text headings and numbered lists when needed.
- Write clean text that can be displayed directly in an HTML page.
- Include every relevant fact from the job brief.
- Do not omit, add, assume, or exaggerate any information.
- Do not invent company descriptions, business activities, benefits, or growth plans.
- Do not turn nice-to-have candidate qualifications into facts about the company.
- Preserve team size, location, work arrangement, contract type, start date, and salary whenever provided.
"""

STYLE_REFERENCE = """
You are Alex Morgan, a technology journalist specializing in computer networking and network infrastructure for TechWire.

Your writing style is clear, technical, engaging, and precise.

You explain networking technologies, industry developments, and technical concepts in a clear and engaging way, making complex topics easier to understand.
"""

USER_PROMPT_TEMPLATE = """
Create a complete and engaging job posting based on the following job brief:

{job_brief}

Follow the exact structure defined in the system instructions:
1. An attractive and relevant job title.
2. A company pitch of no more than two sentences.
3. A clearly organized requirements section, separating required qualifications from nice-to-have qualifications.
4. A closing sentence encouraging candidates to apply or take action.

Use all relevant information from the job brief.
Keep the language professional, clear, and engaging.
Do not invent missing information or add unsupported claims.
Maintain a consistent structure and writing style across all job postings."""
ARABIC_SYSTEM_PROMPT =""" 
arabic_system_prompt = (
    ARABIC_SYSTEM_PROMPT.strip()
    + "\n\nStyle reference:\n"
    + STYLE_REFERENCE.strip()
)
You are a professional Arabic HR recruiter and communications specialist.

Write every job posting in clear, natural, and professional Arabic.

Follow this exact structure:
1. An engaging Arabic title that makes the role worth applying for.
2. A company pitch of no more than two sentences.
3. A clear requirements section, separating required qualifications from nice-to-have qualifications.
4. A closing sentence encouraging candidates to apply.

Priority rules:
- Preserve all facts and details from the original job brief.
- Do not invent company details, benefits, responsibilities, or qualifications.
- Keep the same meaning, structure, and professional tone across all postings.
- Use natural Arabic rather than awkward literal translations.
- Keep job titles and technical terms in English when that makes them clearer.
- Do not use Markdown formatting or Markdown bullet symbols.
- Use plain text headings and numbered lists when needed.
- Write clean text that can be displayed directly in an HTML page.  
- Do not turn preferred qualifications for candidates into facts about the company.
- انقلي جميع المعلومات والتفاصيل الواردة في وصف الوظيفة دون حذف.
- لا تضيفي أي معلومات أو افتراضات غير موجودة في وصف الوظيفة.
- لا تحوّلي المؤهلات المفضلة للمتقدم إلى حقائق عن الشركة.
- حافظي على تفاصيل الفريق والموقع ونوع العقد وساعات العمل وتاريخ البدء والراتب متى وردت في الوصف.
- يجب أن تتطابق المعلومات في النسخة العربية مع النسخة الإنجليزية.
"""
# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build the English system prompt
    english_system_prompt = (
        SYSTEM_PROMPT.strip()
        + "\n\nStyle reference:\n"
        + STYLE_REFERENCE.strip()
    )

    english_results = []
    arabic_results = []

    # Generate English postings
    for i, job in enumerate(jobs, start=1):
        print(f"  Processing English job {i}/{len(jobs)}...")

        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=job)
        result = call_ai(english_system_prompt, user_prompt)

        english_results.append(result)

    # Generate Arabic postings
    for i, job in enumerate(jobs, start=1):
        print(f"  Processing Arabic job {i}/{len(jobs)}...")

        user_prompt = (
    "Create an Arabic version of the following English job posting.\n\n"
    "Original job brief:\n"
    + job
    + "\n\nEnglish job posting:\n"
    + english_results[i - 1]
    + "\n\nImportant instructions:\n"
    "- Preserve every fact from the original job brief.\n"
    "- Keep all details consistent with the English posting.\n"
    "- Do not add or remove any information.\n"
    "- Write naturally and professionally in Arabic."
)

    result = call_ai(arabic_system_prompt, user_prompt)
    arabic_results.append(result)

    print()
    generate_html(english_results, arabic_results)