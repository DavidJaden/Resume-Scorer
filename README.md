# Resume Scorer

A Python tool that compares a resume against a job description and returns a match score using TF-IDF vectorization and cosine similarity.

## How It Works
1. Both the resume and job description are cleaned and converted to lowercase
2. TF-IDF converts the text into numerical vectors, weighting important words higher than common ones
3. Cosine similarity measures how closely the two vectors align and returns a percentage match score
4. Matched and missing keywords are displayed so you know exactly what to add to your resume

## How to Run
1. Make sure Python is installed
2. Install dependencies: `pip3 install scikit-learn`
3. Clone the repo: `git clone https://github.com/DavidJaden/resume-scorer.git`
4. Open `resume_scorer.py` and paste your resume text and job description into the variables at the top
5. Run: `python3 resume_scorer.py`

## Example Output
Match Score: 48.64%
Weak match — your resume may need significant tailoring

Matched keywords: python, machine learning, data, research...
Missing keywords: postgresql, ubuntu, engineering...

## Built With
- Python
- scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## Author
Jaden David
