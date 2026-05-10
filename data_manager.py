# --------------------------------------------------------------------------
# Project:     AES-RSA Hybrid Encryption System
# Author:      Mariam Ashraf
# Faculty:     Engineering - Capital University (Formerly Helwan)
# Date:        May 2026
# File:        data_manager.py
# Description: Data Management Utility. Responsible for generating sample 
#              structured JSON datasets for encryption testing purposes.
# --------------------------------------------------------------------------

import json

def create_sample_data():
    # Step 1: Generating sample student data
    students_data = [
        {"id": "202601", "name": "Maha Osama", "major": "Computer Engineering", "email": "maha@eng.edu"},
        {"id": "202602", "name": "Ahmed Ali", "major": "Cybersecurity", "email": "ahmed@eng.edu"},
        {"id": "202603", "name": "Sara Hassan", "major": "AI", "email": "sara@eng.edu"}
    ]
    
    # Saving to a JSON file
    with open('students.json', 'w') as f:
        json.dump(students_data, f, indent=4)
    print("Done: 'students.json' has been created!")

if __name__ == "__main__":
    create_sample_data()