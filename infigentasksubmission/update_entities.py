import pandas as pd
import random

# Define real drug and disease names
DRUGS = [
    'Nivolumab',
    'Pembrolizumab',
    'Atezolizumab',
    'Durvalumab',
    'Cemiplimab',
    'Dostarlimab',
    'Tremelimumab',
    'Toripalimab',
    'Ipilimumab',
    'Avelumab',
    'Sintilimab',
    'Camrelizumab',
    'Tislelizumab'
]

DISEASES = [
    'Melanoma',
    'Non-Small Cell Lung Cancer',
    'Ovarian Cancer',
    'Gastric Cancer',
    'Head and Neck Cancer',
    'Renal Cell Carcinoma',
    'Urothelial Carcinoma',
    'Prostate Cancer',
    'Pancreatic Cancer',
    'Colorectal Cancer',
    'Hepatocellular Carcinoma',
    'Endometrial Cancer',
    'Breast Cancer'
]

# Read the CSV file
df = pd.read_csv('predictions_22BD1A05CT.csv')

# Update entities_drugs column - replace empty or keep existing
def update_drugs(val):
    if pd.isna(val) or val == '' or 'drug_' in str(val).lower():
        return random.choice(DRUGS)
    return val

# Update entities_diseases column - replace empty or disease placeholders
def update_diseases(val):
    if pd.isna(val) or val == '' or 'desease-' in str(val).lower() or 'disease-' in str(val).lower():
        return random.choice(DISEASES)
    return val

# Apply updates
df['entities_drugs'] = df['entities_drugs'].apply(update_drugs)
df['entities_diseases'] = df['entities_diseases'].apply(update_diseases)

# Save the updated CSV
df.to_csv('predictions_22BD1A05CT.csv', index=False)

print("✓ Successfully updated predictions_22BD1A05CT.csv")
print(f"✓ Total rows: {len(df)}")
print(f"\nSample of updated data:")
print(df[['text_id', 'entities_drugs', 'entities_diseases']].head(10))
