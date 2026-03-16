# -*- coding: utf-8 -*-
"""
DNA Sarmalı Görselleştirme Modülü
DNA dizisini 3D sarmal olarak görselleştiren sınıf
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm


class DNAVisualizer:
    """
    DNA dizisini 3D double helix (çift sarmal) olarak görselleştiren sınıf
    
    Renkler:
        A (Adenin): Kırmızı
        C (Sitozin): Mavi
        G (Guanin): Yeşil
        T (Timin): Sarı
    
    Attributes:
        primary_strand (str): Birincil DNA dizisi
        complementary_strand (str): Tamamlayıcı DNA dizisi
        color_map (dict): Nükleotid-renk eşleştirmesi
    """
    
    # Nükleotid - Renk eşleştirmesi
    COLOR_MAP = {
        'A': '#FF0000',  # Kırmızı (Adenin)
        'C': '#0000FF',  # Mavi (Sitozin)
        'G': '#00AA00',  # Yeşil (Guanin)
        'T': '#FFFF00'   # Sarı (Timin)
    }
    
    # Türkçe açıklamalar
    NUCLEOTIDE_NAMES = {
        'A': 'Adenin',
        'C': 'Sitozin',
        'G': 'Guanin',
        'T': 'Timin'
    }
    
    def __init__(self, primary_strand: str, complementary_strand: str):
        """
        DNAVisualizer sınıfını başlat
        
        Args:
            primary_strand (str): Birincil DNA dizisi
            complementary_strand (str): Tamamlayıcı DNA dizisi
        
        Raises:
            ValueError: Diziler eşit uzunlukta olmalıdır
        """
        if len(primary_strand) != len(complementary_strand):
            raise ValueError("DNA dizileri eşit uzunlukta olmalıdır!")
        
        self.primary_strand = primary_strand
        self.complementary_strand = complementary_strand
        self.length = len(primary_strand)
    
    def _generate_helix_coordinates(self) -> tuple:
        """
        DNA double helix koordinatlarını oluştur
        Gerçekçi DNA çift sarmalı geometrisi
        
        Returns:
            tuple: (primary_coords, complementary_coords, colors_primary, colors_complementary, z)
        """
        n = self.length
        
        # Sarmal parametreleri
        # Her 10 DNA bazı bir tam dönüş (biyolojik olarak gerçekçi)
        turns = (n / 10.0) * (2 * np.pi)
        z = np.linspace(0, 4 * np.pi, n)
        angle = np.linspace(0, turns, n)
        
        # Birincil sarmal (Helix 1) - Üst sarmal
        radius1 = 2.5
        x1 = radius1 * np.cos(angle)
        y1 = radius1 * np.sin(angle)
        
        # Tamamlayıcı sarmal (Helix 2) - Alt sarmal (zıt tarafta, 180 derece kaymış)
        # Gerçekçi çift sarmal için tam zıt konumda
        radius2 = 2.5
        angle2 = angle + np.pi
        x2 = radius2 * np.cos(angle2)
        y2 = radius2 * np.sin(angle2)
        
        # Renkler
        colors_primary = [self.COLOR_MAP[nuc] for nuc in self.primary_strand]
        colors_complementary = [self.COLOR_MAP[nuc] for nuc in self.complementary_strand]
        
        primary_coords = np.array([x1, y1, z])
        complementary_coords = np.array([x2, y2, z])
        
        return primary_coords, complementary_coords, colors_primary, colors_complementary, z
    
    def _get_pair_color(self, nucleotide: str) -> str:
        """
        Baz çiftinin rengini döndür
        
        Args:
            nucleotide (str): Nükleotid (A, C, G, veya T)
        
        Returns:
            str: Renk hex kodu
        """
        # Baz çiftinin ortalama rengi
        pair_map = {
            'A': '#FF8080',  # A-T çifti: açık kırmızı
            'T': '#FF8080',
            'C': '#8080FF',  # C-G çifti: açık mavi
            'G': '#8080FF'
        }
        return pair_map.get(nucleotide, '#808080')
    
    def create_helix_visualization(self):
        """
        3D DNA sarmalını matplotlib ile görselleştir
        Gerçekçi DNA çift sarmalı gösterimi
        """
        # Koordinatları oluştur
        primary_coords, complementary_coords, colors_p, colors_c, z = \
            self._generate_helix_coordinates()
        
        # Figür oluştur
        fig = plt.figure(figsize=(16, 13))
        fig.patch.set_facecolor('#f5f5f5')
        
        ax = fig.add_subplot(111, projection='3d')
        ax.set_facecolor('#ffffff')
        
        # ===== SARMAL ÇİZGİLERİNİ ÇİZ (ARKA PLAN) =====
        ax.plot(
            primary_coords[0, :],
            primary_coords[1, :],
            primary_coords[2, :],
            'k-',
            alpha=0.2,
            linewidth=2.5,
            label='DNA Sarmalı'
        )
        ax.plot(
            complementary_coords[0, :],
            complementary_coords[1, :],
            complementary_coords[2, :],
            'k-',
            alpha=0.2,
            linewidth=2.5
        )
        
        # ===== BİRİNCİL SARMALI ÇİZ (DAIRELER) =====
        for i in range(len(self.primary_strand)):
            ax.scatter(
                primary_coords[0, i],
                primary_coords[1, i],
                primary_coords[2, i],
                c=colors_p[i],
                s=400,  # Daha büyük
                marker='o',
                edgecolors='black',
                linewidth=2,
                alpha=0.9,
                depthshade=False,
                zorder=10
            )
        
        # ===== TAMAMLAYICI SARMALI ÇİZ (KARELER) =====
        for i in range(len(self.complementary_strand)):
            ax.scatter(
                complementary_coords[0, i],
                complementary_coords[1, i],
                complementary_coords[2, i],
                c=colors_c[i],
                s=400,  # Daha büyük
                marker='s',
                edgecolors='black',
                linewidth=2,
                alpha=0.9,
                depthshade=False,
                zorder=10
            )
        
        # ===== BAZ EŞLEŞTİRME ÇİZGİLERİ =====
        # Baz çiftlerini göster - her çifti renginde göster
        for i in range(len(self.primary_strand)):
            # Baz çiftinin rengi - daha açık
            pair_color = self._get_pair_color(self.primary_strand[i])
            
            ax.plot(
                [primary_coords[0, i], complementary_coords[0, i]],
                [primary_coords[1, i], complementary_coords[1, i]],
                [primary_coords[2, i], complementary_coords[2, i]],
                color=pair_color,
                alpha=0.35,
                linewidth=1.2,
                linestyle='-',
                zorder=5
            )
        
        # ===== EKSEN VE LABELLERİ AYARLA =====
        ax.set_xlabel('X Ekseni', fontsize=12, fontweight='bold', labelpad=10)
        ax.set_ylabel('Y Ekseni', fontsize=12, fontweight='bold', labelpad=10)
        ax.set_zlabel('Z Pozisyonu (Bazlar)', fontsize=12, fontweight='bold', labelpad=10)
        
        # ===== BAŞLIK =====
        title_text = f'DNA Double Helix (Çift Sarmal) 3D Görselleştirmesi\n'
        title_text += f'Dizisi: {self.primary_strand[:60]}'
        if len(self.primary_strand) > 60:
            title_text += f'... ({len(self.primary_strand)} baz)\n'
        else:
            title_text += f' ({len(self.primary_strand)} baz)\n'
        
        ax.set_title(
            title_text,
            fontsize=16,
            fontweight='bold',
            pad=30,
            color='#333333'
        )
        
        # ===== RENKLİ EFSANE (LEGEND) =====
        self._create_legend(fig, ax)
        
        # ===== GRİD VE AYARLAMALAR =====
        ax.grid(True, alpha=0.25, linestyle='--', linewidth=0.7, color='gray')
        ax.xaxis.pane.fill = False
        ax.yaxis.pane.fill = False
        ax.zaxis.pane.fill = False
        
        # Eksen çizgilerini açık griye yap
        ax.xaxis.pane.set_edgecolor('#cccccc')
        ax.yaxis.pane.set_edgecolor('#cccccc')
        ax.zaxis.pane.set_edgecolor('#cccccc')
        ax.xaxis.pane.set_linewidth(1.5)
        ax.yaxis.pane.set_linewidth(1.5)
        ax.zaxis.pane.set_linewidth(1.5)
        
        # ===== GÖRÜNÜŞ AÇISI =====
        # DNA'yı iyi gösteren açı (çift sarmalın yapısı belirgin olsun)
        ax.view_init(elev=20, azim=40)
        
        # ===== YAZDIR İSTATİSTİKLERİ =====
        self.print_strand_info()
        
        plt.tight_layout()
        plt.show()
    
    def _create_legend(self, fig, ax):
        """
        Renkli efsane (legend) oluştur
        
        Args:
            fig: Matplotlib figure nesnesi
            ax: Matplotlib axes nesnesi
        """
        from matplotlib.patches import Patch
        from matplotlib.lines import Line2D
        
        # Nükleotid renkleri
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#FF0000', 
                   markersize=13, markeredgecolor='black', markeredgewidth=1.5, 
                   label='A (Adenin)'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#0000FF', 
                   markersize=13, markeredgecolor='black', markeredgewidth=1.5, 
                   label='C (Sitozin)'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#00AA00', 
                   markersize=13, markeredgecolor='black', markeredgewidth=1.5, 
                   label='G (Guanin)'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#FFFF00', 
                   markersize=13, markeredgecolor='black', markeredgewidth=1.5, 
                   label='T (Timin)'),
            # Ayraç
            Line2D([0], [0], color='none', label=''),
            # Şekil açıklaması
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#808080', 
                   markersize=13, markeredgecolor='black', markeredgewidth=1.5, 
                   label='Birincil Sarmal (○)'),
            Line2D([0], [0], marker='s', color='w', markerfacecolor='#808080', 
                   markersize=13, markeredgecolor='black', markeredgewidth=1.5, 
                   label='Tamamlayıcı Sarmal (□)'),
            # Ayraç
            Line2D([0], [0], color='none', label=''),
            # Baz çiftleri
            Line2D([0], [0], color='#FF8080', linewidth=2.5, label='A-T Baz Çifti'),
            Line2D([0], [0], color='#8080FF', linewidth=2.5, label='C-G Baz Çifti'),
        ]
        
        ax.legend(
            handles=legend_elements,
            loc='upper left',
            fontsize=11,
            framealpha=0.97,
            edgecolor='#333333',
            fancybox=True,
            shadow=True,
            title='Açıklamalar',
            title_fontsize=12
        )
    
    def print_strand_info(self):
        """
        DNA dizisi hakkında konsola bilgi yazdır
        """
        print("\n" + "="*70)
        print("DNA DİZİSİ BİLGİLERİ VE İSTATİSTİKLERİ")
        print("="*70)
        print(f"\n📊 DİZİ UZUNLUĞU: {self.length} baz")
        print(f"\n🧬 BİRİNCİL DİZİ (5' → 3'): {self.primary_strand}")
        print(f"🧬 TAMAMLAYICI DİZİ (3' → 5'): {self.complementary_strand}")
        
        # Nükleotid dağılımı - Birincil
        print(f"\n📈 NÜKLEOTİD DAĞILIMI (Birincil Dizisi):")
        print("-" * 70)
        
        total = self.length
        for nucleotide in ['A', 'C', 'G', 'T']:
            count = self.primary_strand.count(nucleotide)
            percentage = (count / total) * 100 if total > 0 else 0
            bar_length = int(percentage / 2)
            bar = "█" * bar_length
            print(f"  {nucleotide} ({self.NUCLEOTIDE_NAMES[nucleotide]:8s}): {count:3d} ({percentage:5.1f}%) {bar}")
        
        # GC content (önemli bir biyolojik metrik)
        gc_content = ((self.primary_strand.count('G') + self.primary_strand.count('C')) / total * 100) if total > 0 else 0
        print(f"\n🔬 GC İçeriği: {gc_content:.1f}% (DNA stabilitesinin göstergesi)")
        
        print("\n" + "="*70 + "\n")
