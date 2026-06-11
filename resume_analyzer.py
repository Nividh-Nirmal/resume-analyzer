import os
import google.generativeai as genai
from dotenv import load_dotenv
import sys

# Load environment variables
load_dotenv()

# Configure Gemini API
def load_gemini_api_key():
    """Load Gemini API key from environment variables."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY is not set. Please add your Gemini API key to the .env file.")
        return None
    return api_key

GEMINI_API_KEY = load_gemini_api_key()
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


def create_resume_analyzer_prompt(resume_text, job_description=None):
    """
    Create a prompt for AI to analyze the resume
    """
    if job_description:
        prompt = f"""You are an expert AI resume analyzer. Analyze the following resume against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Please provide:
1. Overall match score (0-100%)
2. Key strengths of the resume
3. Missing skills or qualifications
4. Suggestions for improvement
5. Keyword alignment analysis
6. Format and structure evaluation

Be specific and actionable in your feedback."""
    else:
        prompt = f"""You are an expert AI resume analyzer. Analyze the following resume and provide comprehensive feedback.

RESUME:
{resume_text}

Please provide:
1. Overall quality score (0-100%)
2. Key strengths
3. Weaknesses or areas for improvement
4. Suggestions for enhancement
5. Format and structure evaluation
6. Missing standard resume sections
7. Keyword optimization feedback

Be specific and actionable in your feedback."""
    
    return prompt

def analyze_resume(resume_text, job_description=None):
    """
    Analyze resume using Gemini AI
    """
    if not GEMINI_API_KEY:
        return "Error analyzing resume: GEMINI_API_KEY is not configured. Please set it in your .env file."

    try:
        model = genai.GenerativeModel('gemini-1.5-pro')
        
        prompt = create_resume_analyzer_prompt(resume_text, job_description)
        
        response = model.generate_content(prompt)
        
        return response.text
    
    except Exception as e:
        error_message = str(e)
        if "API key not valid" in error_message or "API_KEY_INVALID" in error_message:
            return "Error analyzing resume: Invalid Gemini API key. Please verify your GEMINI_API_KEY in .env."
        return f"Error analyzing resume: {error_message}"

def read_resume_file(filename):
    """
    Read resume from text file
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file: {str(e)}")
        return None

def main():
    """
    Main function to run the resume analyzer
    """
    print("🎯 AI Resume Analyzer")
    print("=" * 50)
    
    # Get resume file path
    resume_file = input("Enter resume file path (e.g., sample_resume.txt): ").strip()
    
    if not os.path.exists(resume_file):
        print(f"Error: File '{resume_file}' not found!")
        sys.exit(1)
    
    resume_text = read_resume_file(resume_file)
    
    if not resume_text:
        sys.exit(1)
    
    # Ask for job description (optional)
    print("\nDo you have a job description to compare against? (y/n)")
    choice = input().strip().lower()
    
    job_description = None
    if choice == 'y':
        print("Enter job description (or paste in text file 'job_description.txt'):")
        print("Type 'file' to read from job_description.txt, or paste text directly:")
        
        desc_input = input().strip()
        
        if desc_input.lower() == 'file':
            if os.path.exists('job_description.txt'):
                job_description = read_resume_file('job_description.txt')
            else:
                print("job_description.txt not found!")
        else:
            job_description = desc_input
    
    print("\n🔍 Analyzing your resume...\n")
    print("=" * 50)
    
    # Analyze resume
    analysis_result = analyze_resume(resume_text, job_description)
    
    # Display results
    print(analysis_result)
    
    # Save results to file
    output_file = 'resume_analysis_result.txt'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("AI RESUME ANALYSIS REPORT\n")
        f.write("=" * 50 + "\n\n")
        f.write(analysis_result)
    
    print(f"\n✅ Analysis saved to '{output_file}'")

if __name__ == "__main__":
    main()
