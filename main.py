# main.py
from langchain_ollama import OllamaLLM 
from utils.loader import get_llm
from utils.parser import load_data, extract_vitals
from agents import SymptomAnalyzerAgent, RiskPredictorAgent, EducationCoachAgent
from dotenv import load_dotenv

# This loads environment variables from a .env file (if you have one)
load_dotenv()


def main(data_path):
    # 1. Load patient input data (JSON format)
    # This also handles converting FHIR bundles if needed.
    patient = load_data(data_path)

    # 2. Set up LangChain LLM and agents
    llm = get_llm() # Get the default Ollama model (e.g., mistral)
    
    # Not sure why we have two llm instances, but let's roll with it.
    llm_instance = OllamaLLM(model="mistral") 
    
    symptom_agent = SymptomAnalyzerAgent(llm)
    education_agent = EducationCoachAgent(llm)
    # Give the risk agent its own LLM instance
    risk_agent = RiskPredictorAgent(llm=llm_instance) 

    # 3. Extract vitals and relevant info
    # Break down the big patient file into smaller pieces for the agents
    vitals = extract_vitals(patient)
    demographics = {
        "age": patient["age"],
        "sex": patient.get("sex", "M"), # Default to 'M' if missing
    }
    lifestyle = {
        "smoker": patient.get("smoker", False),
        "activity": patient.get("activity", "sedentary"),
        "diet": patient.get("diet", "average")
    }

    # 4. Run Agents
    # This is the main pipeline: analyze, then predict risk, then educate.
    print("Running symptom analysis...")
    symptom_response = symptom_agent.analyze(
        symptom_description=patient["symptoms"], 
        age=patient["age"], 
        additional_info=patient
    )
    
    print("Running risk prediction...")
    risk_response = risk_agent.predict(
        demographics=demographics, 
        vitals=vitals, 
        lifestyle=lifestyle
    )
    
    # Use the risk_level from the previous step as input for the education agent
    scenario = {
        "diagnosis": risk_response["risk_level"],  
        "risk_level": risk_response["risk_level"],
        "age": patient["age"],
        "symptoms": patient["symptoms"]
    }
    
    print("Running education coach...")
    education_response = education_agent.educate(scenario)

    # 5. Aggregate results, save and print
    # Bundle everything up into one final JSON object
    results = {
        "Symptom Analysis": symptom_response,
        "Risk Assessment": risk_response,
        "Patient Education": education_response
    }

    import json
    # Make sure you have an 'outputs' folder, or this will fail!
    with open("outputs/output_summary.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
        
    print("Results saved in outputs/output_summary.json")
    # Also print it to the console
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    # This lets you run the script from your terminal like:
    # python main.py data/some_other_patient.json
    import sys
    # If you don't provide a path, it uses the default one.
    data_path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_patient.json"
    main(data_path)