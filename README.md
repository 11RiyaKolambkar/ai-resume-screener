# AI Resume Screener

A Flask web application that ranks multiple candidate resumes against a job description. Upload a job description and a batch of resumes (PDF), and the app extracts text, cleans it, and scores each candidate's relevance using a resume-ranking algorithm — automatically splitting them into **Selected** and **Rejected** lists.

## Features

- **Bulk resume upload** — upload multiple PDF resumes at once alongside a job description
- **Text extraction** — pulls raw text out of each PDF resume
- **Preprocessing** — cleans and normalizes extracted text before scoring
- **Resume ranking** — scores every resume against the job description and returns a relevance score
- **Automatic shortlisting** — candidates scoring 50% or higher are marked as *Selected*; the rest are *Rejected*
- **Simple web UI** — single-page Flask interface, no separate frontend build required

## Tech Stack

- **Backend:** Python, Flask
- **PDF text extraction:** PyPDF2, pdfplumber
- **NLP / preprocessing:** NLTK
- **Ranking / similarity:** scikit-learn, NumPy

## Project Structure

```
ai-resume-screener/
├── app.py                     # Flask application entry point
├── config.py                  # App configuration
├── requirements.txt           # Python dependencies
├── services/
│   ├── resume_parser.py       # Extracts text from uploaded PDF resumes
│   ├── text_cleaner.py        # Preprocesses / cleans extracted text
│   └── resume_ranker.py       # Ranks resumes against the job description
├── templates/
│   └── index.html             # Web UI (upload form + results)
└── uploads/                   # Uploaded resumes (created at runtime)
```

## How It Works

1. The user submits a job description and selects one or more resume PDFs through the web form.
2. Each uploaded resume is saved to the `uploads/` folder.
3. `services/resume_parser.py` extracts raw text from each PDF.
4. `services/text_cleaner.py` preprocesses the extracted text (cleaning/normalizing it for comparison).
5. `services/resume_ranker.py` compares each processed resume against the job description and produces a relevance score.
6. Candidates with a score of **50 or higher** appear under **Selected**; all others appear under **Rejected**.
7. Results are rendered back to the user on the same page.

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/11RiyaKolambkar/ai-resume-screener.git
cd ai-resume-screener

# (Recommended) Create a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the App

```bash
python app.py
```

By default, Flask will start a development server at:

```
http://127.0.0.1:5000
```

Open that URL in your browser, paste in a job description, upload one or more PDF resumes, and submit to see the ranked results.

## Usage

1. Navigate to the home page.
2. Paste the **job description** into the text field.
3. Select one or more **resume PDFs** to upload.
4. Submit the form.
5. Review the **Selected** and **Rejected** candidate lists, ordered by their computed relevance score.

## Configuration

App-level settings (such as upload limits or paths) can be adjusted in `config.py`.

## Roadmap / Ideas for Improvement

- [ ] Support for `.docx` resumes in addition to PDF
- [ ] Configurable selection threshold (currently fixed at 50)
- [ ] Extract structured candidate info (name, email, skills)
- [ ] Downloadable/exportable ranking report (CSV/PDF)
- [ ] Dockerfile for containerized deployment

## Contributing

Contributions, issues, and feature requests are welcome. Feel free to open an issue or submit a pull request.

## License

No license has been specified yet for this repository. Consider adding one (e.g., MIT) to clarify how others can use this project.

## Author

**Riya Kolambkar** — [@11RiyaKolambkar](https://github.com/11RiyaKolambkar)
