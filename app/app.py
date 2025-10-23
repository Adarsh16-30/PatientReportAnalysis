import sys
import os
# This sys.path stuff is a bit of a hack.
# It's telling Python to look one directory up (in '..')
# so we can find our 'utils' and 'agents' folders.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from utils.loader import get_llm
from utils.parser import extract_vitals
from agents import SymptomAnalyzerAgent, RiskPredictorAgent, EducationCoachAgent
import json

# Basic page setup for Streamlit
st.set_page_config(page_title="HealthAssist", layout="centered")
st.title("🩺 HealthAssist AI Agents")

# Show a little help box with an example of what to upload
with st.expander("Sample input format"):
    st.code('''
{
  "resourceType": "Bundle",
  ...
}
    ''', language="json")

# This is the main file upload widget
uploaded_file = st.file_uploader("Upload patient JSON", type="json")


# --- Helper functions to make the UI cleaner ---

def display_health_advice(result):
    """Takes the education agent's output and formats it nicely."""
    st.markdown(f"## {result.get('title', 'Health Advice')}")
    st.markdown("---")
    st.markdown("### Advice")
    advice_points = result.get("advice_points", [])
    for idx, point in enumerate(advice_points, 1):
        st.markdown(f"{idx}. {point}")
    links = result.get("links", [])
    if links:
        st.markdown("### Useful Links")
        for link in links:
            st.markdown(f"- 🔗 [{link}]({link})")
    st.markdown("---")

def display_key_value(title, data):
    """A generic helper to display any dictionary as "Key: Value"."""
    st.markdown(f"### {title}")
    for key, value in data.items():
        st.markdown(f"**{key}:** {value}")

# This is where all the magic happens, *if* a file was uploaded.
if uploaded_file:
    # --- 1. Load and Parse the Data ---
    data_raw = json.load(uploaded_file)
    
    # Check if it looks like a FHIR Bundle (a standard medical format)
    if isinstance(data_raw, dict) and data_raw.get("resourceType") == "Bundle":
        # This part is tricky. Our 'bundle_convert' utility
        # expects a file *path*, not just the data in memory.
        # So, we have to save the uploaded data to a temporary file first.
        from utils.patient_convert import bundle_convert
        import tempfile
        with tempfile.NamedTemporaryFile(mode="w+", delete=False, suffix=".json") as tf:
            json.dump(data_raw, tf)
            tf.flush() # Make sure it's written to disk
            patient = bundle_convert(tf.name)
        # (tempfile should be auto-deleted, but good to be aware of)
            
    else:
        # If it's not a Bundle, we assume it's already our simple flat format
        patient = data_raw

    st.subheader("Patient Overview")
    # Show a quick summary of the patient, not the whole giant JSON
    patient_display_data = {k: patient[k] for k in ['id', 'age', 'sex', 'smoker', 'activity', 'diet'] if k in patient}
    display_key_value("Basic Patient Info", patient_display_data)

    # --- 2. Initialize Agents ---
    llm = get_llm() # Grab our main LLM
    
    # Give the LLM to the agents that need it
    symptom_agent = SymptomAnalyzerAgent(llm)
    education_agent = EducationCoachAgent(llm)
    
    # Risk agent can run *without* an LLM (it'll just use the rules)
    risk_agent = RiskPredictorAgent()

    # --- 3. Prepare Data for Agents ---
    # The agents expect data in specific little chunks, not one giant patient file.
    vitals = extract_vitals(patient)
    demographics = {"age": patient["age"], "sex": patient.get("sex", "M")}
    lifestyle = {"smoker": patient.get("smoker", False), "activity": patient.get("activity", "sedentary"), "diet": patient.get("diet", "average")}

    # --- 4. Run the Agent Pipeline ---
    
    # 1. Analyze symptoms first
    symptom_response = symptom_agent.analyze(patient["symptoms"], patient["age"], additional_info=patient)
    
    # 2. Calculate risk
    risk_response = risk_agent.predict(demographics, vitals, lifestyle)
    
    # 3. Use the risk level to generate education tips
    # Notice: the 'diagnosis' for the education agent is just the risk_level
    scenario = {"diagnosis": risk_response["risk_level"], "risk_level": risk_response["risk_level"], "age": patient["age"], "symptoms": patient["symptoms"]}
    education_response = education_agent.educate(scenario)

    # --- 5. Display All Results ---
    st.subheader("📝 Symptom Analysis")
    display_key_value("Advice", {"Summary": symptom_response.get("advice", "N/A"), "Priority": symptom_response.get("priority", "N/A")})
    st.markdown(f"**Explanation:** {symptom_response.get('explanation', '')}")

    st.subheader("📊 Risk Assessment")
    display_key_value("Risk Data", risk_response)

    st.subheader("🎓 Patient Education")
    display_health_advice(education_response)

    # Bundle everything into one big JSON for the download button
    result = {
        "Symptom Analysis": symptom_response,
        "Risk Assessment": risk_response,
        "Patient Education": education_response
    }

    st.download_button(
        label="Download Results as JSON",
        data=json.dumps(result, indent=2),
        file_name="health_results.json",
        mime="application/json"
    )

else:
    # This shows up when the page first loads, before any file.
    st.info("Upload a JSON (FHIR Bundle or flat patient) to see analysis.")