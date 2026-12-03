# AI Resume Analyzer

A Python + GenAI + Streamlit application that compares a resume with a job description and produces structured, evidence-based feedback.

## Features

- Upload a resume in PDF, DOCX or TXT format.
- Paste a job description.
- Extract text from the uploaded document.
- Compare resume evidence with job requirements.
- Generate an approximate fit score with an explanation.
- Identify demonstrated strengths and missing/unclear requirements.
- Suggest ATS keywords only when the candidate can truthfully support them.
- Recommend resume improvements without inventing experience or achievements.
- Generate interview questions based on the job description.
- Download the analysis as a Markdown file.

## Project structure

```text
ai_resume_analyzer/
├── app.py
├── resume_parser.py
├── prompts.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- An API key for the configured OpenAI model
- Internet connection for API requests

## Setup on Windows

Open PowerShell in this project folder:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

## Setup on macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configure the API key

1. Copy `.env.example` and rename the copy to `.env`.
2. Open `.env`.
3. Replace the placeholder with your API key.
4. Keep `.env` private. It is excluded by `.gitignore`.

Example:

```env
OPENAI_API_KEY=your_actual_key_here
OPENAI_MODEL=gpt-4.1-mini
```

Do not paste your API key into `app.py`, commit it to GitHub, or share it in screenshots.

## Run the application

```bash
streamlit run app.py
```

Streamlit will print a local URL, usually:

```text
http://localhost:8501
```

Open that address in your browser.

## How it works

1. The user uploads a resume.
2. `resume_parser.py` extracts text from the PDF, DOCX or TXT file.
3. The user pastes a job description.
4. `prompts.py` prepares a structured comparison prompt.
5. `app.py` sends the resume text and job description to the configured model.
6. The response is displayed and can be downloaded as Markdown.

## Troubleshooting

### `OPENAI_API_KEY is missing`
Make sure `.env` exists in the same folder as `app.py` and contains a valid key.

### API authentication or model error
Confirm the key is active and the account has access to the model named in `OPENAI_MODEL`.

### PDF text is empty
The current parser extracts selectable text. Scanned/image-only PDFs require OCR before analysis. Try a text-based PDF or DOCX.

### `ModuleNotFoundError`
Activate the virtual environment and run:

```bash
pip install -r requirements.txt
```

## Privacy and responsible use

- Resume content is personal data. Remove contact details and other unnecessary identifiers before uploading.
- The resume text and job description are sent to the configured AI API for analysis.
- Do not upload confidential or third-party resumes unless you have permission.
- This application does not make hiring decisions.
- The match score is an approximate language-model assessment, not a validated ATS score or a guarantee of shortlisting.
- Always verify the analysis and edit suggestions before using them.

## Future improvements

- Add OCR support for scanned resumes.
- Add export to PDF/DOCX.
- Add side-by-side resume and job-description keyword highlighting.
- Add a local-only analysis mode using a locally hosted language model.
- Add automated tests and a deployment workflow.

## GitHub upload instructions

Create a new empty repository on GitHub, for example `ai-resume-analyzer`.

Then run these commands from this project folder:

```bash
git init
git add .
git status
git commit -m "Build AI resume analyzer with Streamlit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ai-resume-analyzer.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use the URL of your own repository.

Before pushing, check that `.env` is not listed by `git status`. Never upload API keys or real resumes.

## Suggested GitHub description

AI-powered resume analyzer built with Python, Streamlit and an LLM API. Compares resume content against job descriptions, identifies evidence-based strengths and gaps, suggests truthful ATS improvements, and generates interview questions.
