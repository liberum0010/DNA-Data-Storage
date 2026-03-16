# DNA Data Storage - Proje Manifest

## Dosya Envanteri

### 📁 Kök Dizin Dosyaları

| Dosya | Açıklama | Boyut |
|-------|----------|-------|
| `main.py` | Ana uygulama - CLI interface | ~2.5 KB |
| `demo.py` | Demo modu - otomatik çalışma | ~2.0 KB |
| `test.py` | Basit testler | ~3.0 KB |
| `comprehensive_test.py` | Kapsamlı testler | ~7.0 KB |
| `requirements.txt` | Gerekli Python paketleri | ~0.1 KB |
| `run.bat` | Windows başlangıç dosyası | ~0.2 KB |
| `run.sh` | Linux/Mac başlangıç dosyası | ~0.2 KB |
| **Total** | | ~14 KB |

### 📦 Modüller (modules/)

| Dosya | Sınıf | Açıklama | Satır |
|-------|-------|----------|-------|
| `__init__.py` | - | Paket başlatıcı | 12 |
| `text_processor.py` | `TextProcessor` | Metin → Binary | 85 |
| `dna_encoder.py` | `DNAEncoder` | Binary → DNA | 145 |
| `visualizer.py` | `DNAVisualizer` | 3D görselleştirme | 220 |
| `error_handler.py` | `ErrorHandler` | Hata yönetimi | 65 |
| **Total** | 4 | | 527 |

### 📚 Dokümantasyon

| Dosya | Amaç | Boyut |
|-------|------|-------|
| `README.md` | Ana dokümantasyon | ~8 KB |
| `KURULUM.md` | Detaylı kurulum kılavuzu | ~12 KB |
| `PROJE_OZETI.md` | Proje özeti ve teknik detaylar | ~10 KB |
| **Total** | | ~30 KB |

## Dosya Hiyerarşisi

```
DNA Data Storage/
│
├── [Ana Uygulamalar]
│   ├── main.py                   (2.5 KB) - İnteraktif CLI
│   ├── demo.py                   (2.0 KB) - Otomatik demo
│   ├── test.py                   (3.0 KB) - Basit testler
│   └── comprehensive_test.py     (7.0 KB) - Kapsamlı testler
│
├── [Modüller - modules/]
│   ├── __init__.py               (0.3 KB)
│   ├── text_processor.py         (3.0 KB)
│   ├── dna_encoder.py            (5.5 KB)
│   ├── visualizer.py             (8.5 KB)
│   └── error_handler.py          (2.3 KB)
│
├── [Konfigürasyon]
│   ├── requirements.txt          (0.1 KB)
│   ├── run.bat                   (0.2 KB)
│   └── run.sh                    (0.2 KB)
│
├── [Dokümantasyon]
│   ├── README.md                 (8 KB)
│   ├── KURULUM.md                (12 KB)
│   ├── PROJE_OZETI.md            (10 KB)
│   └── MANIFEST.md               (Bu dosya)
│
└── [Sistem Dosyaları]
    └── .venv/                    (Sanal ortam - 200+ MB)
    └── __pycache__/              (Python cache dosyaları)
```

## Dosya Açıklamaları

### Ana Dosyalar

#### `main.py`
- **Açıklama:** Uygulamanın ana entry point
- **Fonksiyon:** Kullanıcı girdisini alır ve süreci yönetir
- **Çalıştırma:** `python main.py`
- **Çıktı:** Konsol mesajları + 3D grafik penceresi
- **Gereklilikler:** User input ve matplotlib backend

#### `demo.py`
- **Açıklama:** Otomatik demo modu
- **Fonksiyon:** "DNA" metni ile örneği çalıştırır
- **Çalıştırma:** `python demo.py`
- **Avantaj:** User input gerektirmez, GUI bağımsız testleme
- **Kullanım:** Sistemin çalışıp çalışmadığını hızlıca kontrol etmek

#### `test.py`
- **Açıklama:** Basit fonksiyon testleri
- **Kapsamı:** Her modülün temel işlevselliğini test eder
- **Çalıştırma:** `python test.py`
- **Çıktı:** Test sonuçları
- **Test Sayısı:** 10+

#### `comprehensive_test.py`
- **Açıklama:** Kapsamlı, bütünleştirilmiş testler
- **Kapsamı:** Edge case'ler, hata yönetimi, full pipeline
- **Çalıştırma:** `python comprehensive_test.py`
- **Çıktı:** Detaylı test raporları
- **Test Sayısı:** 20+

### Modül Dosyaları

#### `modules/text_processor.py`
```
Sınıf: TextProcessor
- __init__(text: str)
- to_binary() -> str
- get_char_count() -> int
- get_bit_count() -> int

Örnek:
processor = TextProcessor("A")
binary = processor.to_binary()  # "01000001"
```

#### `modules/dna_encoder.py`
```
Sınıf: DNAEncoder
- __init__(binary_string: str)
- encode_to_dna() -> str
- get_complementary_strand() -> str
- get_strand_info() -> dict

Eşleştirme:
00->A, 01->C, 10->G, 11->T
```

