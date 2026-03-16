# DNA Data Storage - Proje Dokumentasyonu

## Proje Açıklaması

Bu proje, herhangi bir metni DNA dizilimine (nükleotidlere) dönüştüren ve bunu 3 boyutlu bir DNA çift sarmalı (Double Helix) olarak görselleştiren bir komut satırı (CLI) uygulamasıdır.

## Proje Akışı

### 1. **Metin Girişi**
- Kullanıcı konsol aracılığıyla bir metin girir
- Boş veri girilirse hata yönetimi tarafından yakalanır

### 2. **Metin → Binary Dönüşümü**
- Girilen metin ASCII/UTF-8 formatından 8-bitlik binary koda çevrilir
- Örnek: "A" → "01000001"

### 3. **Binary → DNA Dönüşümü**
Binary kodun her 2 biti aşağıdaki eşleştirmeye göre nükleotide dönüştürülür:
```
00 → A (Adenin)     - Kırmızı
01 → C (Sitozin)    - Mavi
10 → G (Guanin)     - Yeşil
11 → T (Timin)      - Sarı
```

### 4. **Tamamlayıcı Dizisi Hesaplanması**
DNA çift sarmal yapısına uygun olarak tamamlayıcı diziler hesaplanır:
```
A ↔ T
C ↔ G
```

### 5. **3D Görselleştirme**
- Matplotlib kütüphanesi kullanılarak 3D scatter plot oluşturulur
- Her nükleotid kendi renginde bir nokta olarak görüntülenir
- Double helix sarmal yapısı temsil edilir

### 6. **Konsol Çıktısı**
- DNA dizisi string olarak yazdırılır
- Tamamlayıcı dizisi gösterilir
- İstatistikler sunulur

## Proje Yapısı

```
DNA Data Storage/
├── main.py                 # Ana uygulamayı çalıştıran dosya
├── test.py                # Birim testleri
├── requirements.txt       # Gerekli Python paketleri
├── README.md              # Bu dosya
└── modules/
    ├── __init__.py
    ├── text_processor.py   # Metin → Binary dönüşümü
    ├── dna_encoder.py      # Binary → DNA dönüşümü
    ├── visualizer.py       # 3D DNA sarmalı görselleştirme
    └── error_handler.py    # Hata yönetimi
```

## Dosya Açıklamaları

### `main.py`
Ana uygulama dosyası. Aşağıdaki adımları sırayla yürütür:
1. Kullanıcıdan metin girişini al
2. Metni binary'ye dönüştür
3. Binary'yi DNA'ya dönüştür
4. 3D görselleştirmeyi oluştur

### `modules/text_processor.py`
**TextProcessor** sınıfı:
- Metni binary koda dönüştürür
- Karakter ve bit sayısı işlemleri yapar

### `modules/dna_encoder.py`
**DNAEncoder** sınıfı:
- Binary kodu DNA nükleotidlerine dönüştürür
- Tamamlayıcı DNA dizisini hesaplar
- DNA dizisi istatistiklerini sağlar

### `modules/visualizer.py`
**DNAVisualizer** sınıfı:
- 3D DNA double helix görselleştirmesi oluşturur
- Matplotlib scatter plot kullanır
- Renkli gösterim sağlar
- Baz eşleşmelerini görsel çizgilerle gösterir

### `modules/error_handler.py`
**ErrorHandler** sınıfı:
- Giriş doğrulama
- Hata yönetimi
- Kullanıcı dostu hata mesajları

## Gerekli Kütüphaneler

```
numpy>=1.21.0
matplotlib>=3.4.0
```

## Kurulum ve Çalıştırma

### 1. **Gerekli Paketleri Yükle**
```bash
pip install -r requirements.txt
```

### 2. **Uygulamayı Çalıştır**
```bash
python main.py
```

### 3. **Testleri Çalıştır**
```bash
python test.py
```

## Kullanım Örneği

```
$ python main.py

============================================================
         DNA DATA STORAGE VISUALIZATION
============================================================

Metnizi girdiğiniz zaman, bunu DNA dizilimine dönüştüreceğim.
ve 3D görselleştirmesini göstereceğim.

Lütfen bir metin giriniz: DNA

[1/4] Metin işleniyor: 'DNA'
[✓] Binary kodu: 010001000100111001000001

[2/4] Binary kodu DNA dizilimine dönüştürülüyor...
[✓] İlk DNA Dizisi (5' -> 3'): CGTATAT
[✓] Tamamlayıcı Dizisi (3' -> 5'): TAGCATA

[3/4] Bilgiler:
    - Orijinal metin uzunluğu: 3 karakter
    - Binary kod uzunluğu: 24 bit
    - DNA dizisi uzunluğu: 12 baz

[4/4] 3D DNA sarmalı görselleştiriliyor...
[✓] Görselleştirme tamamlandı!

============================================================
Proses başarıyla tamamlandı!
============================================================
```

## Teknik Detaylar

### DNA Sarmalı Geometrisi
- **X, Y**: Dairesel sarmal koordinatları
- **Z**: Baz pozisyonları (yükseklik)
- **Sarmal Açısı**: 0 ile 4π arası (2 tam dönüş)
- **Yarıçap**: 2 birim

### Renkler
- **A (Adenin)**: Kırmızı (#FF0000)
- **C (Sitozin)**: Mavi (#0000FF)
- **G (Guanin)**: Yeşil (#00AA00)
- **T (Timin)**: Sarı (#FFFF00)

### Hata Yönetimi
Uygulama aşağıdaki durumları yönetir:
- Boş metin girişi
- Geçersiz karakter türleri
- Binary format hataları
- Genel sistem hataları

## Kod Özellikleri

### Modülerlik
- Her işlev ayrı bir modülde
- Kolay test edilebilirlik
- Yeniden kullanılabilir sınıflar

### Dokümantasyon
- Kapsamlı docstring'ler
- İnline yorumlar
- Type hints

### Hata Yönetimi
- Try-except bloklari
- Kullanıcı dostu mesajlar
- Açıklayıcı hata açıklamaları

## Örnek Çalışmalar

### Örnek 1: "Hi" metni
```
Metin: Hi
Binary: 0100100001101001
DNA: CATTGA
Tamamlayıcı: TCAACT
```

### Örnek 2: "ABC" metni
```
Metin: ABC
Binary: 010000010100001001000011
DNA: CAACAGAC
Tamamlayıcı: GTTGTCTG
```

## Gelecek İyileştirmeler

Potansiyel eklemeler:
- Dosyadan metin okuma
- DNA dizisini dosyaya kaydetme
- Farklı DNA eşleştirme şemaları
- Daha gelişmiş görselleştirme seçenekleri
- Web tabanlı arayüz

## Lisans

Bu proje eğitim amaçlı hazırlanmıştır.

## Yazar

DNA Data Storage Project - 2025
