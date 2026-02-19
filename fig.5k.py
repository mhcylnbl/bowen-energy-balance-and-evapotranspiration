import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as ticker

plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "serif"
plt.rcParams["axes.edgecolor"] = "black"

file_path = r"C:\Users\mehme\OneDrive\Desktop\BREB_filtreli_dklık.xlsx"
df = pd.read_excel(file_path)
df['Tarih'] = pd.to_datetime(df['Tarih'])

numeric_cols = ['delta_e', 'delta_T', 'bowen', 'LE', 'H', 'Rn', 'G']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df['Tarih'] = df['Tarih'].dt.floor('D')
daily_df = df.groupby('Tarih')[numeric_cols].mean().reset_index()
time = daily_df['Tarih']

colors = {
    'delta_e': '#1b1b1b',
    'delta_T': '#00736a',
    'bowen': '#9e2a2b',
    'LE': '#6a4c93',
    'H': '#1d3557',
    'Rn': '#a55200',
    'G': '#0077b6'
}

fig, axes = plt.subplots(6, 1, figsize=(14, 16), sharex=True)

def set_ylabel_aligned(ax, label):
    ax.set_ylabel(label, labelpad=20, fontsize=15, rotation=90, va='center', ha='center')
    ax.yaxis.set_label_coords(-0.07, 0.5)

# 1. delta_e
axes[0].plot(time, daily_df['delta_e'], color=colors['delta_e'], linewidth=1.5)
set_ylabel_aligned(axes[0], "$Δ_e$\n(kPa)")
axes[0].set_ylim(0, 0.2)
axes[0].yaxis.set_major_locator(ticker.MultipleLocator(0.1))
axes[0].grid(True, linestyle='--', alpha=0.3)

# 2. delta_T
axes[1].plot(time, daily_df['delta_T'], color=colors['delta_T'], linewidth=1.5)
set_ylabel_aligned(axes[1], "$Δ_T$\n(°C)")
axes[1].set_ylim(0, 2)
axes[1].yaxis.set_major_locator(ticker.MultipleLocator(1))
axes[1].grid(True, linestyle='--', alpha=0.3)

# 3. Bowen
axes[2].plot(time, daily_df['bowen'], color=colors['bowen'], linewidth=1.5)
set_ylabel_aligned(axes[2], "β")
axes[2].set_ylim(0, 4)
axes[2].yaxis.set_major_locator(ticker.MultipleLocator(1))
axes[2].grid(True, linestyle='--', alpha=0.3)

# 4. LE
axes[3].plot(time, daily_df['LE'], color=colors['LE'], linewidth=1.5)
set_ylabel_aligned(axes[3], "LE\n(W/m²)")
axes[3].set_ylim(0, 500)
axes[3].yaxis.set_major_locator(ticker.MultipleLocator(100))
axes[3].grid(True, linestyle='--', alpha=0.3)

# 5. H
axes[4].plot(time, daily_df['H'], color=colors['H'], linewidth=1.5)
set_ylabel_aligned(axes[4], "H\n(W/m²)")
axes[4].set_ylim(0, 500)
axes[4].yaxis.set_major_locator(ticker.MultipleLocator(100))
axes[4].grid(True, linestyle='--', alpha=0.3)

# 6. Grafik: Rn ve G birlikte (daily_df üzerinden)
axes[5].plot(time, daily_df['Rn'], color=colors['Rn'], label=r'$R_n$', linewidth=1.5)
axes[5].plot(time, daily_df['G'], color=colors['G'], label='G', linewidth=1.5, linestyle='--')
set_ylabel_aligned(axes[5], "$R_n$ and G\n(W/m²)")
axes[5].set_ylim(-10, 500)
axes[5].yaxis.set_major_locator(ticker.MultipleLocator(100))
axes[5].grid(True, linestyle='--', alpha=0.3)
axes[5].legend(loc='upper left', fontsize=15)

# X ekseni
for ax in axes:
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=15))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d-%m-%Y'))
    ax.tick_params(axis='both', labelsize=15)
    for label in ax.get_xticklabels():
        label.set_rotation(45)


plt.tight_layout()
plt.savefig("C:/Users/mehme/OneDrive/Desktop/Figure5.png", dpi=300, bbox_inches='tight')
plt.show()


