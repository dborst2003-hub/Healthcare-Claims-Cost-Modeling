# Healthcare Claims Pricing Using Generalized Linear Models

## Overview
This project demonstrates and end-to-end actuarial pricing workflow using a CMS Medicare DE-SynPUF dataset from 2008-2010. The objective was to estimate expected annual healthcare cost for Medicare beneficiaries during this period using demographic and health information. The expected total cost was broken into different models of frequency and severity which were combined to create a final model of expected healthcare cost.

## Business Objective
Healthcare insurers rely on predictive models to estimate future claim costs, support pricing decisions, evaluate risk, and improve financial forecasting.
The goal of this project was to build a predictive pricing framework capable of estimating a beneficiary's expected total annual healthcare cost using demographic and health characteristics.

## Dataset
Source : [CMS Medicare DE-SynPUF (2008-2010)](https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf/de10-sample-1)
The dataset includes beneficiary demographic and health information, and claim information across inpatient, outpatient, and carrier files. 
Note: The data in the github is a very small sample of the real dataset. If you use this data you may get different results than my project. To download the full dataset follow the instructions, in the README file within the data folder.

## Data Preparation
The raw data files were transformed into clean files so that they could be used in modeling datasets.
### Frequency Dataset
This contained one observation per beneficiary per year containing demographic and health characteristics plus the total number of claims that beneficiary created during that year
### Severity Dataset
This dataset contained one observation per unique claim that contained the demographic and health characteristics from that year of the beneficiary who created the claim plus the claim payment amount.

## Exploratory Data Analysis
Exploratory analysis was conducted to understand healthcare utilization patterns and inform model selection.
Some key findings for the frequency of claims were that the variance of the number of claims was much greater than the mean, about 22% of beneficiaries had no claims, and the frequency was right-skewed.
Some key findings for the severity of claims were that claim payments were highly right skewed, with a small number of claims representing extremely high claim payments, and 9.15% of the claims had a value of 0, while 0.05% of claims had a negative value.
Common indicators of both higher claim frequency and severity were the presence of ESRD and more chronic conditions within the beneficiary.
I decided to use General Linear Models to model both the frequency and severity of the claim data.

## Frequency Model
Objective: Predict the number of claims generated annually by a beneficiary.
Two models were evaluated in this step: Poisson and negative binomial.
The negative binomial model was selected because it better accounted for the overdispersion of the data due to the extremely high variance, although Poisson improved the fit of the model.

## Severity Model
Since there was an unusually high percentage of claims (9%) with payments of zero, I decided to use a two step approach to model the severity of healthcare claims. First, I modelled the positive claims so that I could utilize the Gamma and Inverse Gaussian distributions, two highly right-skewed models that only take positive values. Then I developed a logistic regression model to account for the claim payments of 0, and predict the probability that a claim payment was positive. I ignored the negative values due to the very small percetange of the observations that it represented (0.05%)
To model positive claims, I evaluated a Gamma model and an Inverse Gaussian model, both with log-link functions. The Inverse Gaussian model was selected as the final model because it provided improved statistical fit compared to the Gamma model, although both had extremely similar predictive performances. I also chose to disclude State as a predictor due to the computational limitations and limited model improvement. 
To model the probability that a claim would have a positive payment, I used logistic regression. Since I had discluded State as a predictor in modelling positive claims, I discluded it for this model for consistency. The model I fit to represent the probability of a claim being positive only had an AUC of 0.52 on a test set, indicating that this model had limited predictive ability for the overall model.

## Expected Cost Framework
The three models were combined to estimate expected annual total healthcare cost for any given beneficiary:
E[Total Cost] = E[Number of Claims] * E[Claim Payment] * P[Claim has a Positive Value]

## Results
The final model produced the following insights:
The average predicted annual healthcare cost was approximately $1369 per beneficiary. 
Chronic condition count was one of the strongest predictors of expected healthcare costs.
Beneficiaries with ESRD had substantially higher expected costs compared with beneficiaries without ESRD.
Demographic variables such as sex and race had smaller effects compared with health-related characteristics.
Expected costs generally increased with age, although the synthetic Medicare dataset displayed an unusual decrease around age 65.

## Conclusion
This project demonstrates an actuarial healthcare cost modeling workflow from raw claims data through final expected cost predictions. By separating healthcare costs into frequency and severity components, the model follows a traditional actuarial framework while applying statistical modeling techniques.
Although developed using synthetic Medicare data, the workflow reflects many of the processes used by actuarial analysts to evaluate claims experience, estimate future costs, and support healthcare pricing decisions.