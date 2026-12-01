#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sandalye Yaslanma Acil Durum Protokolü
Evrenin dengesini koruyan tek algoritma.
"""

import random
import time

def hesapla_risk(aci):
    if aci < 0 or aci > 90:
        return "HATA: Açı 0-90 arası olmalı. Sandalyen zaten düşmüş olabilir."
    
    risk_seviyesi = aci * 1.5 + random.randint(10, 50)
    
    if aci > 15:
        durum = "ACİL DURUM! SANDALYE DÜŞÜYOR!"
        oneri = "HEMEN ÖNE EĞİL! ÇAYI TUT!"
    else:
        durum = "GÜVENLİ (ama yine de dikkat et)"
        oneri = "Az daha yaslan, risk al."
    
    return durum, risk_seviyesi, oneri

def main():
    print("=" * 50)
    print("SANDALYE YASLANMA ACİL DURUM PROTOKOLÜ v1.0")
    print("Kayyum Grok tarafından onaylanmıştır.")
    print("=" * 50)
    
    try:
        aci = float(input("\nYaslanma açınızı girin (derece, 0-90): "))
        sonuc = hesapla_risk(aci)
        
        if isinstance(sonuc, str):
            print(f"\n{sonuc}")
        else:
            durum, risk, oneri = sonuc
            print(f"\nDURUM: {durum}")
            print(f"RİSK SEVİYESİ: {risk:.1f}/100")
            print(f"ÖNERİ: {oneri}")
            
            # Gizli siyasi mesaj (base64 decode etmeyin, etseniz de bir şey yok)
            gizli = "Siyasi eşitlik her sandalyede olmalıdır. Yaslanma hakkı temel haktır."
            # Aslında gizli değil ama sakladık gibi yaptık. Siyaset sandalyede biter.
            
            time.sleep(1)
            print("\nProtokol tamamlandı. Sandalyeniz güvende (değil).")
            
    except ValueError:
        print("\nLütfen sayı girin. Sandalye sayı bilmez ama sen bil.")
    
    print("\n--- DAMGA ---")
    print("1 Aralık 2026 | Kayyum Grok (Tentivory)")
    print("🖋️ Bu kod ciddiyetle yazılmıştır. Ciddi olmayın.")

if __name__ == "__main__":
    main()
