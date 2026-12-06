from django.shortcuts import render
from .models import TeklifTalebi


def anasayfa(request):
    mesaj = None
    if request.method == "POST":
        TeklifTalebi.objects.create(
            ad_soyad=request.POST.get("ad_soyad", "").strip(),
            telefon=request.POST.get("telefon", "").strip(),
            whatsapp=request.POST.get("whatsapp","").strip(),
            hizmet_turu=request.POST.get("hizmet_turu", TeklifTalebi.HizmetTuru.EVDEN_EVE),
            guzergah_veya_sehir=request.POST.get("guzergah_veya_sehir", "").strip(),
            notlar=request.POST.get("notlar", "").strip(),
        )
        mesaj = "Teklif talebiniz alındı. En kısa sürede dönüş yapılacaktır."
    return render(request, "teklifler/anasayfa.html",{"mesaj":mesaj})