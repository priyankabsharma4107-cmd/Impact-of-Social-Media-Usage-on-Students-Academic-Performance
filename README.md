# Impact of Social Media Usage on Students' Academic Performance

**An Empirical & Statistical Investigation (N = 177)**  
**Author:** Priyanka Basant Sharma (First Year B.C.A. in Artificial Intelligence, Pillai University)

## Overview
This repository presents a quantitative research study investigating the relationship between daily social media screen time, independent self-study hours, in-study distraction frequency, and academic performance among students ($N = 177$). Data was collected through a structured Google Form survey and analyzed in Python using descriptive statistics, correlation matrices, regression modeling, and hypothesis testing.

## Key Findings
- **Time Asymmetry:** Students spend an average of **2.619 hours/day** (Median = 2.500 hrs) on social media compared to **1.816 hours/day** (Median = 1.500 hrs) on independent self-study—a gap of over 48 minutes per day.
- **Statistically Significant Negative Correlation:** Pearson correlation ($r = -0.2535, p = 0.000663$) and Spearman rank correlation ($ho = -0.2208, p = 0.003145$) confirm a significant negative relationship between daily screen time and academic ratings, rejecting the Null Hypothesis ($H_0$).
- **Distraction & Multitasking:** **84.2%** of respondents experience distraction while studying, and **82.5%** multitask with social media platforms while completing academic assignments.
- **4-Hour Usage Threshold:** Among heavy users spending over 4 hours/day on social media ($n = 33$), none reported an "Excellent" academic rating, and this cohort accounted for 50.0% of all "Poor" ratings.

## Repository Structure
```text
Social-Media-Impact-on-Academic-Performance/
├── README.md
├── Report/
│   └── Impact_of_Social_Media_on_Academic_Performance_Full_Report.pdf
├── Data/
│   └── Survey_Responses.csv
└── Code/
    └── statistical_analysis.py
```

## Tools & Libraries Used
- **Data Collection:** Google Forms & MS Excel
- **Statistical Computing & Visualization:** Python 3 (`pandas`, `numpy`, `scipy.stats`, `matplotlib`, `seaborn`)
