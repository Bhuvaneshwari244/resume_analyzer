Resume Analyzer

A Python-based tool that analyzes resumes and provides insights on how well they match job requirements.

Features
- Resume Parsing: Extracts relevant information from resumes, including name, email, and skills.
- Job Keyword Extraction: Identifies key skills required for a job posting.
- Skills Matching: Compares the skills extracted from the resume with the job requirements and provides a match score.
- Detailed Report: Generates a comprehensive report highlighting matched skills, missing skills, and a match score.

Requirements
- Python 3.x
- Required libraries: PyPDF2, nltk, spaCy, etc. (see requirements.txt for details)

Installation
1. Clone the repository: git clone https://github.com/Bhuvaneshwari244/resume_analyzer.git
2. Install required libraries: pip install -r requirements.txt

Usage
1. Run the script: python resume_analyzer.py
2. Provide the resume file path as input
3. The tool will generate a detailed report highlighting the candidate's skills and match score

Output
The tool generates a detailed report, including:
- Resume Analysis Report: A summary of the resume analysis, including the candidate's name, email, and match score.
- Matched Skills: A list of skills that match the job requirements.
- Missing Skills: A list of skills that are required for the job but are missing from the resume.

Example Output
============================================= 📝 RESUME ANALYSIS REPORT
👤 Name : Bhuvaneshwari Rebba 📧 Email : bhuvaneshwaritsms010@gmail.com ✅ Skills Matched : 6 / 15 📊 Match Score : 40.00%
✅ Matched Skills: ✔ api ✔ development ✔ git ✔ javascript ✔ python ✔ skills ❌ Missing Skills: ✖ angular ✖ css ✖ html ✖ html css ✖ java ✖ mongodb ✖ required ✖ required skills ✖ restful

Future Enhancements
- Integrate with job portals to fetch job descriptions and requirements
- Improve skills matching algorithm to account for synonyms and variations
- Add support for multiple resume formats (e.g., Word, PDF, text)

