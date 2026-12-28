# Error-Message Bioinformatics Assistant

## What it does
Users paste an error message they get from the command line together with their operating system. The assistant explains the likely cause of the error and suggests troubleshooting steps tailored to the operating system.

## Who it is for
Beginner bioinformaticians and students, especially those new to coding.

## How it works
1. The browser sends the error message and operating system to the app.
2. The app sends them to Google's Gemini model with a system prompt that guides its response.
3. Gemini generates a reply.
4. The app converts the reply from Markdown to HTML and displays it.

No model was trained for this project. It uses an existing model through the Gemini API.

## Tools used
Python, Flask, Gemini API, markdown-it-py, Render

## Files
- `app.py`: the web application
- `templates/index.html`: the web page
- `ask.py`: an earlier command-line version
- `requirements.txt`: the libraries needed

## Limitations
- The AI can be wrong, so check suggestions before running commands.
- It does not remember previous questions.
- It may be unavailable when Gemini is busy.
- The free hosting is slow to wake after being idle.
- Do not paste private information, as it is sent to Google.

## Live app
https://error-assistant.onrender.com/