# AI Resume Analyzer 🎯

An intelligent resume analysis tool powered by Google's Gemini AI that provides comprehensive feedback on your resume, including match scoring, strength analysis, and improvement suggestions.

## Features

- AI-powered resume analysis using Gemini API
- Match score calculation (0-100%)
- Key strengths and weaknesses identification
- Job description comparison (optional)
- Keyword alignment analysis
- Format and structure evaluation
- Actionable improvement suggestions
- Results saved to text file

## Skills Used

- **Python** - Core programming language
- **Gemini API** - AI model for analysis
- **Prompt Engineering** - Custom prompts for optimal analysis

## Prerequisites

- Python 3.8+
- Google Gemini API key (get from [Google AI Studio](https://aistudio.google.com/))

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/ai-resume-analyzer.git
cd ai-resume-analyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Gemini API key:
   - Open `.env` file
   - Replace `your_gemini_api_key_here` with your actual API key:
   ```env
   GEMINI_API_KEY=your_actual_api_key
   ```

## Usage

1. Prepare your resume as a text file (e.g., `sample_resume.txt`)

2. Run the analyzer:
```bash
python resume_analyzer.py
```

3. Enter your resume file path

4. Optionally provide a job description for comparison

5. View analysis results in the console and saved to `resume_analysis_result.txt`

## Example

```bash
$ python resume_analyzer.py

AI Resume Analyzer
==================================================
Enter resume file path (e.g., sample_resume.txt): sample_resume.txt

Do you have a job description to compare against? (y/n)
y
Enter job description (or paste in text file 'job_description.txt'):
Type 'file' to read from job_description.txt, or paste text directly:
file

 Analyzing your resume...

==================================================
[AI analysis output appears here...]

Analysis saved to 'resume_analysis_result.txt'
```

## Project Structure
```
ai-resume-analyzer/
├── resume_analyzer.py       # Main Python script
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (API key)
├── README.md                # Project documentation
├── sample_resume.txt        # Example resume
└── resume_analysis_result.txt # Analysis output (generated)
```

## Getting Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API Key"
4. Create a new API key
5. Copy and add it to your `.env` file

## License

This project is open source and available for educational purposes.
