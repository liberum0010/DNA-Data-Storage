# DNA Data Storage - Kurulum ve Kullanım Kılavuzu

## Proje Özeti

Bu proje, metni DNA dizilimine dönüştüren ve bunu 3D çift sarmal (Double Helix) olarak görselleştiren bir Python CLI uygulamasıdır.

**Örneğin:**
- Girdi: "DNA"
- Binary: 010001000100111001000001
- DNA Dizisi: CACACATGCAAC
- Görselleştirme: 3D matplotlib grafiği

## Sistem Gereksinimleri

- Python 3.7+
- pip (Python paket yöneticisi)
- 100 MB disk alanı

## Kurulum Adımları

### 1. Proje Dosyalarını İndirin

Proje klasörünü masaüstünüze veya istediğiniz yere indirin.

### 2. Sanal Ortam Oluşturun (Opsiyonel, Önerilir)

```bash
cd "DNA Data Storage"
python -m venv .venv
```

Sanal ortamı etkinleştirin:
- **Windows:**
  ```bash
  .venv\Scripts\activate
  ```
- **Linux/Mac:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Gerekli Paketleri Yükleyin

```bash
pip install -r requirements.txt
```

Yüklenecek paketler:
- `numpy` - Numerik hesaplamalar
- `matplotlib` - Görselleştirme

## Uygulamayı Çalıştırma

### Seçenek 1: Windows Toplu İş Dosyası (En Kolay)

Klasördeki `run.bat` dosyasına çift tıklayın.

### Seçenek 2: Komut Satırında Ana Uygulama

```bash
python main.py
```

Ardından konsola metin giriniz.

### Seçenek 3: Demo Modu (Görselleştirmeyi Görmek İçin)

```bash
python demo.py
```

Otomatik olarak "DNA" metni ile örneği çalıştırır.

### Seçenek 4: Testleri Çalıştırın

Basit testler:
```bash
python test.py
```

Kapsamlı testler:
```bash
python comprehensive_test.py
```

## Dosya Yapısı Açıklaması

```
DNA Data Storage/
│
├── main.py                    # Ana uygulama (CLI)
├── demo.py                    # Otomatik demo modu
├── test.py                    # Basit testler
├── comprehensive_test.py      # Kapsamlı testler
├── run.bat                    # Windows için başlangıç dosyası
├── run.sh                     # Linux/Mac için başlangıç dosyası
├── requirements.txt           # Gerekli paketler
├── README.md                  # Proje dokumentasyonu
│
└── modules/                   # Modüller klasörü
    ├── __init__.py           # Paket başlatıcı
    ├── text_processor.py      # Metin → Binary dönüşümü
    ├── dna_encoder.py         # Binary → DNA dönüşümü
    ├── visualizer.py          # 3D görselleştirme
    └── error_handler.py       # Hata yönetimi
```

## Modüllerin Açıklaması

### `text_processor.py` - TextProcessor Sınıfı

Metni binary koda dönüştürür.

**Kullanım:**
```python
from modules.text_processor import TextProcessor

processor = TextProcessor("Merhaba")
binary = processor.to_binary()  # "01001101011001010111001001101000011000010110001001100001"
```

### `dna_encoder.py` - DNAEncoder Sınıfı

Binary kodu DNA nükleotidlerine dönüştürür ve tamamlayıcı dizisini hesaplar.

**Eşleştirme:**
```
00 → A (Adenin, Kırmızı)
01 → C (Sitozin, Mavi)
10 → G (Guanin, Yeşil)
11 → T (Timin, Sarı)

Tamamlayıcı:
A ↔ T
C ↔ G
```

**Kullanım:**
```python
from modules.dna_encoder import DNAEncoder

encoder = DNAEncoder("00011011")
dna = encoder.encode_to_dna()              # "ACGT"
complement = encoder.get_complementary_strand()  # "ACGT"
```

### `visualizer.py` - DNAVisualizer Sınıfı

DNA dizisini 3D DNA çift sarmalı (Double Helix) olarak matplotlib ile görselleştirir.

**Renkler:**
- A (Adenin): Kırmızı
- C (Sitozin): Mavi
- G (Guanin): Yeşil
- T (Timin): Sarı

**Kullanım:**
```python
from modules.visualizer import DNAVisualizer

visualizer = DNAVisualizer("ATCG", "TAGC")
visualizer.create_helix_visualization()
```

### `error_handler.py` - ErrorHandler Sınıfı

Giriş doğrulaması ve hata mesajlarını yönetir.

## Kullanım Örnekleri

### Örnek 1: "Hi" Metni

