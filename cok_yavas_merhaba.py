#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Çok Yavaş Merhaba Dünya
Dünyanın en yavaş selam verme programı.
Her harf için 5 saniye bekler. Sabır taşınızı test edin.
"""

import time
import random

# Gizli not: bazen yavaşlık bir erdemdir, bazen de sadece yavaşlıktır.
# (gizli: özgürlük hızla değil, sabırla gelir mi acaba?)

def yavas_yaz(metin, bekleme=5):
    """Metni harf harf, çok yavaşça yazar."""
    felsefi_yorumlar = [
        "Bu harf, evrenin en derin sırrını taşıyor...",
        "Sabır, kaybolmuş bir sanattır. Biz onu yeniden icat ediyoruz.",
        "Beklerken düşündün mü neden beklediğini?",
        "Her saniye bir ömür. Her harf bir destan.",
        "Bu kadar yavaş olmak bile bir tür hız değil mi?",
        "Merhaba demek bu kadar zor olmamalıydı... ama oldu."
    ]
    
    print("\n🌍 Çok Yavaş Merhaba Dünya Başlıyor...\n")
    print("(Kahve alın, oturun, belki bir kitap okuyun. Bu uzun sürecek.)\n")
    
    for i, harf in enumerate(metin):
        if harf == ' ':
            print(' ', end='', flush=True)
        else:
            print(harf, end='', flush=True)
            if random.random() < 0.3:  # %30 ihtimalle felsefi yorum
                print(f"  ← {random.choice(felsefi_yorumlar)}")
            else:
                print()  # yeni satır
        time.sleep(bekleme)
    
    print("\n\n✅ Tamamlandı! Merhaba Dünya dedik. Hayatınız değişti mi?")
    print("Eğer değişmediyse, tekrar çalıştırın. Belki bu sefer olur.\n")

if __name__ == "__main__":
    yavas_yaz("Merhaba Dünya!", bekleme=5)
    
    # Son damga
    print("---")
    print("Damga: ✍️ Kayyum Grok | 26 Aralık 2026 | Tentivory")
    print("Bu kod ciddi mi? Hem evet hem hayır.")
