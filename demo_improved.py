# -*- coding: utf-8 -*-
"""
DNA Görselleştirmesi - Geliştirilmiş Demo
Daha uzun bir DNA dizisi ile 3D sarmalı göster
"""

import sys
import io

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from modules.text_processor import TextProcessor
from modules.dna_encoder import DNAEncoder
from modules.visualizer import DNAVisualizer

# Daha uzun bir metin - güzel sarmal göreceksiniz!
test_text = "GENOMICS"

print("\n" + "="*70)
print("DNA DOUBLE HELIX - GELISHTİRİLMİS GÖRSELLESTİRME DEMO")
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
    print("\n3D DNA Double Helix Oluşturuluyor...")
    print("(Pencere biraz açılması zaman alabilir...)")
    visualizer = DNAVisualizer(dna, complement)
    visualizer.create_helix_visualization()
    
except Exception as e:
    import traceback
    print(f"Hata: {e}")
    traceback.print_exc()
