import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 1. Koyu tema ayarları (Seismic AI Kimliği)
plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor('#0a0f12')
ax.set_facecolor('#0a0f12')

# 2. X ekseni (Zaman/Derinlik)
x = np.linspace(0, 10, 500)

# Sismik sinyal, Gürültü ve temizlenmiş (ResU-Net) sinyal için boş çizgiler
line_signal, = ax.plot([], [], lw=2, color='#1e3a8a', label='Orijinal Sinyal', alpha=0.5)
line_noisy, = ax.plot([], [], lw=1, color='#ff4444', label='Gürültülü Girdi (Input)', alpha=0.7)
line_cleaned, = ax.plot([], [], lw=3, color='#deff9a', label='ResU-Net Çıktısı (Cleaned)')

ax.set_xlim(0, 10)
ax.set_ylim(-3, 3)
ax.set_title('Sismik Veri Rekonstrüksiyonu (ResU-Net Simülasyonu)', color='#deff9a', fontsize=14)
ax.legend(loc='upper right', facecolor='#1e1e1e', edgecolor='#333')
ax.axis('off') # Eksen çizgilerini gizle (daha fütüristik)

# 3. Animasyon fonksiyonu (Dalgaların akışı)
def animate(i):
    # Ana sismik dalga (düşük frekanslı yapısal veri)
    y_signal = np.sin(x - i * 0.1) + 0.5 * np.sin(2 * (x - i * 0.1))
    
    # Sistematik gürültü eklenmiş hali (Ağa giren veri)
    noise = np.random.normal(0, 0.4, len(x))
    y_noisy = y_signal + noise
    
    # ResU-Net'in temizlediği veri (Gürültüden arındırılmış, hafif gecikmeli)
    y_cleaned = np.sin(x - (i * 0.1) - 0.05) + 0.5 * np.sin(2 * (x - (i * 0.1) - 0.05))

    line_signal.set_data(x, y_signal)
    
    # Animasyonun ilk yarısında gürültüyü göster, ikinci yarısında temizlenmiş hali vurgula
    if i < 100:
        line_noisy.set_data(x, y_noisy)
        line_cleaned.set_data([], [])
    else:
        line_noisy.set_data(x, y_noisy)
        line_noisy.set_alpha(0.2) # Gürültüyü silikleştir
        line_cleaned.set_data(x, y_cleaned) # Temiz veriyi parlat
        
    return line_signal, line_noisy, line_cleaned

# 4. Animasyonu oluştur
ani = FuncAnimation(fig, animate, frames=200, interval=50, blit=True)

# Ekranda Göster
# Ekranda göstermek yerine doğrudan GIF olarak kaydet
print("Sismik animasyon GIF olarak işleniyor, lütfen birkaç saniye bekleyin...")
ani.save('sismik_animasyon.gif', writer='pillow', fps=30)
print("Başarılı! 'sismik_animasyon.gif' dosyası kaydedildi.")

# İsteğe bağlı: Videoyu kaydetmek isterseniz (FFmpeg kuruluysa) alt satırı aktif edebilirsiniz:
# ani.save('seismic_matplotlib_anim.mp4', writer='ffmpeg', fps=30)
