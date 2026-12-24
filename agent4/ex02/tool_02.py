
"""
tool_02.py
----------
AI English Interview Practice Assistant

Helps fresh graduates prepare for job interviews
by correcting grammar, improving answers, providing
feedback, suggesting useful vocabulary, and evaluating
their English communication skills.

Features:
    1. Grammar Correction
    2. Improved Answer
    3. Feedback
    4. Useful Vocabulary
    5. Overall Evaluation

The generated feedback is displayed in the terminal
and injected into the personal dashboard.
"""

import os
import sys
import json
import html
import urllib.request
import urllib.error


# ============================================================
# CONFIGURATION
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

GROQ_MODEL = "openai/gpt-oss-120b"

TEMPERATURE = 0.5

MAX_TOKENS = 1500

HTML_OUTPUT_FILE = "dashboard/index.html"

TOOL_SECTION = "TOOL_02_OUTPUT"


# ============================================================
# ENVIRONMENT CONFIGURATION
# ============================================================

def load_env():
    """
    Load environment variables from a .env file.

    Searches the script directory and its parent directories.
    Does not overwrite environment variables already defined.
    """

    current_dir = os.path.dirname(os.path.abspath(__file__))

    directories = [
        current_dir,
        os.path.dirname(current_dir),
        os.path.dirname(os.path.dirname(current_dir))
    ]

    for directory in directories:

        env_path = os.path.join(directory, ".env")

        if not os.path.isfile(env_path):
            continue

        try:
            with open(env_path, "r", encoding="utf-8") as file:

                for line in file:

                    line = line.strip()

                    if not line or line.startswith("#"):
                        continue

                    if "=" not in line:
                        continue

                    key, value = line.split("=", 1)

                    key = key.strip()
                    value = value.strip().strip('"').strip("'")

                    if key and key not in os.environ:
                        os.environ[key] = value

            return

        except OSError as error:
            print(f"Warning: Could not read .env file: {error}")


def get_api_key():
    """
    Retrieve the Groq API key from environment variables.

    Returns:
        str: The API key.

    Raises:
        ValueError: If the API key is missing.
    """

    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY was not found.\n"
            "Please create a .env file containing:\n"
            "GROQ_API_KEY=your_key_here"
        )

    return api_key


# ============================================================
# USER INPUT
# ============================================================

def get_interview_question():
    """
    Ask the user to enter an interview question.

    Returns:
        str: The interview question.
    """

    print("\n" + "=" * 60)
    print("       AI ENGLISH INTERVIEW PRACTICE ASSISTANT")
    print("=" * 60)

    print("\nLet's practice your English interview skills!")
    print("Enter an interview question in English.\n")

    while True:

        question = input("Interview Question: ").strip()

        if question:
            return question

        print("\nThe question cannot be empty. Please try again.\n")


def get_user_answer():
    """
    Collect a multi-line answer from the user.

    The user presses Enter twice to finish entering the answer.

    Returns:
        str: The complete interview answer.
    """

    print("\nEnter your answer in English.")
    print("You can write multiple lines.")
    print("Press Enter twice when you finish.\n")

    lines = []

    while True:

        try:
            line = input()

        except EOFError:
            break

        if line.strip() == "":

            if lines:
                break

            continue

        lines.append(line)

    answer = "\n".join(lines).strip()

    if not answer:
        print("\nYour answer cannot be empty.")

        return get_user_answer()

    return answer


# ============================================================
# AI SYSTEM PROMPT
# ============================================================

