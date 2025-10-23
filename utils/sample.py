import os
import random
import json
from patient_convert import bundle_convert

def convert(src_root, dst_dir, n_samples=20, json_ext=".json"):
    """
    Randomly samples FHIR patient JSON files, converts each to flat format,
    and saves to the output directory.
    """
    os.makedirs(dst_dir, exist_ok=True)
    all_json_files = []
    
    # Walk through all subfolders to find every single .json file
    for subdir, _, files in os.walk(src_root):
        for fname in files:
            if fname.endswith(json_ext):
                all_json_files.append(os.path.join(subdir, fname))
                
    print(f"Found {len(all_json_files)} FHIR JSON files.")
    
    # Grab a random handful of files from the giant list
    sample_files = random.sample(all_json_files, min(n_samples, len(all_json_files)))
    
    for fpath in sample_files:
        try:
            # Use our converter to flatten the complex FHIR bundle
            flat_patient = bundle_convert(fpath)
            
            # Create a new filename like 'original_name_flat.json'
            out_name = os.path.splitext(os.path.basename(fpath))[0] + "_flat.json"
            out_path = os.path.join(dst_dir, out_name)
            
            with open(out_path, "w", encoding="utf-8") as out_f:
                json.dump(flat_patient, out_f, indent=2)
                
        except Exception as e:
            # Don't let one bad file stop the whole process
            print(f"Skipping {fpath}: {e}")
            
    print(f"Converted and saved {len(sample_files)} files in {dst_dir}")

# This just lets us run the script directly from the command line
if __name__ == "__main__":
    src_root = "data/fhir"
    dst_dir = "data/sample_patients"
    n_samples = 20
    convert(src_root, dst_dir, n_samples=n_samples)