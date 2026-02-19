import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Dosyayı oku
file_path = r"C:\Users\mehme\OneDrive\Desktop\PM-BREB_iliskisi.xlsx"
df = pd.read_excel(file_path)

# Kolon isimlerini temizle, eksik satırları çıkar
df = df.rename(columns=lambda x: x.strip())
df = df.dropna(subset=['FAO-56 PM', 'BREB-PM'])

# X ve Y verisi (değiştirildi)
x = df['FAO-56 PM']   # şimdi x = PM
y = df['BREB-PM']     # şimdi y = BREB

# Otomatik regresyonla R² hesapla (bilgi için)
slope_auto, intercept_auto, r_value, p_value, std_err = linregress(x, y)
r_squared = r_value ** 2

# Manuel denklem (y = 0.662x + 0.8296)
manual_slope = 0.662
manual_intercept = 0.8296

# Manuel doğrusal çizgi
y_manual = manual_slope * x + manual_intercept

# Virgül formatı için stringler
slope_str = f"{manual_slope:.3f}".replace('.', ',')
intercept_str = f"{manual_intercept:.4f}".replace('.', ',')
r_squared_str = f"{r_squared:.4f}".replace('.', ',')

eq_text = f"y = {slope_str}x + {intercept_str}\nR² = {r_squared_str}"

# Grafik oluştur
plt.figure(figsize=(8, 6))
plt.scatter(x, y, color='#0077b6', alpha=0.7, label='Data points')

# Manuel doğrusal çizgiyi çiz
plt.plot(x, y_manual, color='#d00000', linestyle='--', label='Manual fit line')

# Denklem ve R² kutucuğu
plt.text(0.02, 0.98, eq_text, transform=plt.gca().transAxes,
         fontsize=10, verticalalignment='top', horizontalalignment='left',
         bbox=dict(boxstyle="round,pad=0.4", facecolor='white', edgecolor='black', alpha=0.7))

# Ekseni etiketle (değiştirildi)
plt.xlabel(r"$ET_{c}$ (mm/day)", fontsize=11)
plt.ylabel("ET (mm/day)", fontsize=11)
plt.grid(True, linestyle='--', alpha=0.3)
plt.legend()
plt.tight_layout()

# Kaydet ve göster
plt.savefig(r"C:\Users\mehme\OneDrive\Desktop\Figure8.png", dpi=300, bbox_inches='tight')
plt.show()


