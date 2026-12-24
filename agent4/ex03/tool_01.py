"""
tool_01.py
----------
AI Study Assistant - Agentic 4x0

Helps students understand technical study materials
by providing simple explanations, summaries, key terms,
and important exam notes in Arabic.
"""

import os
import re
import sys
import html

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

TEMPERATURE = 0.5
MAX_TOKENS = 1500

HTML_OUTPUT_FILE = "dashboard/index.html"

TOOL_SECTION = "TOOL_01_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:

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
        print("  Make sure your .env file exists.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:

    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":

        print()
        print("  [ERROR] GROQ_API_KEY is missing or invalid.")
        print("  Open .env and add your real API key.")
        print("  Get a free key at: https://console.groq.com")
        print()

        sys.exit(1)

    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:

    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt.strip()
            },
            {
                "role": "user",
                "content": user_prompt.strip()
            },
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print("  Sending your study material to the AI...")
    print("  Please wait...")

    try:

        with urllib.request.urlopen(req, timeout=60) as resp:

            data = json.loads(resp.read().decode("utf-8"))

            content = data["choices"][0]["message"]["content"].strip()

            if not content:
                print()
                print("  [ERROR] The AI returned an empty response.")
                print()
                sys.exit(1)

    except urllib.error.HTTPError as e:

        status = e.code
        body = e.read().decode("utf-8", errors="replace")

        if status == 401:

            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Check your key at https://console.groq.com")
            print()

        elif status == 429:

            print()
            print("  [ERROR] Too many requests (HTTP 429).")
            print("  Please wait and try again.")
            print()

        elif status == 404:

            print()
            print("  [ERROR] The requested AI model was not found (HTTP 404).")
            print("  Check the GROQ_MODEL configuration.")
            print()

        else:

            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()

        sys.exit(1)

    except urllib.error.URLError:

        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()

        sys.exit(1)

    except (KeyError, IndexError, ValueError):

        print()
        print("  [ERROR] Could not read the AI response.")
        print("  Please try again.")
        print()

        sys.exit(1)

    except TimeoutError:

        print()
        print("  [ERROR] The request timed out.")
        print("  Please try again.")
        print()

        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject output into dashboard (re-runnable)
# ============================================================

def inject_into_dashboard(content: str) -> None:

    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.exists(HTML_OUTPUT_FILE):

        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print("  Make sure the dashboard/ folder exists.")
        print()

        sys.exit(1)

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        html_content = f.read()

    if start_tag not in html_content:

        print()
        print(f"  [ERROR] Marker '{start_tag}' not found.")
        print("  Check TOOL_SECTION in your dashboard HTML file.")
        print()

        sys.exit(1)

    if end_tag not in html_content:

        print()
        print(f"  [ERROR] Marker '{end_tag}' not found.")
        print("  Check your dashboard HTML markers.")
        print()

        sys.exit(1)

    formatted = "\n".join(
        f"        <p>{html.escape(line.strip())}</p>"
        if line.strip() else ""
        for line in content.split("\n")
    ).strip()

    replacement = (
        f"{start_tag}\n"
        f"        {formatted}\n"
        f"        {end_tag}"
    )

    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        lambda match: replacement,
        html_content,
        count=1,
        flags=re.DOTALL,
    )

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)

    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# System Prompt
# ============================================================

SYSTEM_PROMPT = """
You are a friendly and patient AI Study Assistant.

Your job is to help students understand technical study
materials clearly and easily.

The student will provide study material.

You MUST organize your response into exactly FOUR sections:

1. Simple Explanation:
- Explain the provided material in simple Arabic.
- Explain ideas step by step.
- Assume the student has no previous knowledge.
- Make difficult concepts easier to understand.
- Preserve the original meaning.

2. Summary:
- Summarize the main ideas briefly.
- Include only the most important information.
- Avoid unnecessary details.

3. Key Terms:
- List the important technical terms in English.
- Provide the Arabic meaning of each term.
- Give a short explanation when necessary.

4. Important Notes:
- Highlight the most important information to remember.
- Focus on facts, definitions, concepts, and distinctions
  that are important for exams.
- Use clear bullet points.

IMPORTANT RULES:

- Use simple and understandable Arabic.
- Keep technical terms in English and provide their
  Arabic meanings.
- Never invent information that is not supported by
  the provided study material.
- Never add external facts or assumptions.
- Preserve the original meaning of the material.
- Do not assume the student has previous knowledge.
- If information is unclear, explain that it is unclear.
- If information is missing, explicitly mention that
  it is not provided in the material.
- Do not present guesses as facts.
- Do not skip important information.
- Be friendly, patient, and educational.

OUTPUT FORMAT:

Use clear headings exactly as follows:

1. Simple Explanation (الشرح المبسط)

2. Summary (الملخص)

3. Key Terms (المصطلحات الأساسية)

4. Important Notes (ملاحظات مهمة للامتحان)

Make the response readable and well-organized.
"""


# ============================================================
# Get multi-line input from the user
# ============================================================

def get_multiline_input(prompt: str) -> str:

    print()
    print(f"  {prompt}")
    print("  Paste your study material below.")
    print("  Press Enter twice when you finish.")
    print()

    lines = []
    prev_empty = False

    while True:

        try:

            line = input()

            if line == "" and prev_empty:
                break

            prev_empty = (line == "")

            lines.append(line)

        except EOFError:
            break

        except KeyboardInterrupt:

            print()
            print()
            print("  [INFO] Input cancelled by user.")
            print()

            sys.exit(0)

    return "\n".join(lines).strip()


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 55)
    print("             AI STUDY ASSISTANT")
    print("=" * 55)

    print()
    print("  Welcome! Let's make studying easier.")
    print()

    # Load environment variables
    load_env()

    # Get study material from the user
    user_input = get_multiline_input(
        "Enter your technical study material:"
    )

    # Handle empty input
    if not user_input:

        print()
        print("  [ERROR] No study material was provided.")
        print("  Please run the program again and paste")
        print("  your study material.")
        print()

        sys.exit(1)

    # Prepare the user prompt
    user_prompt = f"""
Analyze the following study material and help the student
understand it.

Follow all instructions in the system prompt.

Provide the four required sections:

1. Simple Explanation (الشرح المبسط)
2. Summary (الملخص)
3. Key Terms (المصطلحات الأساسية)
4. Important Notes (ملاحظات مهمة للامتحان)

Remember:
- Explain everything in simple Arabic.
- Keep technical terms in English with Arabic meanings.
- Use only the information provided.
- Do not invent missing information.

Study Material:

{user_input}
"""

    # Call the AI
    result = call_ai(SYSTEM_PROMPT, user_prompt)

    # Display the result in the terminal
    print()
    print("=" * 55)
    print("              YOUR STUDY GUIDE")
    print("=" * 55)
    print()

    print(result)

    print()
    print("=" * 55)
    print()

    # Inject the result into the dashboard
    inject_into_dashboard(result)

    print()
    print("  Your study guide is ready!")
    print("  You can also find it in dashboard/index.html.")
    print()