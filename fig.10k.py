import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

# Springer-style
plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "serif"
plt.rcParams["axes.edgecolor"] = "black"

# Veri oku
file_path = r"C:\Users\mehme\OneDrive\Desktop\aylık_mm.xlsx"
df = pd.read_excel(file_path)

# Türkçe'den İngilizceye ay isimleri
month_translation = {
    "Ekim": "October",
    "Kasım": "November",
    "Aralık": "December",
    "Ocak": "January",
    "Şubat": "February",
    "Mart": "March",
    "Nisan": "April",
    "Mayıs": "May",
    "Haziran": "June"
}

df['Month'] = df['Aylar'].map(month_translation)
month_order = ["October", "November", "December", "January", "February", "March", "April", "May", "June"]
df['Month'] = pd.Categorical(df['Month'], categories=month_order, ordered=True)
df = df.sort_values('Month')

# Grafik ayarları
months = df['Month']
bar_width = 0.25
x = np.arange(len(months))

fig, ax = plt.subplots(figsize=(12, 6))

# Hafif 3D renk tonları
colors = {
    'precip': '#0077b6',
    'etc': '#00b4d8',
    'breb': '#e63946'
}

# Çubuk çizimi (üst üste bindirilen açık-koyu tonlar gölge etkisi verir)
bars1 = ax.bar(x - bar_width, df['Yağış'], width=bar_width, label='Precipitation', color=colors['precip'], edgecolor='black', linewidth=0.6)
bars2 = ax.bar(x, df['ETc'], width=bar_width, label='ET$_c$', color=colors['etc'], edgecolor='black', linewidth=0.6)
bars3 = ax.bar(x + bar_width, df['BREB'], width=bar_width, label='ET ', color=colors['breb'], edgecolor='black', linewidth=0.6)

# Gölge efekti: her çubuğun arkasına biraz büyük açık renk dikdörtgen
for bar in bars1:
    ax.add_patch(Rectangle((bar.get_x() + 0.02, 0), bar.get_width(), bar.get_height(), 
                           facecolor='lightgrey', zorder=0, alpha=0.2))

for bar in bars2:
    ax.add_patch(Rectangle((bar.get_x() + 0.02, 0), bar.get_width(), bar.get_height(), 
                           facecolor='lightgrey', zorder=0, alpha=0.2))

for bar in bars3:
    ax.add_patch(Rectangle((bar.get_x() + 0.02, 0), bar.get_width(), bar.get_height(), 
                           facecolor='lightgrey', zorder=0, alpha=0.2))

# Etiketler
ax.set_xticks(x)
ax.set_xticklabels(months, fontsize=12, rotation=45)
ax.set_ylabel("Evapotranspiration (mm)", fontsize=12)
ax.set_title("Monthly Precipitation, Crop Evapotranspiration (ET$_c$), and BREB-Based ET", fontsize=12)

# Izgara, legend
ax.grid(True, linestyle='--', alpha=0.3, axis='y')
ax.legend(fontsize=12)

plt.tight_layout()
plt.savefig("C:/Users/mehme/OneDrive/Desktop/Figure10.png", dpi=300, bbox_inches='tight')
plt.show()


