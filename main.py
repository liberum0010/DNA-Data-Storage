#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DNA Data Storage - Ana Uygulama
Metni ikili sisteme, ardından DNA dizilimine dönüştüren ve 3D sarmal olarak görselleştiren CLI uygulaması.
"""

import sys
import io

# Windows üzerinde UTF-8 kodlaması için
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from modules.text_processor import TextProcessor
from modules.dna_encoder import DNAEncoder
from modules.visualizer import DNAVisualizer
from modules.error_handler import ErrorHandler


def main():
    """Uygulamanın ana fonksiyonu"""
    print("\n" + "="*60)
    print("         DNA DATA STORAGE VISUALIZATION")
    print("="*60)
    print("\nMetnizi girdiğiniz zaman, bunu DNA dizilimine dönüştüreceğim.")
    print("ve 3D görselleştirmesini göstereceğim.\n")
    
    try:
        # Kullanıcıdan metin girişi al
        user_input = input("Lütfen bir metin giriniz: ").strip()
        
        # Hata yönetimi
        if not user_input:
            raise ValueError("Boş veri girildi! Lütfen en az bir karakter giriniz.")
        
        print(f"\n[1/4] Metin işleniyor: '{user_input}'")
        
        # Adım 1: Metni binary'e dönüştür
        text_processor = TextProcessor(user_input)
        binary_string = text_processor.to_binary()
        print(f"[✓] Binary kodu: {binary_string}")
        
        # Adım 2: Binary'i DNA'ya dönüştür
        print(f"\n[2/4] Binary kodu DNA dizilimine donusturuluyor...")
        dna_encoder = DNAEncoder(binary_string)
        dna_strand = dna_encoder.encode_to_dna()
        complementary_strand = dna_encoder.get_complementary_strand()
        
        print(f"[✓] Ilk DNA Dizisi (5' -> 3'): {dna_strand}")
        print(f"[✓] Tamamlayici Dizisi (3' -> 5'): {complementary_strand}")
        
        # Adım 3: Bilgi göster
        print(f"\n[3/4] Bilgiler:")
        print(f"    - Orijinal metin uzunlugu: {len(user_input)} karakter")
        print(f"    - Binary kod uzunlugu: {len(binary_string)} bit")
        print(f"    - DNA dizisi uzunlugu: {len(dna_strand)} baz")
        
        # Adım 4: 3D görselleştirme
        print(f"\n[4/4] 3D DNA sarmali gorsellestiriliyror...")
        visualizer = DNAVisualizer(dna_strand, complementary_strand)
        visualizer.create_helix_visualization()
        print("[✓] Gorsellestirime tamamlandi!")
        
        print("\n" + "="*60)
        print("Proses basariyla tamamlandi!")
        print("="*60 + "\n")
        
    except ValueError as ve:
        ErrorHandler.handle_value_error(str(ve))
    except Exception as e:
        ErrorHandler.handle_general_error(str(e))
        sys.exit(1)


if __name__ == "__main__":
    main()
