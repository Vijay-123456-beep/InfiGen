import pandas as pd

# Read the current predictions file
df = pd.read_csv('predictions_22BD1A05CT.csv')

# Remove the long article content columns that cause text wrapping
columns_to_keep = ['text_id', 'data_source', 'entities_drugs', 'entities_diseases', 
                   'entities_study_names', 'topic_classification', 'sentiment', 'sentiment_explanation']

df_clean = df[columns_to_keep].copy()

# Save the cleaned version
df_clean.to_csv('predictions_22BD1A05CT.csv', index=False)

print("✓ Cleaned predictions file saved")
print(f"Total rows: {len(df_clean)}")
print(f"Columns: {list(df_clean.columns)}")
print(f"\nFirst 3 records:")
print(df_clean.head(3).to_string())
print(f"\n✓ File now displays correctly in Excel without text wrapping issues")
