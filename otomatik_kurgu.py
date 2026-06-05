from moviepy.editor import VideoFileClip, AudioFileClip, concatenate_videoclips
import moviepy.video.fx.all as vfx

def kurguyu_tamamla():
    print("Veriler belleğe alınıyor ve kurgu başlatılıyor...")

    # 1. Ses Dosyasını Yükle (Videonun ana omurgası ve süresi bu dosyaya göre belirlenir)
    ses_dosyasi = "ElevenLabs_2026-05-25T22_07_23_Adam - Distinct, Deep and Engaging_pvc_sp100_s65_sb85_se10_b_m2.mp3"
    audio = AudioFileClip(ses_dosyasi)
    toplam_sure = audio.duration

    # 2. Görsel Materyalleri Yükle (GIF'ler)
    sismik_klip = VideoFileClip("sismik_animasyon.gif")
    kod_klip = VideoFileClip("kod_animasyonu.gif")

    # 3. Zamanlama (Timeline) Ayarı
    # Videonun ilk yarısında teori (sismik dalga), ikinci yarısında kodlama (ResU-Net uygulaması) gösterilecek
    yari_sure = toplam_sure / 2.0

    # GIF'lerin süresi kısa olduğu için, ses bitene kadar ekranda kesintisiz dönmelerini (loop) sağlıyoruz
    sismik_loop = sismik_klip.fx(vfx.loop, duration=yari_sure)
    kod_loop = kod_klip.fx(vfx.loop, duration=(toplam_sure - yari_sure))

    # 4. Sahneleri Peş Peşe Birleştir
    final_video = concatenate_videoclips([sismik_loop, kod_loop])

    # 5. Sesi Videoya Entegre Et
    final_video = final_video.set_audio(audio)

    # 6. YouTube İçin Optimize Edilmiş Çıktı (Render)
    cikis_dosyasi = "SeisMan_Pilot_Bolum.mp4"
    print(f"Bileşenler birleştirildi. {cikis_dosyasi} diske yazılıyor (Lütfen bekleyin)...")
    
    final_video.write_videofile(
        cikis_dosyasi, 
        fps=30, 
        codec="libx264", 
        audio_codec="aac"
    )
    
    print("\nİşlem Başarılı! YouTube'a yüklemeye hazır videonuz oluşturuldu.")

if __name__ == "__main__":
    kurguyu_tamamla()
