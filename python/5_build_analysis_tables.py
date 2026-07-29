import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
beneficiary_data = pd.read_csv(ROOT / "data" / "cleaned" / "beneficiaries_cleaned.csv")
inpatient_data = pd.read_csv(ROOT / "data" / "cleaned" / "inpatient_claims_cleaned.csv")
outpatient_data = pd.read_csv(ROOT / "data" / "cleaned" / "outpatient_claims_cleaned.csv")
carrier_data = pd.read_csv(ROOT / "data" / "cleaned" / "carrier_claims_cleaned.csv")
# add all the claims into one dataframe
claims_data = pd.concat([inpatient_data, outpatient_data, carrier_data], ignore_index = True)
# to merge rows with the same claim id into one claim
claim_level = claims_data.groupby("Claim_ID", as_index = False).agg({"Beneficiary_ID" : "first", "Claim_Payment" : "sum"})
# add the benficiary data/demographics
severity_data = pd.merge(claim_level, beneficiary_data, on = "Beneficiary_ID", how = "left")
severity_data = severity_data.drop(columns = ["Claim_ID"])
# for the frequency, table, count number of claims per beneficiary
claim_counts = claim_level.groupby("Beneficiary_ID")["Claim_ID"].nunique().reset_index(name = "Claim_Count")
frequency_data = pd.merge(beneficiary_data, claim_counts, on = "Beneficiary_ID", how = "left")
# add 0s to claim count data for those without any claims
frequency_data["Claim_Count"] = frequency_data["Claim_Count"].fillna(0).astype(int)

frequency_data.to_csv(ROOT / "data" / "compiled" / "frequency_data.csv", index = False)
severity_data.to_csv(ROOT / "data" / "compiled" / "severity_data.csv", index = False)