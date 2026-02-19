import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams["font.family"] = "serif"
plt.rcParams["axes.edgecolor"] = "black"

file_path = r"C:\Users\mehme\OneDrive\Desktop\Kc.xlsx"
df = pd.read_excel(file_path)

stage_translation = {
    "Başlangıç": "Initial",
    "Gelişme": "Development",
    "Orta": "Mid-season",
    "Bitiş": "Late-season"
}
df["Dönemler"] = df["Dönemler"].map(stage_translation)

stages = df["Dönemler"]
calculated_kc = df["Hesaplanan (Kc)"]
reference_kc = df["Kabul (Kc)"]

x = np.arange(len(stages))

fig, ax = plt.subplots(figsize=(8, 5))

# Düz çizgiler, turkuaz ve yeşil renkler
ax.plot(x, calculated_kc, marker='o', linestyle='-', color="#30bfbf", label=r"Calculated $K_c$")
ax.plot(x, reference_kc, marker='s', linestyle='-', color="#3a9d23", label=r"Reference $K_c$")

ax.set_xlabel("Growth Stages", fontsize=12)
ax.set_ylabel(r"Crop Coefficient ($K_c$)", fontsize=12)

ax.set_ylim(top=1.3)
ax.set_xticks(x)
ax.set_xticklabels(stages, rotation=45, ha='right')

ax.legend()

for i in x:
    ax.annotate(f"{calculated_kc.iloc[i]:.2f}", (x[i], calculated_kc.iloc[i]), textcoords="offset points", xytext=(0,5), ha='center', fontsize=7)
    ax.annotate(f"{reference_kc.iloc[i]:.2f}", (x[i], reference_kc.iloc[i]), textcoords="offset points", xytext=(0,-10), ha='center', fontsize=7)

plt.tight_layout()
#plt.savefig("C:/Users/mehme/OneDrive/Desktop/Figure9.png", dpi=300, bbox_inches='tight')
plt.show()


