<h1 align="center">🩺 PatientReportAnalysis</h1>
<p align="center">
<b>An open-source Python app for AI-powered analysis of medical patient data (JSON/FHIR).</b>

<i>Delivers actionable health advice, risk predictions, and educational tips using LangChain and Ollama.</i>
</p>
<hr>
<h3>🚀 Features</h3>
<ul>
<li><b>Symptom Analyzer:</b> Provides actionable, urgency-rated health advice from patient symptoms.</li>
<li><b>Risk Predictor:</b> Calculates medical risk using rules and (optionally) LLM analysis.</li>
<li><b>Education Coach:</b> Delivers friendly health tips and reputable links according to patient context.</li>
<li><b>Streamlit Web App:</b> Upload patient files, view results interactively, download AI-generated reports.</li>
<li><b>CLI:</b> Batch analyze patient data and export results to JSON.</li>
<li><b>FHIR Compatible:</b> Includes utilities to convert FHIR medical bundles to flat patient records.</li>
</ul>
<h3>🛠️ Getting Started</h3>
<h4>1. Install Dependencies</h4>
<pre>
pip install -r requirements.txt
</pre>
<h4>2. Setup Ollama (Local LLM)</h4>
<p>This project requires <a href="https://ollama.com/">Ollama</a> to run LLM models locally.</p>
<ol>
<li>Go to Ollama and download the installer for your OS (Windows, macOS, Linux).</li>
<li>
Start the Ollama Server in a terminal (and leave it running):
<pre>ollama serve</pre>
</li>
<li>
(Optional) Pull the model used in this project:
<pre>ollama pull mistral</pre>
</li>
</ol>
<h3>▶️ Usage</h3>
<p>Make sure your <code>ollama serve</code> process is running in a separate terminal before starting the app.</p>
<h4>Streamlit Web App</h4>
<pre>
streamlit run app/app.py
</pre>
<p>Upload your patient JSON (supports flat records or FHIR Bundle), view results, and download the complete analysis.</p>
<h4>Command Line</h4>
<pre>
python main.py [path_to_patient.json]
</pre>
<p>Outputs the agent-based analysis to <code>outputs/output_summary.json</code>.</p>
<h3>📁 Project Structure</h3>
<pre>
PatientReportAnalysis/
│
├── agents/           # Contains all LLM agent logic
│   ├── symptom_analyzer.py
│   ├── risk_predictor.py
│   └── education_coach.py
│
├── app/              # Streamlit web application frontend
│   └── app.py
│
├── utils/            # Helper scripts for data handling
│   ├── json.py       # JSON validation
│   ├── loader.py     # LLM resource loader
│   ├── parser.py     # Extracts fields from patient data
│   └── patient_convert.py # Converts FHIR bundles to flat JSON
│
├── outputs/          # Default folder for generated JSON reports
│   └── output_summary.json
│
├── main.py           # CLI entry point to run the analysis pipeline
├── requirements.txt  # Python package dependencies
└── README.md
</pre>
<h3>📝 License</h3>
<p>For educational purposes only. Created by Adarsh. This repository and its contents are intended to demonstrate and learn from AI analysis for healthcare data, not for clinical or professional use. Use, modify, and share for academic or personal projects—no warranty for medical applications.</p>
<p align="center"><b>Made by Adarsh</b></p>
