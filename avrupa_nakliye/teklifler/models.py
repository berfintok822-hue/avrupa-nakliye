from django.db import models

class TeklifTalebi(models.Model):
    class HizmetTuru(models.TextChoices):
        EVDEN_EVE = "evden_eve", "Evden Eve Nakliyat"
        SEHIRLER_ARASI = "sehirler_arası", "Şehirler Arası Nakliyat"
        PAKETLEME = "paketleme", "Paketleme Hizmeti"
        TASARIM = "tasima", "Eşya Taşıma"

    class Durum(models.TextChoices):
        YENI = "yeni", "Yeni Talep"
        INCELENIYOR = "inceleniyor", "İnceleniyor"
        ONAYLANDI = "onaylandı", "Onaylandı"
        TAMAMLANDI = "tamamlandı", "Tamamlandı"
        IPTAL = "iptal", "İptal"

    ad_soyad = models.CharField("Ad Soyad", max_length=120)
    telefon = models.CharField("Teelefon", max_length=30)
    whatsapp = models.CharField("Whatsapp", max_length=30, blank=True)
    hizmet_turu = models.CharField(
        "Hizmet Türü",
        max_length=30,
        choices=HizmetTuru.choices,
        default=HizmetTuru.EVDEN_EVE,
    )
    guzergah_veya_sehir = models.CharField(
        "İstanbul Avrupa / Şehirler Arası Varış Yeri",
            max_length=150,    
    )    
    notlar =models.TextField("Notlar / Oda & Kat bilgisi", blank=True)
    durum = models.CharField(
        "Talep Durumu",
        max_length=20,
        choices=Durum.choices,
        default=Durum.YENI,
    )       
    olusturulma_tarihi = models.DateTimeField("Oluşturulma Tarihi", auto_now_add=True)

    class Meta:
        verbose_name = "Teklif Talebi"
        verbose_name_plural = "Teklif Talepleri"
        ordering =["-olusturulma_tarihi"]

    def __str__(self):
        return f"{self.ad_soyad} - {self.get_hizmet_turu_display()} ({self.guzergah_veya_sehir})"
    