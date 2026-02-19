import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Springer uyumlu ayarlar
plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "serif"
plt.rcParams["axes.edgecolor"] = "black"

# Dosya yolu ve veri okuma
file_path = r"C:\Users\mehme\OneDrive\Desktop\ET_makalesi.xlsx"
df = pd.read_excel(file_path)
df['Tarih'] = pd.to_datetime(df['Tarih'])

# Sayısal verileri güvenli şekilde dönüştür
for col in ['Eto', 'ETc', 'BREB']:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Renk paleti
colors = {
    'Eto': '#1b1b1b',    # Siyah
    'ETc': '#005f73',    # Petrol mavi
    'BREB': '#9e2a2b'    # Koyu kırmızı
}

# Grafik alanı: 3 satır x 1 sütun
fig, axes = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

# Y etiketi hizalama fonksiyonu
def set_ylabel_aligned(ax, label):
    ax.set_ylabel(label, labelpad=18, fontsize=12, fontweight='normal',
                  rotation=90, va='center', ha='center')
    ax.yaxis.set_label_coords(-0.07, 0.5)

# Gösterilecek bilgileri belirle
params = ['Eto', 'ETc', 'BREB']
labels = ["ET$_o$\n(mm)", "ET$_c$\n(mm)", "ET\n(mm)"]

# Her bir grafik için döngü
for i, param in enumerate(params):
    ax = axes[i]
    ax.plot(df['Tarih'], df[param], color=colors[param], linewidth=1.5)
    set_ylabel_aligned(ax, labels[i])

    # Ortalama ve toplam hesapla
    mean_val = df[param].mean()
    total_val = df[param].sum()

    # Bilgi kutusu
    info_text = f"Total: {total_val:.1f} mm\nMean: {mean_val:.2f} mm/day"
    ax.text(0.01, 0.90, info_text, transform=ax.transAxes,
            fontsize=12, verticalalignment='top',
            bbox=dict(boxstyle="round,pad=0.3", facecolor='white', edgecolor='black', alpha=1))

    # Kılavuz çizgiler
    ax.grid(True, linestyle='--', alpha=0.3)

# Fenolojik evreler ve tarihleri
phenology = {
    "Sowing": "2014-10-20",
    "  Emergence": "2014-11-01",
    "3rd\nLeaf": "2014-11-11",
    "Tillering": "2014-12-05",
    "Stem Elongation": "2015-03-24",
    "Heading": "2015-05-01",
    "Flowering": "2015-05-26",
    "Maturity": "2015-06-11",
    "Harvest": "2015-06-26"
}
phenology_dates = {k: pd.to_datetime(v) for k, v in phenology.items()}

# X ve Y ekseni ayarları + spine düzenlemesi
for ax in axes:
    # X ekseni tarih formatı
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=15))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d-%m-%Y'))

    # X/Y tick yazıları (fontsize = 12, siyah)
    ax.tick_params(axis='x', labelsize=12, colors='black')
    ax.tick_params(axis='y', labelsize=12, colors='black')

    # Eksen çizgilerini siyah ve kalın yap
    ax.spines['left'].set_color('black')
    ax.spines['left'].set_linewidth(1.5)

    ax.spines['bottom'].set_color('black')
    ax.spines['bottom'].set_linewidth(1.5)

    # Üst ve sağ çizgileri kaldır
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)

    # Tarih yazılarını döndür
    for label in ax.get_xticklabels():
        label.set_rotation(45)
        label.set_verticalalignment('top')
        label.set_y(-0.25)
        label.set_fontsize(12) 

# Fenolojik dönem çizgileri ve etiketleri
for ax in axes:
    ymin, ymax = ax.get_ylim()
    y_text_pos = ymin - (ymax - ymin) * 0.001
    for label, date in phenology_dates.items():
        ax.axvline(date, color='gray', linestyle='--', linewidth=1, alpha=0.7)

    # Etiketler sadece en alttaki grafiğe
    if ax == axes[-1]:
        for label, date in phenology_dates.items():
            ax.text(date, y_text_pos, label, rotation=15,
                    ha='right', va='top', fontsize=11, color='black',fontweight='bold')

plt.tight_layout()
plt.savefig("C:/Users/mehme/OneDrive/Desktop/Figure7.png", dpi=300, bbox_inches='tight')
plt.show()


