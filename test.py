# -*- coding: utf-8 -*-
"""
DNA Data Storage - Test Dosyası
Temel işlemleri test eden basit test scriptleri
"""

from modules.text_processor import TextProcessor
from modules.dna_encoder import DNAEncoder
from modules.visualizer import DNAVisualizer


def test_text_processor():
    """TextProcessor sınıfını test et"""
    print("\n" + "="*60)
    print("TextProcessor Testi")
    print("="*60)
    
    test_cases = ["A", "DNA", "Merhaba", "Hello, World!"]
    
    for text in test_cases:
        processor = TextProcessor(text)
        binary = processor.to_binary()
        print(f"\nMetin: '{text}'")
        print(f"Karakter Sayısı: {processor.get_char_count()}")
        print(f"Bit Sayısı: {processor.get_bit_count()}")
        print(f"Binary: {binary}")


def test_dna_encoder():
    """DNAEncoder sınıfını test et"""
    print("\n" + "="*60)
    print("DNAEncoder Testi")
    print("="*60)
    
    test_binaries = [
        "00",
        "01",
        "10",
        "11",
        "00011011",
        "0100000101000010"
    ]
    
    for binary in test_binaries:
        encoder = DNAEncoder(binary)
        dna = encoder.encode_to_dna()
        complement = encoder.get_complementary_strand()
        info = encoder.get_strand_info()
        
        print(f"\nBinary: {binary}")
        print(f"DNA: {dna}")
        print(f"Tamamlayıcı: {complement}")
        print(f"Nükleotid Sayımı: A={info['nucleotide_count']['A']}, "
              f"C={info['nucleotide_count']['C']}, "
              f"G={info['nucleotide_count']['G']}, "
              f"T={info['nucleotide_count']['T']}")


def test_full_pipeline():
    """Tam işlemi test et"""
    print("\n" + "="*60)
    print("Tam Pipeline Testi")
    print("="*60)
    
    test_text = "Hi"
    print(f"\nOrijinal Metin: '{test_text}'")
    
    # Metin -> Binary
    processor = TextProcessor(test_text)
    binary = processor.to_binary()
    print(f"Binary: {binary}")
    
    # Binary -> DNA
    encoder = DNAEncoder(binary)
    dna = encoder.encode_to_dna()
    complement = encoder.get_complementary_strand()
    
    print(f"DNA Dizisi: {dna}")
    print(f"Tamamlayıcı: {complement}")
    
    # Visualizer bilgisini göster
    print(f"\nDizisi Uzunluğu: {len(dna)} baz")
    print(f"Nükleotid Dağılımı:")
    for nuc in ['A', 'C', 'G', 'T']:
        count = dna.count(nuc)
        print(f"  {nuc}: {count}")


if __name__ == "__main__":
    test_text_processor()
    test_dna_encoder()
    test_full_pipeline()
    print("\n" + "="*60)
    print("Tüm testler tamamlandı!")
    print("="*60 + "\n")
