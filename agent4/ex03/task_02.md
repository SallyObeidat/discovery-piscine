## Task Name
English Interview Practice Assistant

## Context
I am a fresh graduate preparing for job interviews, especially in customer support and networking positions. I need to practice answering interview questions in English to improve my speaking confidence, vocabulary, and ability to express my ideas clearly.

## Input
An interview question in English and the user's answer in English.

## Expected Output
The tool should provide:
1. **Grammar Correction:** Identify and correct grammatical mistakes.
2. **Improved Answer:** Rewrite the answer using simple and natural English.
3. **Feedback:** Explain what was good and what needs improvement.
4. **Useful Vocabulary:** Suggest useful words or expressions related to the question.
5. **Overall Evaluation:** Give a short evaluation of the answer.

The tone should be friendly, supportive, and educational.

## Constraints
- Use simple and clear English.
- Do not use unnecessarily advanced vocabulary.
- Preserve the original meaning of the user's answer.
- Do not invent personal experiences or qualifications.
- Focus on helping the user communicate confidently.
- Explain corrections clearly.
- Do not make the user feel discouraged by mistakes.

## Example

**Input:**

Question: Tell me about yourself.

Answer: I graduated from university and I studied network engineering. I am interesting in learning new things.

**Ideal Output:**

**1. Grammar Correction:**

"I am interesting" should be "I am interested".

**2. Improved Answer:**

"I recently graduated with a degree in Network and Information Security Engineering. I am interested in learning new things and developing my technical skills."

**3. Feedback:**

Your answer is clear and relevant. You introduced your educational background, but you can improve it by mentioning your career goals.

**4. Useful Vocabulary:**
- Graduated: تخرجت.
- Technical skills: المهارات التقنية.
- Career goals: الأهداف المهنية.

**5. Overall Evaluation:**

Good start! Your answer is understandable, with a small grammar mistake.
## Tool 02
### Prompt Used

Based on the provided tool_template.py, generate a complete Python script named tool_02.py.

TASK:
Create an AI English Interview Practice Assistant that helps fresh graduates prepare for job interviews and improve their English communication skills.

INPUT:
1. Ask the user to enter an interview question in English.
2. Ask the user to enter their answer in English.
3. Support multi-line answers.
4. Stop collecting the answer when the user presses Enter twice.
5. Validate that both the question and answer are not empty.

AI BEHAVIOR:
Act as a friendly, supportive, and patient English interview coach.

Provide exactly five sections:
1. Grammar Correction: Identify mistakes, show incorrect and correct forms, and explain them simply.
2. Improved Answer: Rewrite using simple, natural, professional English while preserving the original meaning.
3. Feedback: Explain strengths, areas for improvement, and practical advice.
4. Useful Vocabulary: Suggest 3–5 useful expressions with simple explanations, Arabic meanings, and examples when useful.
5. Overall Evaluation: Evaluate grammar, clarity, relevance, and communication. Give a score out of 10 with a brief explanation.

CONSTRAINTS:
- Use simple and clear English.
- Preserve the user's original meaning.
- Never invent personal experiences, qualifications, or skills.
- Do not change facts.
- Be friendly and supportive.
- Focus on improving confidence.
- Do not answer interview questions on behalf of the user.

TECHNICAL REQUIREMENTS:
- Follow the provided tool_template.py structure.
- Use Python standard libraries only.
- Load GROQ_API_KEY from .env.
- Set GROQ_MODEL = "openai/gpt-oss-120b".
- Set TOOL_SECTION = "TOOL_02_OUTPUT".
- Set HTML_OUTPUT_FILE = "dashboard/index.html".
- Keep the API request structure and error handling.
- Keep inject_into_dashboard().
- Display feedback in the terminal.
- Inject feedback into the correct dashboard section.
- Handle empty input and API errors.
- Do not expose the API key.
- Do not use additional packages.

OUTPUT:
Provide the complete Python code only, named tool_02.py, with all required functions and no placeholders.
### Fixes and Attempts

The first test failed with a 403 API error (error code 1010).
Creating a new API key did not solve the issue.
Adding a custom User-Agent header to the API request resolved the connection problem.
The second test completed successfully and generated all five required sections.
The generated feedback was also injected successfully into the dashboard.

### Tool Benefits

This tool helps fresh graduates practice English interview questions and improve their grammar, vocabulary, and communication skills.
It also provides personalized feedback and an improved version of their answers, helping them become more confident in job interviews.
### Difference Between Tool 01 and Tool 02

Tool 01 is an AI Study Assistant that helps students understand technical study materials through simple explanations, summaries, key terms, and exam notes.

Tool 02 is an AI English Interview Practice Assistant that helps fresh graduates improve their interview answers through grammar correction, improved answers, feedback, vocabulary suggestions, and evaluation.

The second tool is different because it focuses on English communication and job interview preparation rather than understanding study materials.

### Integration Between the Two Tools

The two tools complement each other by supporting different stages of learning and career preparation.

Tool 01 helps users understand technical concepts, while Tool 02 helps them communicate their knowledge more clearly and confidently during job interviews.