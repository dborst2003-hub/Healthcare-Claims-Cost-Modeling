import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
outpatient_path = ROOT / "data" / "raw" / "outpatient_claims.csv"
cleaned_path = ROOT / "data" / "cleaned" / "outpatient_claims_cleaned.csv"
outpatient = pd.read_csv(ROOT / "data" / "raw" / "outpatient_claims.csv")

outpatient["Beneficiary_ID"] = outpatient["DESYNPUF_ID"]
outpatient["Claim_ID"] = outpatient["CLM_ID"]
outpatient["Claim_Payment"] = outpatient["CLM_PMT_AMT"]
outpatient["Year"] = outpatient["CLM_THRU_DT"] // 10000

keep = [
    "Beneficiary_ID",
    "Claim_ID",
    "Claim_Payment", 
    "Year"
]
outpatient = outpatient[keep]
outpatient.to_csv(ROOT / "data" / "cleaned" / "outpatient_claims_cleaned.csv", index = False)