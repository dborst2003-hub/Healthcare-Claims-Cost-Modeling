import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
beneficiaries_2008 = pd.read_csv(ROOT / "data" / "raw" / "beneficiaries_2008.csv")
beneficiaries_2009 = pd.read_csv(ROOT / "data" / "raw" / "beneficiaries_2009.csv")
beneficiaries_2010 = pd.read_csv(ROOT / "data" / "raw" / "beneficiaries_2010.csv")
beneficiaries_2008["Year"] = 2008
beneficiaries_2009["Year"] = 2009
beneficiaries_2010["Year"] = 2010
beneficiaries = pd.concat([beneficiaries_2008, beneficiaries_2009, beneficiaries_2010], ignore_index = True)

beneficiaries["Beneficiary_ID"] = beneficiaries["DESYNPUF_ID"]

beneficiaries["Age"] = (beneficiaries["Year"] * 10000 + 101 - beneficiaries["BENE_BIRTH_DT"]) // 10000

beneficiaries["Sex"] = beneficiaries["BENE_SEX_IDENT_CD"].map({
    1: "Male",
    2: "Female"
})

beneficiaries["Race"] = beneficiaries["BENE_RACE_CD"].map({
    1: "White",
    2: "Black",
    3: "Other",
    5: "Hispanic"
})

beneficiaries["State"] = beneficiaries["SP_STATE_CODE"].map({
    1: "Alabama",
    2: "Alaska",
    3: "Arizona",
    4: "Arkansas",
    5: "California",
    6: "Colorado",
    7: "Connecticut",
    8: "Delaware", 
    9: "Washington DC",
    10: "Florida",
    11: "Georgia",
    12: "Hawaii", 
    13: "Idaho",
    14: "Illinois",
    15: "Indiana",
    16: "Iowa",
    17: "Kansas",
    18: "Kentucky",
    19: "Louisiana",
    20: "Maine",
    21: "Maryland",
    22: "Massachusetts",
    23: "Michigan",
    24: "Minnesota",
    25: "Mississippi",
    26: "Missouri",
    27: "Montana",
    28: "Nebraska",
    29: "Nevada",
    30: "New Hampshire",
    31: "New Jersey",
    32: "New Mexico",
    33: "New York",
    34: "North Carolina",
    35: "North Dakota",
    36: "Ohio",
    37: "Oklahoma",
    38: "Oregon",
    39: "Pennsylvania",
    41: "Rhode Island",
    42: "South Carolina",
    43: "South Dakota",
    44: "Tennessee",
    45: "Texas",
    46: "Utah",
    47: "Vermont",
    49: "Virginia",
    50: "Washington",
    51: "West Virginia",
    52: "Wisconsin",
    53: "Wyoming",
    54: "Others"
})

beneficiaries["ESRD"] = (
    beneficiaries["BENE_ESRD_IND"] == "Y"
).astype(int)

beneficiaries = beneficiaries.rename(columns={
    "BENE_HI_CVRAGE_TOT_MONS" : "Part_A_Months",
    "BENE_SMI_CVRAGE_TOT_MONS" : "Part_B_Months",
    "BENE_HMO_CVRAGE_TOT_MONS" : "HMO_Months",
    "PLAN_CVRG_MOS_NUM" : "Part_D_Months"
})

chronic_conditions = [
    "SP_ALZHDMTA",
    "SP_CHF",
    "SP_CHRNKIDN",
    "SP_CNCR",
    "SP_COPD",
    "SP_DEPRESSN",
    "SP_DIABETES",
    "SP_ISCHMCHT",
    "SP_OSTEOPRS",
    "SP_RA_OA",
    "SP_STRKETIA"
]

beneficiaries["Chronic_Condition_Count"] = (
    beneficiaries[chronic_conditions].eq(1).sum(axis=1)
)


keep = [
    "Beneficiary_ID", 
    "Year",
    "Age",
    "Sex",
    "Race",
    "State",
    "ESRD",
    "Chronic_Condition_Count",
]
beneficiaries = beneficiaries[keep]
beneficiaries.to_csv(ROOT / "data" / "cleaned" / "beneficiaries_cleaned.csv", index = False)