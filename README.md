# AI Career Copilot

## AI Resume Analyzer & ATS Score Predictor

This repository contains the user interface and application foundation of the TalentFlow AI application, built using Streamlit and styled for a modern, high-fidelity dark theme.

## Project Structure

```text
├── app.py                     # Application Entry Point & Landing Page
├── config.py                  # Page and Styling Configuration
├── README.md                  # Project Documentation
├── pages/
│   ├── dashboard.py           # Ingestion Analytics & Plotly Charts
│   └── upload_resume.py       # Candidate Resume Uploader
└── utils/
    └── ui_components.py       # Reusable CSS injectors, KPI cards, and footers
```

## Setup & Running Instructions

### Prerequisites
Make sure Python 3.9+ is installed.

### Installing Dependencies
Install the required packages from the project root:
```bash
pip install -r requirements.txt
```

### Running the Application
Launch the Streamlit dashboard:
```bash
streamlit run app.py
```

### Navigating the App
- **Landing Page**: Shows welcome details and step instructions.
- **Dashboard**: Features real-time KPI metrics and Plotly data visualizations.
- **Upload Resume**: Allows drag-and-drop operations for `.pdf` and `.docx` candidate resumes.
