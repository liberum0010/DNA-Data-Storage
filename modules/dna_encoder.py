# -*- coding: utf-8 -*-
"""
DNA Kodlama Modülü
Binary kodu DNA nükleotidlerine dönüştüren sınıf
"""


class DNAEncoder:
    """
    Binary kodu DNA dizilimine dönüştüren sınıf
    
    DNA Eşleştirme:
        00 -> A (Adenin)
        01 -> C (Sitozin)
        10 -> G (Guanin)
        11 -> T (Timin)
    
    Tamamlayıcı Eşleştirme:
        A <-> T
        C <-> G
    
    Attributes:
        binary_string (str): Dönüştürülecek binary kodu
        dna_strand (str): Oluşturulan DNA dizisi
    """
    
    # Binary kod - Nükleotid eşleştirmesi
    BINARY_TO_DNA = {
        '00': 'A',  # Adenin
        '01': 'C',  # Sitozin
        '10': 'G',  # Guanin
        '11': 'T'   # Timin
    }
    
    # Tamamlayıcı dizisi eşleştirmesi
    COMPLEMENT = {
        'A': 'T',
        'T': 'A',
        'C': 'G',
        'G': 'C'
    }
    
    def __init__(self, binary_string: str):
        """
        DNAEncoder sınıfını başlat
        
        Args:
            binary_string (str): Binary kodu
        
        Raises:
            ValueError: Binary string sadece 0 ve 1 içermelidir
            ValueError: Binary string uzunluğu çift sayı olmalıdır
        """
        if not isinstance(binary_string, str):
            raise TypeError("Binary string bir string olmalıdır!")
        
        # Sadece 0 ve 1 karakterleri kontrolü
        if not all(bit in '01' for bit in binary_string):
            raise ValueError("Binary string sadece 0 ve 1 karakterlerini içerebilir!")
        
        # Çift uzunluk kontrolü (2'li gruplar halinde dönüştüreceğimiz için)
        if len(binary_string) % 2 != 0:
            # Eğer tek sayıysa başına 0 ekle
            binary_string = '0' + binary_string
        
        self.binary_string = binary_string
        self.dna_strand = self._encode()
    
    def _encode(self) -> str:
        """
        Binary stringi DNA dizisine dönüştür
        
        Returns:
            str: DNA dizisi
        """
        dna = ""
        
        # Binary stringi 2'li gruplar halinde işle
        for i in range(0, len(self.binary_string), 2):
            two_bits = self.binary_string[i:i+2]
            dna += self.BINARY_TO_DNA[two_bits]
        
        return dna
    
    def encode_to_dna(self) -> str:
        """
        Kodlanmış DNA dizisini döndür
        
        Returns:
            str: DNA dizisi
        """
        return self.dna_strand
    
    def get_complementary_strand(self) -> str:
        """
        DNA dizisinin tamamlayıcı ipliğini hesapla
        
        Returns:
            str: Tamamlayıcı DNA dizisi (ters yönde)
        """
        complement = ""
        
        # Her nükleotidin tamamlayıcısını al
        for nucleotide in self.dna_strand:
            complement += self.COMPLEMENT[nucleotide]
        
        # Tamamlayıcı dizisi ters yönde (3' -> 5')
        return complement[::-1]
    
    def get_strand_info(self) -> dict:
        """
        DNA dizisi hakkında bilgi döndür
        
        Returns:
            dict: DNA dizisi bilgileri
        """
        dna = self.dna_strand
        complement = self.get_complementary_strand()
        
        return {
            'primary_strand': dna,
            'complementary_strand': complement,
            'length': len(dna),
            'nucleotide_count': {
                'A': dna.count('A'),
                'T': dna.count('T'),
                'C': dna.count('C'),
                'G': dna.count('G')
            }
        }
