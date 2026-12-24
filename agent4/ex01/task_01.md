## Task Name
Study Assistant

## Context
I regularly study technical subjects and need help understanding complex concepts, especially in networking and information technology. I use this tool to simplify difficult study materials, summarize important information, and prepare for exams more efficiently.

## Input
A text containing study material, such as lecture notes, technical explanations, or course content. The user can paste the text directly into the tool.

## Expected Output
The tool should provide:
1. **Simple Explanation:** A clear explanation of the content in Arabic using simple language.
2. **Summary:** A short summary of the main ideas.
3. **Key Terms:** Important technical terms in English with their Arabic meanings.
4. **Important Notes:** The most important points to remember for exams.

The tone should be friendly, simple, and educational.

## Constraints
- Never invent information that is not included in the provided material.
- Explain concepts in simple Arabic.
- Keep technical terms in English and provide their Arabic meanings.
- Do not assume the user has previous knowledge of the subject.
- Preserve the original meaning of the study material.
- If information is unclear or missing, mention that instead of guessing.

## Example

**Input:**

DNS translates domain names into IP addresses.

**Ideal output:**

**1. Simple Explanation:**

DNS (Domain Name System) هو نظام يحوّل أسماء المواقع إلى عناوين IP حتى تتمكن الأجهزة من الوصول إلى المواقع.

**2. Summary:**

DNS translates domain names into IP addresses.

**3. Key Terms:**
- DNS: نظام أسماء النطاقات.
- Domain Name: اسم النطاق.
- IP Address: عنوان بروتوكول الإنترنت.

**4. Important Notes:**
- DNS translates domain names into IP addresses.
## Tool 01

### Prompt Used
Based on the provided tool_template.py, generate a complete Python script named tool_01.py.

TASK:
Create an AI Study Assistant that helps students understand technical study materials.

INPUT:
- Ask the user to paste study material.
- Support multi-line input.
- Stop collecting input when the user presses Enter twice.

AI BEHAVIOR:
The AI must act as a friendly educational assistant.

It must provide four sections:

1. Simple Explanation:
   Explain the study material in simple Arabic that is easy for students to understand.

2. Summary:
   Provide a short summary of the most important ideas.

3. Key Terms:
   Extract important technical terms in English and provide their Arabic meanings and brief explanations.

4. Important Notes:
   Highlight important information that students should focus on for exams.

CONSTRAINTS:
- Do not invent information that is not included in the provided study material.
- Do not add unsupported facts or assumptions.
- Preserve the original meaning of the study material.
- If information is unclear or missing, mention that instead of guessing.
- Keep the explanation simple, clear, and well-organized.
- The four required sections must always appear in the output.

TECHNICAL REQUIREMENTS:
- Follow the structure and coding style of the provided tool_template.py.
- Use the existing Groq API configuration.
- Load GROQ_API_KEY from the .env file.
- Keep the API key validation and error handling.
- Use the existing call_ai() function structure.
- Keep the inject_into_dashboard() functionality.
- Set TOOL_SECTION = "TOOL_01_OUTPUT".
- Save the generated output inside dashboard/index.html using the existing HTML markers.
- Print the generated study guide clearly in the terminal.
- Handle empty input and API errors properly.
- Do not install or use additional packages.
- Use the existing Python libraries and urllib/json for API requests.

OUTPUT:
Return the complete Python code only.
Do not omit any required functions.
Do not use placeholders.

### Fixes and Attempts
The generated script worked successfully after testing.
The first test showed an error because no study material was provided.
After providing valid study material, the tool generated all four required sections successfully.

### Tool Benefits
This tool helps students understand technical study materials through simple Arabic explanations and organized summaries.
It also extracts important English technical terms and highlights exam notes, saving students time during revision.