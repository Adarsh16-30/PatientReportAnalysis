import json
from datetime import datetime

def bundle_convert(bundle_file):
    """
    Convert a Synthea FHIR Bundle JSON file into a flat patient dict.

    FHIR bundles are *huge* and nested. This pulls out only the
    few key pieces of info we actually need.
    """
    with open(bundle_file, 'r', encoding='utf-8') as f:
        raw = json.load(f)

    # This is the simple, flat structure we want to end up with
    flat = {
        "id": None,
        "age": None,
        "sex": None,
        "symptoms": [],
        "bp": None,
        "hr": None
    }

    if raw.get("resourceType") != "Bundle" or "entry" not in raw:
        raise ValueError("Not a FHIR Bundle JSON.")

    # A bundle is just a big list of "entries"
    for entry in raw["entry"]:
        resource = entry.get("resource", {})
        rtype = resource.get("resourceType")
        
        # 1. Find the Patient resource
        if rtype == "Patient":
            flat["id"] = resource.get("id")
            flat["sex"] = resource.get("gender")
            birth = resource.get("birthDate")
            # Calculate age from birthdate
            if birth and birth.count("-") == 2:
                birth_year = int(birth.split("-")[0])
                flat["age"] = datetime.now().year - birth_year
        
        # 2. Find Condition resources for symptoms
        elif rtype == "Condition":
            code = resource.get("code", {})
            # Try to get the human-readable text first
            desc = code.get("text") or (code.get("coding", [{}])[0].get("display", ""))
            if desc: flat["symptoms"].append(desc)
            
        # 3. Find Observation resources for vitals
        elif rtype == "Observation":
            code = resource.get("code", {})
            # Get the name of the observation (e.g., "Blood Pressure")
            display = (code.get("text") or code.get("coding", [{}])[0].get("display", "")).lower()
            value = resource.get("valueQuantity", {}).get("value")
            
            if value is not None:
                # This logic is a bit broad, but catches common variations
                if "pressure" in display or "bp" in display:
                    flat["bp"] = value
                if "heart rate" in display or "pulse" in display:
                    flat["hr"] = value

    # Squish the list of symptoms into a single string
    if flat["symptoms"]:
        flat["symptoms"] = "; ".join(flat["symptoms"])
    else:
        flat["symptoms"] = "" # Make sure it's an empty string, not a list

    return flat