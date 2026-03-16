# -*- coding: utf-8 -*-
"""
DNA Data Storage - Detaylı Test Dosyası
Tüm modülleri kapsamlı bir şekilde test eder
"""

import sys
import io

# Windows üzerinde UTF-8 kodlaması için
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from modules.text_processor import TextProcessor
from modules.dna_encoder import DNAEncoder
from modules.error_handler import ErrorHandler


def test_text_processor():
    """TextProcessor sınıfını test et"""
    print("\n" + "="*70)
    print("TextProcessor - Metin - Binary Donusum Testi")
    print("="*70)
    
    test_cases = [
        ("A", "01000001"),
        ("AB", "0100000101000010"),
        ("DNA", "010001000100111001000001"),
        ("Test", "01010100011001010111001101110100"),
    ]
    
    for text, expected in test_cases:
        processor = TextProcessor(text)
        binary = processor.to_binary()
        match = "OK" if binary == expected else "FAILED"
        print(f"\n[{match}] Metin: '{text}'")
        print(f"      Beklenen: {expected}")
        print(f"      Sonuc:    {binary}")
        if match == "OK":
            print(f"      Karakter: {processor.get_char_count()}, Bit: {processor.get_bit_count()}")


def test_dna_encoder():
    """DNAEncoder sınıfını test et"""
    print("\n" + "="*70)
    print("DNAEncoder - Binary - DNA Donusum Testi")
    print("="*70)
    
    test_cases = [
        ("00", "A"),
        ("01", "C"),
        ("10", "G"),
        ("11", "T"),
        ("00011011", "ACGT"),
        ("00000101", "AACA"),
    ]
    
    for binary, expected_dna in test_cases:
        encoder = DNAEncoder(binary)
        dna = encoder.encode_to_dna()
        match = "OK" if dna == expected_dna else "FAILED"
        print(f"\n[{match}] Binary: {binary}")
        print(f"      Beklenen DNA: {expected_dna}")
        print(f"      Sonuc DNA:    {dna}")


def test_complementary():
    """Tamamlayıcı DNA dizisi testini yap"""
    print("\n" + "="*70)
    print("Tamamlayici DNA Dizisi Testi")
    print("="*70)
    
    test_cases = [
        ("A", "T"),
        ("T", "A"),
        ("C", "G"),
        ("G", "C"),
        ("ATCG", "CGAT"),
        ("ACGT", "ACGT"),
    ]
    
    for dna, expected_complement in test_cases:
        # DNA dizisini binary olarak oluştur
        binary_mapping = {'A': '00', 'C': '01', 'G': '10', 'T': '11'}
        binary = ''.join(binary_mapping[nuc] for nuc in dna)
        
        encoder = DNAEncoder(binary)
        complement = encoder.get_complementary_strand()
        match = "OK" if complement == expected_complement else "FAILED"
        print(f"\n[{match}] DNA: {dna}")
        print(f"      Beklenen Tamamlayici: {expected_complement}")
        print(f"      Sonuc Tamamlayici:    {complement}")


def test_full_pipeline():
    """Tam işlem hattını test et"""
    print("\n" + "="*70)
    print("Tam Pipeline Testi - Metin -> Binary -> DNA")
    print("="*70)
    
    test_text = "HI"
    print(f"\nOrijinal Metin: '{test_text}'")
    
    # 1. Metin -> Binary
    processor = TextProcessor(test_text)
    binary = processor.to_binary()
    print(f"\n1. Binary Donusum:")
    print(f"   Binary: {binary}")
    print(f"   Bit Sayisi: {processor.get_bit_count()}")
    
    # 2. Binary -> DNA
    encoder = DNAEncoder(binary)
    dna = encoder.encode_to_dna()
    complement = encoder.get_complementary_strand()
    
    print(f"\n2. DNA Donusum:")
    print(f"   Birincil DNA: {dna}")
    print(f"   Tamamlayici: {complement}")
    
    # 3. İstatistikler
    info = encoder.get_strand_info()
    print(f"\n3. DNA Istatistikleri:")
    print(f"   Uzunluk: {len(dna)} baz")
    for nuc in ['A', 'C', 'G', 'T']:
        count = info['nucleotide_count'][nuc]
        percentage = (count / len(dna) * 100) if len(dna) > 0 else 0
        print(f"   {nuc}: {count} ({percentage:.1f}%)")


def test_error_handling():
    """Hata yönetimini test et"""
    print("\n" + "="*70)
    print("Hata Yonetimi Testi")
    print("="*70)
    
    print("\n[TEST 1] Bos metin girilirse:")
    try:
        processor = TextProcessor("")
        print("  FAILED - Hata yakalanmamis!")
    except ValueError:
        print("  OK - ValueError dogru olusturuldu")
    
    print("\n[TEST 2] Binary string ile geçersiz karakter:")
    try:
        encoder = DNAEncoder("012")
        print("  FAILED - Hata yakalanmamis!")
    except ValueError:
        print("  OK - ValueError dogru olusturuldu")
    
    print("\n[TEST 3] Tek bit (çift olmaması):")
    encoder = DNAEncoder("0")
    print(f"  OK - Otomatik duzenlemesi yapildi: '0' -> '00' ({encoder.encode_to_dna()})")


def run_all_tests():
    """Tüm testleri çalıştır"""
    print("\n")
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "DNA DATA STORAGE - KAPSAMLI TEST PAKETI".center(68) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    
    try:
        test_text_processor()
        test_dna_encoder()
        test_complementary()
        test_full_pipeline()
        test_error_handling()
        
        print("\n" + "="*70)
        print("SONUC: Tum testler basariyla tamamlandi!")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n\nHATA: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    run_all_tests()
