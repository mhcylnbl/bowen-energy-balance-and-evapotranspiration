import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np

# Springer ayarları
plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "serif"
plt.rcParams["axes.edgecolor"] = "black"

# Dosya oku
file_path = r"C:\Users\mehme\OneDrive\Desktop\Bitkibiyokütle_makale.xlsx"
df = pd.read_excel(file_path)
df['Tarih'] = pd.to_datetime(df['Tarih'])

numeric_cols = [
    'Top. Alt. Kuru Biyokütle (kg/ha)',
    'Top. Üst. Kuru Biyokütle (kg/ha)',
    'Bitki Kuru Biyokütle (kg/ha)',
    'Bitki (gövde) Boyu (cm)',
    'LAI'
]
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce')

time = df['Tarih']

colors = {
    'below': '#4361ee',
    'above': '#f3722c',
    'total': '#2a9d8f',
    'height': '#9b2226',
    'lai': '#6a4c93'
}

fig, axes = plt.subplots(5, 1, figsize=(14, 12), sharex=True)

def set_ylabel_aligned(ax, label):
    ax.set_ylabel(label, labelpad=20, fontsize=12,
                  rotation=90, va='center', ha='center')
    ax.yaxis.set_label_coords(-0.07, 0.5)

# --- Fonksiyon: Biomass eksenini 5000'lik adımlarla ayarla ---
def nice_axis(ax, data, step=5000):
    ymax = np.nanmax(data)
    ymax_round = int(np.ceil(ymax / step) * step)
    ax.set_ylim(0, ymax_round)
    ax.set_yticks(np.arange(0, ymax_round + step, step))

# 1. Below-ground biomass
axes[0].plot(time, df['Top. Alt. Kuru Biyokütle (kg/ha)'], color=colors['below'], linewidth=1.5)
set_ylabel_aligned(axes[0], "Below-ground\nBiomass\n(kg/ha)")
nice_axis(axes[0], df['Top. Alt. Kuru Biyokütle (kg/ha)'], step=20)

# 2. Above-ground biomass
axes[1].plot(time, df['Top. Üst. Kuru Biyokütle (kg/ha)'], color=colors['above'], linewidth=1.5)
set_ylabel_aligned(axes[1], "Above-ground\nBiomass\n(kg/ha)")
nice_axis(axes[1], df['Top. Üst. Kuru Biyokütle (kg/ha)'], step=5000)

# 3. Total Dry Biomass
axes[2].plot(time, df['Bitki Kuru Biyokütle (kg/ha)'], color=colors['total'], linewidth=1.5)
set_ylabel_aligned(axes[2], "Total Dry\nBiomass\n(kg/ha)")
nice_axis(axes[2], df['Bitki Kuru Biyokütle (kg/ha)'], step=5000)

# 4. Plant Height
axes[3].plot(time, df['Bitki (gövde) Boyu (cm)'], color=colors['height'], linewidth=1.5)
set_ylabel_aligned(axes[3], "Plant\nHeight\n(cm)")
axes[3].set_ylim(0, 110)
axes[3].set_yticks(range(0, 110, 20))

# 5. LAI
axes[4].plot(time, df['LAI'], color=colors['lai'], linewidth=1.5)
set_ylabel_aligned(axes[4], "Leaf Area\nIndex (LAI)")
axes[4].set_ylim(0, 5)
axes[4].set_yticks(range(0, 6, 1))

# Ortak x ekseni - sadece veri tarihleri
axes[-1].set_xticks(time)
axes[-1].set_xticklabels(time.dt.strftime('%d-%m-%Y'), rotation=45, ha='right', fontsize=12)

# Grid & genel ayarlar
for ax in axes:
    ax.grid(True, linestyle='--', alpha=0.3)
    ax.tick_params(axis='y', labelsize=12, colors='black')
    ax.tick_params(axis='x', labelsize=10, colors='black')
    ax.spines['left'].set_color('black')
    ax.spines['left'].set_linewidth(1.5)
    ax.spines['bottom'].set_color('black')
    ax.spines['bottom'].set_linewidth(1.5)

plt.tight_layout()
plt.savefig("C:/Users/mehme/OneDrive/Desktop/Figure4.png", dpi=300, bbox_inches='tight')
plt.show()


