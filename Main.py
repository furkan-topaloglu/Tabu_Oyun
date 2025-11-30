import random
import time

kelimeler = [
    {"kelime": "Bilgisayar", "yasak": ["Klavye", "Fare", "Ekran", "Donanım", "Teknoloji"]},
    {"kelime": "Futbol", "yasak": ["Top", "Gol", "Takım", "Maç", "Stad"]},
    {"kelime": "Python", "yasak": ["Kod", "Programlama", "Dil", "VSCode", "Fonksiyon"]},
    {"kelime": "Telefon", "yasak": ["Arama", "Mesaj", "Mobil", "Android", "iPhone"]},
    {"kelime": "Okul", "yasak": ["Öğretmen", "Ders", "Sınıf", "Ödev", "Öğrenci"]},
]

def oyun_basla():
    print("\n🎮 TABU OYUNUNA HOŞ GELDİN! 🎮")
    print("Yasaklı kelimeleri kullanmadan kelimeyi anlatmaya çalış!")
    print("3 saniye sonra kelimen geliyor...\n")

    time.sleep(3)

    secilen = random.choice(kelimeler)
    kelime = secilen["kelime"]
    yasaklar = secilen["yasak"]

    print("🔥 Anlatman gereken kelime:", kelime)
    print("🚫 Yasaklı kelimeler:", ", ".join(yasaklar))
    print("\nTahmin geldiğinde ENTER'a bas.")

    input("\nHazırsan başla! 😊")

    tahmin = input("\nOyuncunun tahmini ne? → ")

    if tahmin.lower() == kelime.lower():
        print("\n🎉 Doğru bildiniz! Tebrikler!")
    else:
        print(f"\n❌ Yanlış! Doğru cevap: {kelime}")

    print("\nOyun bitti. Tekrar oynamak ister misin?")
    tekrar = input("(e/h): ")

    if tekrar.lower() == "e":
        oyun_basla()
    else:
        print("\n👍 Görüşmek üzere!")


if __name__ == "__main__":
    oyun_basla()