def build_system_prompt():
    """
    Create the system prompt that defines the AI behavior.

    Returns:
        str: The system prompt.
    """

    return """
You are a friendly, supportive, and patient English Interview Coach.

Your job is to help fresh graduates prepare for job interviews
and improve their English communication skills.

The user will provide:
1. An interview question in English.
2. Their own answer in English.

Analyze the user's answer carefully.

IMPORTANT RULES:

- Use simple, clear, and natural English.
- Avoid unnecessarily advanced vocabulary.
- Preserve the original meaning of the user's answer.
- Never invent personal experiences, qualifications,
  education, skills, or achievements.
- Never change facts provided by the user.
- Do not answer the interview question on behalf of the user.
- Improve the user's answer without changing their identity
  or adding information they did not provide.
- Explain mistakes in a friendly and understandable way.
- Focus on confidence and practical interview communication.
- Keep explanations concise and useful.
- If the answer contains no grammar mistakes, clearly say so.
- If the answer is already good, acknowledge its strengths.
- Always provide all five sections.
- Follow the exact section order below.

YOUR OUTPUT MUST CONTAIN EXACTLY THESE FIVE SECTIONS:

1. Grammar Correction:

Identify grammatical mistakes in the original answer.

For each mistake:
- Show the original incorrect expression.
- Show the correct expression.
- Briefly explain why the correction is needed.

If there are no mistakes, say:
"No significant grammar mistakes were found."

2. Improved Answer:

Rewrite the user's original answer using simple,
natural, and professional English.

Requirements:
- Preserve the original meaning.
- Keep all personal information accurate.
- Make the answer suitable for a real job interview.
- Do not add experiences, qualifications, or skills.
- Do not answer questions using information the user
  has not provided.

3. Feedback:

Explain:
- What the user did well.
- What could be improved.
- Practical ways to make the answer clearer and stronger.

Be specific and supportive.

4. Useful Vocabulary:

Suggest 3 to 5 useful English words or expressions
related to the interview question.

For each suggestion, include:
- The English word or expression.
- A simple English explanation.
- Its Arabic meaning.
- A short example when useful.

5. Overall Evaluation:

Evaluate the answer based on:
- Grammar.
- Clarity.
- Relevance to the question.
- Communication.

Give a score out of 10.

Explain the score briefly and encourage the user
to continue practicing.

SCORING GUIDELINES:

- 9-10: Excellent answer with clear communication
  and very few mistakes.
- 7-8: Good answer with some areas to improve.
- 5-6: Understandable answer but needs improvement.
- 3-4: Several problems affect clarity and communication.
- 1-2: The answer needs significant improvement.

Be honest but never discouraging.

FORMATTING REQUIREMENTS:

Use clear headings for the five sections.
Use bullet points where appropriate.
Make the output easy to read.
Do not include additional sections.
Do not repeat the original interview question unnecessarily.

Remember: You are an educational coach, not an interviewer
who answers questions for the candidate.
"""


# ============================================================
# GROQ API REQUEST
# ============================================================

def call_ai(question, answer):
    """
    Send the interview question and user's answer to Groq.

    Args:
        question (str): The interview question.
        answer (str): The user's interview answer.

    Returns:
        str: The AI-generated interview feedback.

    Raises:
        RuntimeError: If the API request fails.
    """

    api_key = get_api_key()

    system_prompt = build_system_prompt()

    user_prompt = f"""
Please analyze the following interview response.

INTERVIEW QUESTION:
{question}

USER'S ANSWER:
{answer}

Provide the complete feedback using exactly the five
required sections defined in your instructions.

Remember:
- Correct grammar mistakes.
- Improve the answer without changing its meaning.
- Do not invent personal information.
- Provide practical and supportive feedback.
- Suggest useful vocabulary with Arabic meanings.
- Give an honest score out of 10.
"""

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        GROQ_URL,
        data=data,
      headers={
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}",
    "User-Agent": "Agentic4-InterviewAssistant/1.0"
},
        method="POST"
    )

    try:

        with urllib.request.urlopen(request, timeout=90) as response:

            response_data = response.read().decode("utf-8")

            result = json.loads(response_data)

            feedback = result["choices"][0]["message"]["content"]

            if not feedback or not feedback.strip():
                raise RuntimeError(
                    "The AI returned an empty response. Please try again."
                )

            return feedback.strip()

    except urllib.error.HTTPError as error:

        error_message = error.read().decode(
            "utf-8", errors="replace"
        )

        if error.code == 401:
            raise RuntimeError(
                "Authentication failed. Please check your GROQ_API_KEY."
            )

        elif error.code == 429:
            raise RuntimeError(
                "API rate limit reached. Please wait before trying again."
            )

        elif error.code == 404:
            raise RuntimeError(
                "The requested AI model was not found. "
                "Please check the model configuration."
            )

        else:
            raise RuntimeError(
                f"Groq API error ({error.code}): {error_message}"
            )

    except urllib.error.URLError as error:

        raise RuntimeError(
            f"Connection error. Please check your internet connection: "
            f"{error.reason}"
        )

    except (KeyError, IndexError, json.JSONDecodeError) as error:

        raise RuntimeError(
            f"Could not process the AI response: {error}"
        )

    except TimeoutError:

        raise RuntimeError(
            "The API request timed out. Please try again."
        )


