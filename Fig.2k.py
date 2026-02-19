import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Springer uyumlu ayarlar
plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "serif"
plt.rcParams["axes.edgecolor"] = "black"

# Veriyi oku ve hazırla
file_path = r"C:\Users\mehme\OneDrive\Desktop\tez_makalesi_veriler.xlsx"
df = pd.read_excel(file_path)
df['Tarih'] = pd.to_datetime(df['Tarih'])

numeric_cols = ['T1m', 'T2m', 'RH1m', 'RH2m', 'Rs', 'Rn', 'G', 'u2']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Rs'deki 0'ları NaN yap → Günlük ortalama alırken ihmal edilir
df['Rs'] = df['Rs'].where(df['Rs'] != 0, pd.NA)

# Tarihi indeks olarak ayarla
df.set_index('Tarih', inplace=True)

# Günlük ortalama değerleri al (Rs'de 0'lar hariç)
daily_df = df.resample('D').mean().reset_index()
time = daily_df['Tarih']

# Renkler
colors = {
    'T1m': '#1b1b1b',
    'T2m': '#4b4b4b',
    'RH1m': '#00736a',
    'RH2m': '#005b96',
    'Rs': '#9e2a2b',
    'Rn': '#6a4c93',
    'G': '#3e3e3e',
    'u2': '#1d3557'
}

# Grafik
fig, axes = plt.subplots(4, 2, figsize=(16, 14), sharex=True)

def set_ylabel_aligned(ax, label):
    ax.set_ylabel(label, labelpad=18, fontsize=14, fontweight='normal',
                  rotation=90, va='center', ha='center',color='black')
    ax.yaxis.set_label_coords(-0.07, 0.5)

# 1. Satır
axes[0,0].plot(time, daily_df['T1m'], color=colors['T1m'], linewidth=1.5)
set_ylabel_aligned(axes[0,0], "T$_{1m}$ (°C)")
axes[0,0].grid(True, linestyle='--', alpha=0.3)

axes[0,1].plot(time, daily_df['Rs'], color=colors['Rs'], linewidth=1.5)
set_ylabel_aligned(axes[0,1], "R$_s$ (W/m²)")
axes[0,1].grid(True, linestyle='--', alpha=0.3)

# 2. Satır
axes[1,0].plot(time, daily_df['T2m'], color=colors['T2m'], linewidth=1.5)
set_ylabel_aligned(axes[1,0], "T$_{2m}$ (°C)")
axes[1,0].grid(True, linestyle='--', alpha=0.3)

axes[1,1].plot(time, daily_df['Rn'], color=colors['Rn'], linewidth=1.5)
set_ylabel_aligned(axes[1,1], "R$_n$ (W/m²)")
axes[1,1].grid(True, linestyle='--', alpha=0.3)

# 3. Satır
axes[2,0].plot(time, daily_df['RH1m'], color=colors['RH1m'], linewidth=1.5)
set_ylabel_aligned(axes[2,0], "RH$_{1m}$ (%)")
axes[2,0].grid(True, linestyle='--', alpha=0.3)

axes[2,1].plot(time, daily_df['G'], color=colors['G'], linewidth=1.5)
set_ylabel_aligned(axes[2,1], "G (W/m²)")
axes[2,1].grid(True, linestyle='--', alpha=0.3)

# 4. Satır
axes[3,0].plot(time, daily_df['RH2m'], color=colors['RH2m'], linewidth=1.5)
set_ylabel_aligned(axes[3,0], "RH$_{2m}$ (%)")
axes[3,0].grid(True, linestyle='--', alpha=0.3)

axes[3,1].plot(time, daily_df['u2'], color=colors['u2'], linewidth=1.5)
set_ylabel_aligned(axes[3,1], "u$_{2m}$ (m/s)")
axes[3,1].grid(True, linestyle='--', alpha=0.3)

# Ortak X ekseni ayarları
for ax in axes.flatten():
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=15))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d-%m-%Y'))
    for label in ax.get_xticklabels():
        label.set_rotation(45)
    ax.tick_params(axis='both', labelsize=12,color='black')
   # ✓ Y ekseni birim yazılarını 12 punto yap
    ax.tick_params(axis='y', labelsize=12, colors='black')

plt.tight_layout()
plt.savefig("C:/Users/mehme/OneDrive/Desktop/Figure2.png", dpi=300, bbox_inches='tight')
plt.show()


