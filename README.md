PatientReportAnalysis
PatientReportAnalysis is an open-source Python application for AI-powered analysis of medical patient data (flat JSON or FHIR bundles). It delivers actionable health advice, risk predictions, and educational tips using LangChain and Ollama-powered large language models. The app offers both a Streamlit web UI and CLI workflow.

Features
Symptom Analyzer: Provides actionable, urgency-rated health advice from patient symptoms.

Risk Predictor: Calculates medical risk using rules and (optionally) LLM analysis.

Education Coach: Delivers friendly health tips and reputable links according to patient context.

Streamlit Web App: Upload patient files, view results interactively, download AI-generated reports.

CLI: Batch analyze patient data and export results to JSON.

Project Structure
text
PatientReportAnalysis/
│
├── agents/
│   ├── __init__.py
│   ├── symptom_analyzer.py
│   ├── risk_predictor.py
│   ├── education_coach.py
│
├── app/
│   └── app.py
│
├── utils/
│   ├── json.py
│   ├── loader.py
│   ├── parser.py
│   ├── patient_convert.py
│   └── sample.py
│
├── outputs/
│   └── output_summary.json    # (generated after running analysis)
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
Agents Folder (/agents)
__init__.py – Exports all agent classes for easy import.

symptom_analyzer.py – SymptomAnalyzerAgent uses LLMs to analyze symptoms and provide advice/urgency.

risk_predictor.py – RiskPredictorAgent assesses health risk via rules and, optionally, LLM output for additional insights.

education_coach.py – EducationCoachAgent generates readable health tips and resources for patients.

App Folder (/app)
app.py – The Streamlit web frontend, lets users upload patient JSON, run analysis, view/download results.

Utils Folder (/utils)
json.py – JSON helpers (structure, validation).

loader.py – Loads LLMs or other resources.

parser.py – Extracts fields from patient data.

patient_convert.py – Converts FHIR medical bundles to flat patient records.

sample.py – Batch-samples/converts multiple patient files for testing.

Outputs Folder (/outputs)
output_summary.json – Stores analysis output when running CLI or batch analysis.

Root Files
main.py – CLI pipeline; runs agents on input files, exports summary JSON.

requirements.txt – Dependency list for Python packages.

.gitignore – Lists files/folders to ignore in git.

README.md – Project documentation.

Requirements
Python 3.8 or newer

Install all dependencies via:

bash
pip install -r requirements.txt
Ollama – see below for local LLM setup

Running Ollama Locally for LLM Features
This project requires Ollama to run LLM models locally:

Download and Install Ollama
Go to Ollama and download the installer for your OS (Windows, macOS, Linux). Follow install instructions.

Start the Ollama Server
Open a terminal and run:

bash
ollama serve
Leave this running to host the local LLM API.

(Optional) Pull the Model Used in This Project
Recommended (for best results):

bash
ollama pull mistral
Run the Streamlit App or CLI Script
Make sure Ollama is running before you start either:

bash
streamlit run app/app.py
or

bash
python main.py [patient_file.json]
Usage
Streamlit Web App

bash
streamlit run app/app.py
Upload your patient JSON (supported: flat records or FHIR Bundle), view results, and download complete analysis.

Command Line

bash
python main.py [path_to_patient.json]
Outputs the agent-based analysis to outputs/output_summary.json.

License
For educational purposes only.
Created by Adarsh.
This repository and its contents are intended to demonstrate and learn from AI analysis for healthcare data, not for clinical or professional use. Use, modify, and share for academic or personal projects—no warranty for medical applications.
