import pandas as pd
import numpy as np
import random

# Set random seeds for reproducibility
np.random.seed(42)
random.seed(42)

# 1. Generate Base Data
n_records = 150
data = {
    "Client_ID": [f"CID-{str(i).zfill(4)}" for i in range(1, n_records + 1)],
    "Company_Name": [f"Company {chr(65 + (i % 26))}{i}" for i in range(n_records)],
    "Service_Type": [random.choice(["Web Design", "SEO Optimization", "Social Media Marketing", "PPC Campaigns", "Branding"]) for _ in range(n_records)],
    "Project_Budget_USD": [np.random.randint(2000, 25000) for _ in range(n_records)],
    "Lead_Source": [random.choice(["Organic Search", "Referral", "LinkedIn", "Direct", "Conference"]) for _ in range(n_records)],
    "Project_Status": [random.choice(["Onboarding", "In Progress", "Completed", "Stalled"]) for _ in range(n_records)]
}
df = pd.DataFrame(data)

# 2. Inject Errors (The "Dirtying" Process)
# Add Duplicates
df = pd.concat([df, df.sample(15, random_state=1)], ignore_index=True)

# Mess up text formatting (random casing and extra spaces)
def mess_up_text(text):
    if pd.isna(text): return text
    choice = random.randint(1, 4)
    if choice == 1: return text.lower()
    if choice == 2: return text.upper()
    if choice == 3: return f"   {text}  "
    return text

df['Service_Type'] = df['Service_Type'].apply(mess_up_text)
df['Lead_Source'] = df['Lead_Source'].apply(mess_up_text)

# Inject Missing Values (NaNs)
for col in ['Project_Budget_USD', 'Service_Type', 'Lead_Source']:
    indices = df.sample(frac=0.15, random_state=random.randint(0,100)).index
    df.loc[indices, col] = np.nan

# 3. Save to CSV
df.to_csv("Dirty_Agency_Data.csv", index=False)
print("Success! 'Dirty_Agency_Data.csv' has been created in your folder.")