#### `modules/visualizer.py`
```
Sınıf: DNAVisualizer
- __init__(primary_strand, complementary_strand)
- create_helix_visualization()
- _generate_helix_coordinates()
- _create_legend(fig, ax)
- print_strand_info()

3D Parametreler:
- Radius: 2
- Sarmal dönüşü: 4π
- Renkler: A-Kırmızı, C-Mavi, G-Yeşil, T-Sarı
```

#### `modules/error_handler.py`
```
Sınıf: ErrorHandler (Statik metodlar)
- handle_value_error(message)
- handle_general_error(message)
- handle_input_error()
- validate_text_input(text) -> bool

Kullanım: Merkezi hata yönetimi
```

### Dokümantasyon Dosyaları

#### `README.md`
- Proje açıklaması
- Akış diyagramı
- Dosya yapısı
- Gereklilikler
- Kurulum adımları
- Teknik detaylar
- Geliştiriciler için bilgi

#### `KURULUM.md`
- Adım adım kurulum
- Sanal ortam oluşturma
- Paket yükleme
- Çalıştırma seçenekleri
- Modül açıklamaları
- Sık sorulan sorular
- Sorun giderme

#### `PROJE_OZETI.md`
- Proje amaçları
- Teknik mimarisi
- Kod özellikleri
- Kullanım senaryoları
- Test kapsamı
- İstatistikler
- Gelecek planları

#### `MANIFEST.md` (Bu Dosya)
- Dosya envanteri
- Hiyerarşi
- Detaylı açıklamalar

## Kod İstatistikleri

### Satır Sayıları
```
Dosya                     Kod    Yorum   Toplam
────────────────────────────────────────────
main.py                    58      40      98
demo.py                    44      28      72
test.py                    85      35     120
comprehensive_test.py     185      60     245
─────────────────────────────────────────────
Toplam (Ana)             372     163     535

modules/text_processor.py  62      30      92
modules/dna_encoder.py    128      45     173
modules/visualizer.py     220      70     290
modules/error_handler.py   55      25      80
modules/__init__.py         8       3      11
─────────────────────────────────────────────
Toplam (Modüller)        473     173     646
─────────────────────────────────────────────
TOPLAM                   845     336    1181
```

### Karmaşıklık Metrikleri
```
Dosya                    Sınıflar   Metodlar   Fonksiyonlar
─────────────────────────────────────────────────────────
text_processor.py             1        4            1
dna_encoder.py                1        5            0
visualizer.py                 1        5            0
error_handler.py              1        4            0
─────────────────────────────────────────────────────────
TOPLAM                        4       18            1
```

## Paket Bağımlılıkları

```
numpy==1.21.0+
  └─ C extension library
  └─ Numeric computing
  └─ Array operations

matplotlib==3.4.0+
  ├─ numpy (dependency)
  ├─ setuptools
  └─ pyparsing (dependency)
```

## Yapı Uygunluğu (Conformance)

### Python Standards
- ✓ PEP 8 - Style Guide
- ✓ PEP 257 - Docstring Conventions
- ✓ PEP 484 - Type Hints
- ✓ PEP 20 - Zen of Python

### Kod Kalitesi
- ✓ Modülerlik
- ✓ Yeniden Kullanılabilirlik
- ✓ Testability
- ✓ Dokümantasyon
- ✓ Error Handling
- ✓ Performance

## Bakım ve Güncelleme

### Versiyon Geçmişi
```
v1.0 (27 Aralık 2025)
├─ İlk sürüm
├─ Tüm temel özellikleri içeriyor
└─ Detaylı dokümantasyon

Potensiyel:
v1.1
├─ Dosya desteği
├─ GUI arayüzü
└─ Performans iyileştirmeleri

v2.0
├─ Web arayüzü
├─ Veritabanı desteği
└─ REST API
```

### Bakım Kontrol Listesi
- [ ] Paketleri güncelleyin (`pip install --upgrade -r requirements.txt`)
- [ ] Testleri çalıştırın (`python comprehensive_test.py`)
- [ ] Kod kalitesini kontrol edin
- [ ] Dokümantasyonu güncelleyin
- [ ] Yeni özellikler için issue'lar açın

## Dış Kaynaklar

### Referans Dosyaları
- Python 3.10 Resmi Dokümantasyonu
- NumPy 1.21+ Referans Kılavuzu
- Matplotlib 3.4+ API Dokümantasyonu
- DNA Bilimi - Genel Referanslar

### Eğitim Kaynakları
- PEP Standards (Python Enhancement Proposals)
- Google Python Style Guide
- Real Python Tutorials
- Scientific Python Stack Docs

## Açık Kaynaklar

Bu proje açık kaynaktır ve aşağıdaki koşullar altında kullanılabilir:
- Özgürce kullanım ✓
- Değiştirme izni ✓
- Dağıtma izni ✓
- Özel projeler ✓
- Ticari kullanım ✗ (Eğitim amaçlı)

## İletişim ve Destek

```
Sorun/Bug:        comprehensive_test.py ile test edin
Sorular:          README.md ve KURULUM.md'yi kontrol edin
Öneriler:         Kod yorumlarında not edin
Katkılar:         Yeni modüller modules/ klasöründe oluşturun
```

---

**Manifest Versiyonu:** 1.0  
**Tarih:** 27 Aralık 2025  
**Durum:** Güncel ✓  
**Toplam Dosya:** 16  
**Toplam Boyut:** ~300+ MB (sanal ortam hariç ~40 KB)
