## Data Availability

This project uses the CMS Medicare DE-SynPUF 2008-2010 dataset (Sample 1) located at this link: [CMS Medicare DE-SynPUF(2008-2010)](https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf/de10-sample-1)

Due to the size of the claims files, the full raw and processed datasets are not included in this repository. Smaller sample datasets are included. **Running the python scripts as is without downloading the full data files will produce different results than my analysis.**
To reproduce the full analysis, download the CMS DE-SynPUF files by going to the link above, and place them in the raw folder as follows

data/

├── raw/

│ ├── beneficiaries_2008.csv          (DE1.0 Sample 1 2008 Beneficiary Summary File (ZIP))

│ ├── beneficiaries_2009.csv          (DE1.0 Sample 1 2009 Beneficiary Summary File (ZIP))

│ ├── beneficiaries_2010.csv          (DE1.0 Sample 1 2010 Beneficiary Summary File (ZIP))

│ ├── inpatient_claims.csv            (DE1.0 Sample 1 2008-2010 Inpatient Claims (ZIP))

│ ├── outpatient_claims.csv           (DE1.0 Sample 1 2008-2010 Outpatient Claims (ZIP))

│ ├── carrier_claims_1.csv            (DE1.0 Sample 1 2008-2010 Carrier Claims 1)

│ └── carrier_claims_2.csv            (DE1.0 Sample 1 2008-2010 Carrier Claims 2)

The included Python scripts demonstrate the complete data cleaning, feature engineering, and modeling pipeline.
