# -*- coding: utf-8 -*-
"""
Metin İşleme Modülü
Metni ASCII/UTF-8 formatından ikili koda dönüştüren sınıf
"""


class TextProcessor:
    """
    Metin verilerini binary koda dönüştüren sınıf
    
    Attributes:
        text (str): Dönüştürülecek metin
    """
    
    def __init__(self, text: str):
        """
        TextProcessor sınıfını başlat
        
        Args:
            text (str): Dönüştürülecek metin
        
        Raises:
            TypeError: Metin string değilse
            ValueError: Metin boş ise
        """
        if not isinstance(text, str):
            raise TypeError("Girdi bir string olmalıdır!")
        if len(text) == 0:
            raise ValueError("Metin bos olamaz!")
        self.text = text
    
    def to_binary(self) -> str:
        """
        Metni binary koda dönüştür
        
        Returns:
            str: 8-bitlik binary string dizisi
        
        Example:
            >>> processor = TextProcessor("A")
            >>> processor.to_binary()
            '01000001'
        """
        binary_string = ""
        
        for char in self.text:
            # Her karakterin ASCII değerini al ve binary'ye dönüştür
            ascii_value = ord(char)
            binary_value = format(ascii_value, '08b')  # 8-bit binary
            binary_string += binary_value
        
        return binary_string
    
    def get_char_count(self) -> int:
        """
        Metin karakterlerinin sayısını döndür
        
        Returns:
            int: Karakter sayısı
        """
        return len(self.text)
    
    def get_bit_count(self) -> int:
        """
        Binary kodunun bit sayısını döndür
        
        Returns:
            int: Bit sayısı
        """
        return self.get_char_count() * 8