```
Lütfen bir metin giriniz: Hi

[1/4] Metin işleniyor: 'Hi'
[✓] Binary kodu: 0100100001101001

[2/4] Binary kodu DNA dizilimine dönüştürülüyor...
[✓] İlk DNA Dizisi (5' -> 3'): CAGACGGC
[✓] Tamamlayıcı Dizisi (3' -> 5'): GCCGTCTG

[3/4] Bilgiler:
    - Orijinal metin uzunluğu: 2 karakter
    - Binary kod uzunluğu: 16 bit
    - DNA dizisi uzunluğu: 8 baz

[4/4] 3D DNA sarmalı görselleştiriliyor...
[✓] Görselleştirme tamamlandı!
```

Ardından 3D matplotlib penceresi açılır.

### Örnek 2: "Python" Metni

```
Metin: "Python" (6 karakter = 48 bit = 24 DNA bazı)
DNA: CAACGCGGGCACCAACC
Tamamlayıcı: GGTGGCCCCGCGCGTTG
```

## Hata Yönetimi

### Boş Metin Girişi

```
⚠️  HATA: Geçersiz Giriş ⚠️
Sebep: Boş metin girildi! Lütfen en az bir karakter giriniz.
```

### Geçersiz Binary

```
ValueError: Binary string sadece 0 ve 1 karakterlerini içerebilir!
```

## Sık Sorulan Sorular

### S: Matplotlib penceresi açılmıyor, ne yapmalıyım?

**C:** Aşağıdakilerden birini deneyin:
1. Matplotlib'ı güncelleyin: `pip install --upgrade matplotlib`
2. Farklı bir backend belirtin: Windows'ta genellikle otomatik çalışır
3. Görselleştirmeyi kapatmadan önce tarayıcıyı kullanmayı deneyin

### S: Türkçe karakterler gösterilmiyor

**C:** Dosyaların başında `# -*- coding: utf-8 -*-` bulunmaktadır. Eğer sorun devam ederse:
1. Terminal kodlamasını kontrol edin
2. `chcp 65001` komutunu Windows'ta çalıştırın (UTF-8 için)

### S: Veri depolama için kullanabilir miyim?

**C:** Bu proje eğitim amaçlıdır. Gerçek veri depolama için:
1. Hata düzeltme kodları (ECC) ekleyin
2. Veri bütünlüğü denetimlerini (checksum) kullanın
3. Depolanmış DNA stabiliteleri araştırın

### S: DNA dizisinin uzunluğu nasıl hesaplanır?

**C:** Her metin karakteri 8 bitlik binary koda dönüşür, her 2 bit bir DNA bazına dönüşür:

```
Metin → Binary → DNA
1 karakter = 8 bit = 4 baz
2 karakter = 16 bit = 8 baz
N karakter = 8N bit = 4N baz
```

## Geliştiriciler İçin

### Yeni Bir Modül Ekleme

1. `modules/` klasöründe yeni dosya oluşturun
2. `modules/__init__.py`'ye import ekleyin
3. `main.py`'de kullanın

### Kod Standardları

- Python 3.7+ uyumlu
- Type hints kullanın
- Docstring'ler yazın (Google stili)
- Hata yönetimi ekleyin

### Test Yazma

```python
def test_my_function():
    """Test açıklaması"""
    assert function_result == expected_result
```

## Kütüphane Referansları

- [NumPy](https://numpy.org/) - Sayısal işlem
- [Matplotlib](https://matplotlib.org/) - Görselleştirme
- [Python DNA Terminology](https://en.wikipedia.org/wiki/DNA)

## Performans Ipuçları

- **Uzun Metinler:** 1000+ karakterlik metinler büyük DNA dizileri oluşturur
- **Görselleştirme:** Çok büyük diziler 3D gösterimde yavaş olabilir
- **Bellek Kullanımı:** Her karakter 8 bit → 4 DNA bazı gerektirir

## Lisans ve Telif Hakkı

Bu proje eğitim amaçlı geliştirilmiştir. Özgürce kullanabilir, değiştirebilir ve dağıtabilirsiniz.

## Destek ve Geri Bildirim

Sorun yaşarsanız:
1. Hata mesajını not edin
2. Testi (`test.py` veya `comprehensive_test.py`) çalıştırın
3. İlgili modülün dosyasını kontrol edin

## Güncellemeler ve Geliştirmeler

Potansiyel eklemeler:
- JSON/CSV dosya desteği
- Web arayüzü (Flask/Django)
- Farklı DNA eşleştirme şemaları
- Daha hızlı render için WebGL
- Yapay Zeka ile DNA analizi

---

**Yazım Tarihi:** 27 Aralık 2025  
**Sürüm:** 1.0  
**Python Sürümü:** 3.7+
