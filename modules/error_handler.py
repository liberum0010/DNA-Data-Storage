# -*- coding: utf-8 -*-
"""
Hata Yönetimi Modülü
Uygulamadaki hataları yönetmek ve kullanıcıya uygun mesajlar göstermek
"""

import sys


class ErrorHandler:
    """
    Hata yönetimini merkezi olarak yapan sınıf
    """
    
    @staticmethod
    def handle_value_error(message: str):
        """
        ValueError durumlarını işle ve kullanıcıya mesaj göster
        
        Args:
            message (str): Hata mesajı
        """
        print("\n" + "⚠️  HATA: Geçersiz Giriş ⚠️")
        print("-" * 60)
        print(f"Sebep: {message}")
        print("-" * 60)
        print("\nLütfen aşağıdaki kurallara uyunuz:")
        print("  1. Boş metin girişi yapmayınız")
        print("  2. Geçerli UTF-8 karakterler kullanınız")
        print("  3. En az 1 karakter giriniz\n")
    
    @staticmethod
    def handle_general_error(message: str):
        """
        Genel hataları işle ve kullanıcıya mesaj göster
        
        Args:
            message (str): Hata mesajı
        """
        print("\n" + "❌ HATA: Beklenmeyen bir sorun oluştu ❌")
        print("-" * 60)
        print(f"Ayrıntılar: {message}")
        print("-" * 60)
        print("\nProgram kapatılıyor...\n")
    
    @staticmethod
    def handle_input_error():
        """
        Girdi hatasını işle
        """
        print("\n❌ HATA: Geçersiz giriş!")
        print("Lütfen tekrar deneyin.\n")
    
    @staticmethod
    def validate_text_input(text: str) -> bool:
        """
        Metin girdisini doğrula
        
        Args:
            text (str): Doğrulanacak metin
        
        Returns:
            bool: Girdi geçerliyse True
        """
        if not isinstance(text, str):
            ErrorHandler.handle_value_error("Girdi bir string olmalıdır!")
            return False
        
        if len(text.strip()) == 0:
            ErrorHandler.handle_value_error("Boş metin girildi!")
            return False
        
        return True
