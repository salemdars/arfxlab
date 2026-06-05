import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Ekranda satır satır belirecek profesyonel PyTorch ve Sismik Veri kodumuz
lines = [
    "import torch",
    "import torch.nn as nn",
    "import segyio",
    "import numpy as np",
    "",
    "# F3 ve Thebe sismik hacimleri icin optimize edilmis veri yukleyici",
    "def load_seismic_volume(file_path):",
    "    with segyio.open(file_path, 'r', ignore_geometry=True) as segy:",
    "        segy.mmap()",
    "        volume = np.asarray([np.copy(tr) for tr in segy.trace])",
    "    return volume",
    "",
    "# H200 / P100 Multi-GPU Dagitik Egitim (Distributed Training) Yapilandirmasi",
    "def initialize_model():",
    "    model = ResUNet(in_channels=1, out_channels=1)",
    "    if torch.cuda.device_count() > 1:",
    "        print(f'Bütünleşik {torch.cuda.device_count()} GPU kullaniliyor.')",
    "        model = nn.DataParallel(model)",
    "    ",
    "    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')",
    "    model.to(device)",
    "    return model",
    "",
    ">>> Yapisal Benzerlik Indeksi (SSIM) Kaybi ile Optimizasyon Basliyor..."
]

# Koyu VS Code / Terminal Teması Ayarları
fig, ax = plt.subplots(figsize=(10, 6), facecolor='#1e1e1e')
ax.set_facecolor('#1e1e1e')
ax.axis('off')

# Metin objesi (Başlangıçta boş)
text_obj = ax.text(0.02, 0.95, "", color='#56b6c2', family='monospace', fontsize=12, va='top', ha='left')

def animate(i):
    # i değeri arttıkça satırlar tek tek görünür hale gelir
    visible_lines = "\n".join(lines[:i])
    text_obj.set_text(visible_lines)
    return text_obj,

# Toplam satır sayısından biraz daha fazla kare ayarlayarak sonunda bekleme süresi yaratıyoruz
total_frames = len(lines) + 10 
ani = animation.FuncAnimation(fig, animate, frames=total_frames, interval=250, blit=True)

print("Kod yazım animasyonu işleniyor (Bu işlem birkaç saniye sürebilir)...")
ani.save('kod_animasyonu.gif', writer='pillow')
print("Başarılı! 'kod_animasyonu.gif' dosyası kaydedildi.")
