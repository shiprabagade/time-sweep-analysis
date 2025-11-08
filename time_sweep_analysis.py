import pandas as pd
import matplotlib.pyplot as plt


df_ges = pd.read_csv('ges.csv')
df_nvpm = pd.read_csv('nvpm.csv')



ges_date_col = [col for col in df_ges.columns if 'date' in col.lower()]
nvpm_date_col = [col for col in df_nvpm.columns if 'date' in col.lower()]

if not ges_date_col or not nvpm_date_col:
    raise ValueError("Could not find a date column in one of the CSV files.")

ges_date_col = ges_date_col[0]
nvpm_date_col = nvpm_date_col[0]


df_ges[ges_date_col] = pd.to_datetime(df_ges[ges_date_col], errors='coerce')
df_nvpm[nvpm_date_col] = pd.to_datetime(df_nvpm[nvpm_date_col], errors='coerce')

df_ges = df_ges.sort_values(ges_date_col)
df_nvpm = df_nvpm.sort_values(nvpm_date_col)


numeric_cols_ges = df_ges.select_dtypes(include='number').columns.tolist()
numeric_cols_nvpm = df_nvpm.select_dtypes(include='number').columns.tolist()

if not numeric_cols_ges or not numeric_cols_nvpm:
    raise ValueError("No numeric columns found in one of the CSV files.")

value_col_ges = numeric_cols_ges[0]
value_col_nvpm = numeric_cols_nvpm[0]


# Monthly averages
df_ges['Month'] = df_ges[ges_date_col].dt.to_period('M')
df_nvpm['Month'] = df_nvpm[nvpm_date_col].dt.to_period('M')

ges_monthly = df_ges.groupby('Month')[value_col_ges].mean()
nvpm_monthly = df_nvpm.groupby('Month')[value_col_nvpm].mean()


fig, axs = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('GES vs NVPM Analysis Dashboard', fontsize=16, fontweight='bold')

# Time series plot
axs[0, 0].plot(df_ges[ges_date_col], df_ges[value_col_ges], label='GES')
axs[0, 0].plot(df_nvpm[nvpm_date_col], df_nvpm[value_col_nvpm], label='NVPM')
axs[0, 0].set_title('Time Series: GES vs NVPM')
axs[0, 0].set_xlabel('Date')
axs[0, 0].set_ylabel('Value')
axs[0, 0].legend()
axs[0, 0].grid(True)

# Scatter plot

min_len = min(len(df_ges[value_col_ges]), len(df_nvpm[value_col_nvpm]))
axs[0, 1].scatter(
    df_ges[value_col_ges].iloc[:min_len],
    df_nvpm[value_col_nvpm].iloc[:min_len],
    alpha=0.7,
    c='green'
)
axs[0, 1].set_title('Scatter Plot: GES vs NVPM')
axs[0, 1].set_xlabel(f'GES ({value_col_ges})')
axs[0, 1].set_ylabel(f'NVPM ({value_col_nvpm})')
axs[0, 1].grid(True)


# Monthly average trend
axs[1, 0].plot(ges_monthly.index.to_timestamp(), ges_monthly.values, marker='o', label='GES Monthly Avg')
axs[1, 0].plot(nvpm_monthly.index.to_timestamp(), nvpm_monthly.values, marker='o', label='NVPM Monthly Avg')
axs[1, 0].set_title('Monthly Average Trend')
axs[1, 0].set_xlabel('Month')
axs[1, 0].set_ylabel('Monthly Average')
axs[1, 0].legend()
axs[1, 0].grid(True)

# Boxplots
axs[1, 1].boxplot([df_ges[value_col_ges].dropna(), df_nvpm[value_col_nvpm].dropna()],
                  labels=['GES', 'NVPM'])
axs[1, 1].set_title('Distribution Comparison (Boxplot)')
axs[1, 1].set_ylabel('Value')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()


print(f"GES Stats for {value_col_ges}:")
print(df_ges[value_col_ges].describe())

print(f"\nNVPM Stats for {value_col_nvpm}:")
print(df_nvpm[value_col_nvpm].describe())


# Histogram
plt.figure(figsize=(10, 6))
plt.hist(df_ges[value_col_ges].dropna(), bins=15, alpha=0.6, label='GES')
plt.hist(df_nvpm[value_col_nvpm].dropna(), bins=15, alpha=0.6, label='NVPM')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Histogram: GES vs NVPM Value Distribution')
plt.legend()
plt.grid(True)
plt.show()

