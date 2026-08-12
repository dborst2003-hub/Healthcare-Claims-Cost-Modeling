import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
inpatient = pd.read_csv(ROOT / "data" / "raw" / "inpatient_claims.csv")

inpatient["Beneficiary_ID"] = inpatient["DESYNPUF_ID"]
inpatient["Claim_ID"] = inpatient["CLM_ID"]
inpatient["Claim_Payment"] = inpatient["CLM_PMT_AMT"]
inpatient["Year"] = inpatient["CLM_THRU_DT"] // 10000
keep = [
    "Beneficiary_ID",
    "Claim_ID",
    "Claim_Payment",
    "Year"
]
inpatient = inpatient[keep]
inpatient.to_csv(ROOT / "data" / "cleaned" / "inpatient_claims_cleaned.csv", index = False)