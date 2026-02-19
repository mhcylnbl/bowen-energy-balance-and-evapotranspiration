import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Veriyi oku
df = pd.read_excel(r"C:\Users\mehme\OneDrive\Desktop\BREB_filtreli_dklık.xlsx")

# Tarih sütununu datetime olarak ayarla
df["Tarih"] = pd.to_datetime(df["Tarih"], dayfirst=True)

# Mevsim sütunu oluştur
def mevsim_bul(tarih):
    ay = tarih.month
    if ay in [12, 1, 2]:
        return "Winter"
    elif ay in [3, 4, 5]:
        return "Spring"
    elif ay in [6, 7, 8]:
        return "Summer"
    else:
        return "Autumn"

df["Mevsim"] = df["Tarih"].apply(mevsim_bul)

# Korelasyon yapılacak sütunlar (etiketleri ile birlikte)
sütunlar = {
    "delta_e": r"$\Delta e$",     # Buhar basınç farkı
    "delta_T": r"$\Delta T$",     # Sıcaklık farkı
    "bowen": r"$\beta$",          # Bowen oranı
    "Rn": "Rn",
    "G": "G",
    "LE": "LE",
    "H": "H"
}

# Her mevsim için ayrı ayrı korelasyon matrisi çiz
for mevsim in df["Mevsim"].unique():
    df_mevsim = df[df["Mevsim"] == mevsim]
    corr_matrix = df_mevsim[list(sütunlar.keys())].corr()

    plt.figure(figsize=(8, 6))
    sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="RdBu_r", 
                xticklabels=[sütunlar[col] for col in corr_matrix.columns],
                yticklabels=[sütunlar[col] for col in corr_matrix.index])
    
    plt.tight_layout()
    
    plt.show()


