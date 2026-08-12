import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
carrier1 = pd.read_csv(ROOT / "data" / "raw" / "carrier_claims_1.csv")
carrier2 = pd.read_csv(ROOT / "data" / "raw" / "carrier_claims_2.csv")
carrier = pd.concat([carrier1, carrier2], ignore_index=True)

carrier["Beneficiary_ID"] = carrier["DESYNPUF_ID"]
carrier["Claim_ID"] = carrier["CLM_ID"]
payment_columns = [
    "LINE_NCH_PMT_AMT_1",
    "LINE_NCH_PMT_AMT_2",
    "LINE_NCH_PMT_AMT_3",
    "LINE_NCH_PMT_AMT_4",
    "LINE_NCH_PMT_AMT_5",
    "LINE_NCH_PMT_AMT_6",
    "LINE_NCH_PMT_AMT_7",
    "LINE_NCH_PMT_AMT_8",
    "LINE_NCH_PMT_AMT_9",
    "LINE_NCH_PMT_AMT_10",
    "LINE_NCH_PMT_AMT_11",
    "LINE_NCH_PMT_AMT_12",
    "LINE_NCH_PMT_AMT_13"
]
carrier["Claim_Payment"] = carrier[payment_columns].sum(axis=1)
carrier["Year"] = carrier["CLM_THRU_DT"] // 10000
keep = [
    "Beneficiary_ID",
    "Claim_ID",
    "Claim_Payment",
    "Year"
]
carrier = carrier[keep]
carrier.to_csv(ROOT / "data" / "cleaned" / "carrier_claims_cleaned.csv", index = False)