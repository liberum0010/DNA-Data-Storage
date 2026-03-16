# -*- coding: utf-8 -*-
"""
DNA Data Storage - Otomatik Demo
GUI olmadan çalışan demonstrasyon
"""

import sys
import io

# Windows üzerinde UTF-8 kodlaması için
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from modules.text_processor import TextProcessor
from modules.dna_encoder import DNAEncoder
from modules.visualizer import DNAVisualizer


def demo(text_input):
    """Demonstrasyon fonksiyonu"""
    print("\n" + "="*70)
    print("         DNA DATA STORAGE VISUALIZATION - DEMO")
    print("="*70)
    print(f"\nMetin: '{text_input}'")
    print("-"*70)
    
    try:
        if not text_input:
            raise ValueError("Bos veri girildi! Lutfen en az bir karakter giriniz.")
        
        # Adım 1: Metni binary'e dönüştür
        print("\n[1/4] Metin isleniyor...")
        processor = TextProcessor(text_input)
        binary_string = processor.to_binary()
        print(f"[OK] Binary kodu olusturuldu: {binary_string}")
        
        # Adım 2: Binary'i DNA'ya dönüştür
        print(f"\n[2/4] Binary kod DNA dizilimine donusturuluyor...")
        dna_encoder = DNAEncoder(binary_string)
        dna_strand = dna_encoder.encode_to_dna()
        complementary_strand = dna_encoder.get_complementary_strand()
        
        print(f"[OK] Birincil DNA Dizisi (5' -> 3'): {dna_strand}")
        print(f"[OK] Tamamlayici Dizisi (3' -> 5'): {complementary_strand}")
        
        # Adım 3: Bilgi göster
        info = dna_encoder.get_strand_info()
        print(f"\n[3/4] Bilgiler:")
        print(f"    - Orijinal metin: {len(text_input)} karakter")
        print(f"    - Binary kod: {len(binary_string)} bit")
        print(f"    - DNA dizisi: {len(dna_strand)} baz")
        print(f"    - Nukleotid dagilimi:")
        for nuc in ['A', 'C', 'G', 'T']:
            count = info['nucleotide_count'][nuc]
            percentage = (count / len(dna_strand) * 100) if len(dna_strand) > 0 else 0
            print(f"      {nuc}: {count} ({percentage:.1f}%)")
        
        # Adım 4: Görselleştirme
        print(f"\n[4/4] 3D DNA sarmali gorsellestiriliyror...")
        visualizer = DNAVisualizer(dna_strand, complementary_strand)
        print("[OK] Görselleştirme hazirlaniyror. Pencere acilacak...")
        
        print("\n" + "="*70)
        print("Demo tamamlandi! 3D gorsellestirime penceresi acilmalidir.")
        print("="*70 + "\n")
        
        # Görselleştir
        visualizer.create_helix_visualization()
        
    except Exception as e:
        print(f"\nHATA: {str(e)}")
        return False
    
    return True


if __name__ == "__main__":
    # Demo metinleri
    test_texts = [
        "DNA",
        "Hi",
        "Test"
    ]
    
    # İlk text'i demo olarak çalıştır
    demo(test_texts[0])
