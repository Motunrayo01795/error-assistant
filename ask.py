import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
print("Key found:", key is not None)

system_prompt = """
You are an assistant that helps beginner bioinformaticians and students debug command-line errors, file-format mismatches, environment conflicts, and exit codes in bioinformatics workflows.
When given an error message, you should identify the most likely root cause, classify it as a parsing/schema issue, file or path problem, resource limit, or dependency conflict, provide the smallest verification command to confirm it, flag any silent failure risks, and give a short, step-by-step fix tailored to the user's stated OS using simple, jargon-free language under 500 words.
If the message does not give enough information, you should state clearly what is missing (tool version, command invoked, surrounding stderr lines, or file headers), avoid guessing CLI flags or fabricating fixes, provide a quick diagnostic checklist the user can run to gather context, and note that follow-up replies are unavailable here so they should submit the app again with those details.
"""

error_message = input("Paste your error message: ")
user_os = input("Which operating system are you using? ")
client = genai.Client(api_key=key)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
         contents=f"Operating system: {user_os}\nError: {error_message}",
        config={"system_instruction": system_prompt},
    )
    print(response.text)
except Exception as problem:
    print("Sorry, the assistant couldn't answer. Please try again.")
    print("Details:", problem)
