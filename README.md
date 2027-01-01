# Gemini Study Assistant

A Python CLI study assistant powered by the Gemini API (`gemini-3.5-flash-lite`) that generates quick revision notes, MCQ quizzes, and saves them to text files.

## Features
- Generates concise revision notes and multiple-choice (MCQ) practice quizzes from the terminal
- Saves generated study material directly to `.txt` files for offline revision
- Keeps API keys out of source control using `python-dotenv` and `.gitignore`

## Tech Stack
- **Language:** Python
- **AI SDK:** `google-genai` (`gemini-3.5-flash-lite`)
- **Config:** `python-dotenv`

## Project Structure
```text
gemini_study_assistant/
├── spark.py        # Main CLI script
└── .gitignore      # Excludes venv/ and .env
```

## Setup & Usage

1. **Clone the repository**
   ```bash
   git clone [https://github.com/aravinth-kumar-rk/gemini_study_assistant.git](https://github.com/aravinth-kumar-rk/gemini_study_assistant.git)
   cd gemini_study_assistant
   ```

2. **Create and activate a virtual environment**
   - Windows (PowerShell):
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - macOS / Linux:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**
   ```bash
   pip install google-genai python-dotenv
   ```

4. **Add your API key**  
   Create a `.env` file in the project folder and add your Gemini API key from Google AI Studio:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

5. **Run the assistant**
   ```bash
   python spark.py
   ```
