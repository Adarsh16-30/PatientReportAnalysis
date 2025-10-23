import json
from utils.patient_convert import bundle_convert

def load_data(json_path:str) -> dict:
    """
    Loads and validates patient JSON data from file. 
    Converts FHIR Bundle to flat format automatically.
    """
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    # Check if this is a big FHIR file...
    if isinstance(data, dict) and data.get("resourceType") == "Bundle":
        # ...if so, run it through the converter first.
        data = bundle_convert(json_path)
        
    # Simple checks to make sure we have the bare minimum to run the agents
    assert "age" in data and isinstance(data["age"], int), "Missing or invalid age"
    assert "symptoms" in data and isinstance(data["symptoms"], str), "Missing or invalid symptoms"
    return data

def extract_vitals(data:dict) -> dict:
    """
    Extracts vital stats for risk agent. 
    Handles missing/null BP and HR gracefully.
    
    This function is all about providing safe defaults
    so the risk agent doesn't crash on messy data.
    """
    bp_val = data.get("bp", "")
    
    # BP data is messy. Sometimes it's "120/80", sometimes just 120.
    if isinstance(bp_val, str) and "/" in bp_val:
        bp_sys, bp_dia = bp_val.split("/")
    elif isinstance(bp_val, (int, float)):
        # If we only get one number, assume it's systolic
        bp_sys = bp_val
        bp_dia = 80 # Just guess a default diastolic
    else:
        # If it's missing or weird, use a healthy default
        bp_sys, bp_dia = 120, 80

    hr_val = data.get("hr", 72)  # Default to 72 if missing or None
    try:
        hr = int(hr_val) if hr_val is not None else 72
    except Exception:
        hr = 72  # Use safe default if conversion fails

    # Final cleanup to make sure they are all integers
    try:
        bp_sys = int(bp_sys) if bp_sys is not None else 120
    except Exception:
        bp_sys = 120
    try:
        bp_dia = int(bp_dia) if bp_dia is not None else 80
    except Exception:
        bp_dia = 80

    vitals = {
        "bp_sys": bp_sys,
        "bp_dia": bp_dia,
        "hr": hr,
    }
    return vitals