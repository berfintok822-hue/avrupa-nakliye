from django.contrib import admin 
from .models import TeklifTalebi

@admin.register(TeklifTalebi)
class TeklifTalebiAdmin(admin.ModelAdmin):
    list_display = (
        "ad_soyad",
        "telefon",
        "whatsapp",
        "hizmet_turu",
        "guzergah_veya_sehir",
        "durum",
        "olusturulma_tarihi",
    )
    list_filter = ("hizmet_turu", "durum", "olusturulma_tarihi")
    search_fields = ("ad_soyad", "telefon", "whatsapp", "guzergah_veya_sehir", "notlar")
    list_editable = ("durum",)
    ordering = ("-olusturulma_tarihi",)
