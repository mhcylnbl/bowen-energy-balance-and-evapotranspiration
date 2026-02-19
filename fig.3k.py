import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Excel dosyasını oku
file_path = r"C:\Users\mehme\OneDrive\Desktop\rain.xlsx"
df = pd.read_excel(file_path)

# Tarih sütununu datetime formatına çevir
df["Date"] = pd.to_datetime(df["Date"])

# Tarihe göre sırala (emin olmak için)
df = df.sort_values("Date")


# Grafik ayarları
plt.figure(figsize=(12, 6))
plt.plot(df["Date"], df["Rainfall"], color="blue", linewidth=2)

# X ekseni: 15 günlük aralıklarla tarih gösterimi
plt.gca().xaxis.set_major_locator(mdates.DayLocator(interval=15))
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%d-%m-%Y"))
plt.xticks(rotation=45)
#ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
# Eksen başlıkları ve grafik başlığı
plt.xlabel("Date")
plt.ylabel("Rainfall (mm)")

plt.grid(True)
plt.tight_layout()
plt.savefig("C:/Users/mehme/OneDrive/Desktop/Figure3.png", dpi=300, bbox_inches='tight')
plt.show()


