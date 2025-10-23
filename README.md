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
<h3>📊 Example Dataset for Testing</h3>
<p>This project was developed and tested using synthetic patient data from the Kaggle Synthea EHR dataset:</p>
<ul>
<li><b>Dataset link:</b> <a href="https://www.kaggle.com/datasets/smart-player/synthea-ehr-jsons">Synthea EHR JSONs (Kaggle)</a></li>
</ul>
<p>Download this dataset and use the provided JSON files to try out the analysis features and pipeline in this project.</p>
<p>The sample and conversion utilities in <code>utils/sample.py</code> help process bulk FHIR files and generate flat patient records.</p>
<p><i><b>Note:</b> This dataset contains fully synthetic medical data and is suited for educational, research, and demo purposes with PatientReportAnalysis.</i></p>
<h4>How to Convert Synthea FHIR JSONs for Project Input</h4>
<p>If you want to test the project with synthetic patient data, you can use the Synthea EHR dataset on Kaggle.</p>
<p><b>Step-by-step instructions for conversion:</b></p>
<ol>
<li>
<p>Download the Synthea EHR dataset from Kaggle and extract the JSON files into a directory, for example:</p>
<pre>
data/fhir/
</pre>
</li>
<li>
<p>Run the conversion script to create flat patient records compatible with the project agents:</p>
<pre>
python utils/sample.py
</pre>
<ul>
<li>Samples 20 random <code>.json</code> files from <code>data/fhir</code></li>
<li>Converts each using <code>patient_convert.py</code></li>
<li>Outputs flat JSONs into <code>data/sample_patients/</code></li>
</ul>
</li>
<li>
<p>Find your flat patient records for analysis in:</p>
<pre>
data/sample_patients/
</pre>
</li>
</ol>
<p>You can use these as direct input for <code>main.py</code> or upload via the Streamlit app.</p>
<p><b>Customization:</b></p>
<ul>
<li>Change the number of samples by editing <code>n_samples</code> in <code>utils/sample.py</code></li>
<li>Change input/output directories as needed.</li>
</ul>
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
