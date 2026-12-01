import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr, spearmanr

warnings.filterwarnings('ignore')

# 1. LOAD DATASET
script_dir = os.path.dirname(os.path.abspath(__file__))
data_file = os.path.join(script_dir, '..', 'Data', 'Survey_Responses.csv')
df = pd.read_csv(data_file)
df.columns = df.columns.str.strip()

# 2. DEFINE MAPPINGS & ENCODE ORDINAL VALUES (MIDPOINT & LIKERT SCALES)
time_map = {
    'Less than 1 hour': 0.5,
    '1-2 hours': 1.5,
    '2-3 hours': 2.5,
    '3-4 hours': 3.5,
    'More than 4 hours': 4.5
}
acad_map = {'Poor': 1, 'Below Average': 2, 'Average': 3, 'Good': 4, 'Excellent': 5}
freq_map = {'Never': 1, 'Rarely': 2, 'Sometimes': 3, 'Often': 4, 'Always': 5}

cols_to_map = {
    'study_num': ('How many hours per day do you study outside your regular classes?', time_map),
    'sm_num': ('How many hours per day do you spend on social media?', time_map),
    'acad_num': ('How would you rate your academic performance?', acad_map),
    'dist_num': ('How often does social media distract you while studying?', freq_map)
}

for new_col, (orig_col, mapping) in cols_to_map.items():
    if orig_col in df.columns:
        cleaned_series = df[orig_col].dropna().astype(str).str.strip()
        df[new_col] = cleaned_series.map(mapping)

# 3. DESCRIPTIVE STATISTICS
print("=" * 55)
print("SURVEY DESCRIPTIVE STATISTICS")
print("=" * 55)

for col_name in cols_to_map.keys():
    if col_name not in df.columns:
        continue
    series = df[col_name].dropna()
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    print(f"\n--- Statistics for: {col_name} (n = {len(series)}) ---")
    print(f"Mean:               {series.mean():.3f}")
    print(f"Median:             {series.median():.3f}")
    print(f"Standard Deviation: {series.std():.3f}")
    print(f"Q1 (25th %ile):     {q1:.3f}")
    print(f"Q3 (75th %ile):     {q3:.3f}")
    print(f"IQR:                {q3 - q1:.3f}")

# 4. CORRELATION ANALYSIS & HYPOTHESIS TESTING
print("\n" + "=" * 55)
print("HYPOTHESIS TESTING")
print("=" * 55)

valid_pair = df[['sm_num', 'acad_num']].dropna()
if len(valid_pair) > 2:
    r_val, p_val = pearsonr(valid_pair['sm_num'], valid_pair['acad_num'])
    rho_val, rho_p = spearmanr(valid_pair['sm_num'], valid_pair['acad_num'])
    print(f"Sample size evaluated: n = {len(valid_pair)}")
    print(f"Pearson correlation (r):    {r_val:.4f} | p-value: {p_val:.6f}")
    print(f"Spearman correlation (rho): {rho_val:.4f} | p-value: {rho_p:.6f}")

# 5. VISUALIZATIONS: CORRELATION HEATMAP & REGRESSION PLOT
num_cols = ['study_num', 'sm_num', 'acad_num', 'dist_num']
corr_data = df[num_cols].dropna()
if not corr_data.empty:
    plt.figure(figsize=(7, 5))
    sns.heatmap(corr_data.corr(method='spearman'), annot=True, cmap='coolwarm', fmt=".2f", vmin=-1, vmax=1)
    plt.title("Correlation Matrix Heatmap (Spearman Rank)", fontsize=11, fontweight='bold')
    plt.tight_layout()
    plt.show()

if len(valid_pair) > 2:
    plt.figure(figsize=(7, 5))
    sns.regplot(
        data=valid_pair,
        x='sm_num',
        y='acad_num',
        x_jitter=0.15,
        y_jitter=0.15,
        scatter_kws={'alpha': 0.6},
        line_kws={'color': 'red'}
    )
    plt.title("Social Media Usage vs. Academic Performance", fontsize=11, fontweight='bold')
    plt.xlabel("Social Media Usage (Hours/Day)")
    plt.ylabel("Academic Performance (1=Poor to 5=Excellent)")
    plt.tight_layout()
    plt.show()