# ============================================================
# DASHBOARD INJECTION
# ============================================================

def inject_into_dashboard(content):
    """
    Inject the generated feedback into the correct dashboard section.

    The function replaces the content between the HTML markers:

        <!-- TOOL_02_OUTPUT_START -->
        <!-- TOOL_02_OUTPUT_END -->

    The original dashboard structure is preserved.

    Args:
        content (str): The generated AI feedback.

    Returns:
        bool: True if the dashboard was updated successfully.
    """

    dashboard_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        HTML_OUTPUT_FILE
    )

    start_marker = f"<!-- {TOOL_SECTION}_START -->"
    end_marker = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.isfile(dashboard_path):

        print(
            f"\nWarning: Dashboard file not found: {dashboard_path}"
        )

        return False

    try:

        with open(
            dashboard_path,
            "r",
            encoding="utf-8"
        ) as file:

            dashboard_html = file.read()

        if start_marker not in dashboard_html:

            print(
                f"\nWarning: Start marker not found: {start_marker}"
            )

            return False

        if end_marker not in dashboard_html:

            print(
                f"\nWarning: End marker not found: {end_marker}"
            )

            return False

        start_index = dashboard_html.find(start_marker)

        end_index = dashboard_html.find(
            end_marker,
            start_index + len(start_marker)
        )

        if end_index == -1:

            print("\nWarning: Invalid dashboard marker structure.")

            return False

        # Escape generated content to prevent HTML injection.
        escaped_content = html.escape(content)

        # Preserve line breaks and formatting.
        formatted_content = (
            '<div class="tool-output">'
            '<pre style="white-space: pre-wrap; '
            'overflow-wrap: break-word;">'
            f'{escaped_content}'
            '</pre>'
            '</div>'
        )

        updated_html = (
            dashboard_html[:start_index + len(start_marker)]
            + "\n"
            + formatted_content
            + "\n"
            + dashboard_html[end_index:]
        )

        with open(
            dashboard_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(updated_html)

        print("\nDashboard updated successfully!")

        return True

    except OSError as error:

        print(f"\nDashboard update error: {error}")

        return False


# ============================================================
# DISPLAY RESULTS
# ============================================================

def display_feedback(feedback):
    """
    Display the generated interview feedback in the terminal.

    Args:
        feedback (str): The AI-generated feedback.
    """

    print("\n")
    print("=" * 60)
    print("              YOUR INTERVIEW FEEDBACK")
    print("=" * 60)

    print("\n" + feedback)

    print("\n" + "=" * 60)
    print("           KEEP PRACTICING! YOU CAN DO IT!")
    print("=" * 60)


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    """
    Main execution function.

    1. Load the environment variables.
    2. Collect the interview question.
    3. Collect the user's multi-line answer.
    4. Validate the inputs.
    5. Send the information to the AI.
    6. Display the generated feedback.
    7. Inject the feedback into the dashboard.
    """

    try:

        # Step 1: Load environment variables.
        load_env()

        # Step 2: Collect the interview question.
        question = get_interview_question()

        # Step 3: Collect the user's answer.
        answer = get_user_answer()

        # Step 4: Validate inputs.
        if not question.strip() or not answer.strip():

            print("\nError: Both question and answer are required.")

            return

        # Step 5: Generate AI feedback.
        print("\nAnalyzing your interview answer...")
        print("Please wait while your English coach prepares feedback.")

        feedback = call_ai(question, answer)

        # Step 6: Display the results.
        display_feedback(feedback)

        # Step 7: Inject results into the dashboard.
        inject_into_dashboard(feedback)

        print("\nYour interview practice session is complete!")

    except ValueError as error:

        print(f"\nConfiguration Error:\n{error}")

    except RuntimeError as error:

        print(f"\nAPI Error:\n{error}")

    except KeyboardInterrupt:

        print("\n\nPractice session cancelled by the user.")

    except Exception as error:

        print(f"\nUnexpected error: {error}")


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
