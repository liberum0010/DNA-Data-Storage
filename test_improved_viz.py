# -*- coding: utf-8 -*-
"""
DNA Görselleştirmesi - İmproved Test
"""

import sys
import io

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from modules.text_processor import TextProcessor
from modules.dna_encoder import DNAEncoder
from modules.visualizer import DNAVisualizer

# Daha uzun bir metin - daha güzel sarmal göreceğiz
test_text = "BIOINFORMATICS"

print("\n" + "="*70)
print("DNA SARMALS - GELİŞTİRİLMİŞ GÖRSELLEŞTİRME TEST")
print("="*70)
print(f"\nMetin: '{test_text}'")
print(f"Uzunluk: {len(test_text)} karakter")

try:
    # Metin → Binary
    processor = TextProcessor(test_text)
    binary = processor.to_binary()
    print(f"\nBinary ({len(binary)} bit): {binary}")
    
    # Binary → DNA
    encoder = DNAEncoder(binary)
    dna = encoder.encode_to_dna()
    complement = encoder.get_complementary_strand()
    
    print(f"DNA ({len(dna)} baz): {dna}")
    print(f"Tamamlayici: {complement}")
    
    # Visualize
    print("\n3D DNA Sarmalı Oluşturuluyor...")
    visualizer = DNAVisualizer(dna, complement)
    visualizer.create_helix_visualization()
    
except Exception as e:
    print(f"Hata: {e}")
