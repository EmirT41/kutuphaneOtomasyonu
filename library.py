class Book:


    def __init__(self, name, author, year, publisher):
        self.name = name
        self.author = author
        self.year = year
        self.publisher = publisher

    def __str__(self):
        return f"Kitap Adi: {self.name} | Yazar Adi: {self.author} | Basim Yili: {self.year} | Yayınevi: {self.publisher}"

    def toDict(self):  # verilerimizi sözlük biçiminde tuttmak için #

        return {
            'name': self.name,
            'author': self.author,
            'year': self.year,
            'publisher': self.publisher
        }


class Library:

    def __init__(self):

        self.books = []


    def addBook(self, name, author, year, publisher): #Kitap ekleme fonksiyonu#

        try:

            newBook = Book(name, author, int(year), publisher)
            self.books.append(newBook)
            return True
        except Exception as e:
            print(f"Hata: {e}")
            return False

    def removeBook(self, name): #Kitap kaldırma fonksiyonu#

        for book in self.books:
            if book.name.lower() == name.lower():
                self.books.remove(book)
                return True
        return False

    def searchByBookName(self, name): #Kitap adına göre arama #

        results = []
        search_term = name.lower()

        for book in self.books:
            if search_term in book.name.lower():
                results.append(book)

        return results

    def searchByAuthorName(self, author): #Yazar adına göre arama #

        results = []
        search_term = author.lower()

        for book in self.books:
            if search_term in book.author.lower():
                results.append(book)

        return results

    def listBooks(self): #Kitapları listeleme#

        return self.books

    def getCount(self):

        return len(self.books)


def consolMenu():
    library = Library()

    #Ben ek olarak yayınevlerini de koydum #
    library.addBook("1984", "George Orwell", 1949, "Kurgu Yayınevi")
    library.addBook("Suç ve Ceza", "Fyodor Dostoyevski", 1866, "Klasik Yayınları")
    library.addBook("Beyaz Diş", "Jack London", 1906, "Macera Kitap")
    library.addBook("Bozkurtlar", "Nihal Atsiz", 1946, "Tarih Yayınları")
    library.addBook("Tutunamayanar", "Oguz Atay", "1970", "Edebiyat Kitap")
    library.addBook("İcimizdeki Seytan", "Sebahattin Ali", "1940", "Modern Kitap")

    while True: # Konsol menümüz için #
        print("\n" + "=" * 40)
        print("KÜTÜPHANEMİZE HOŞGELDİNİZ".center(40))
        print("=" * 40)
        print("\n1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. Kitap Ara (Kitap İsmine Göre)")
        print("4. Kitap Ara (Yazar Adına Göre)")
        print("5. Tüm Kitapları Listele")
        print("6. Çıkış")
        print("-" * 40)

        choice = input("\n Seçiminiz -> (1-6): ")

        if choice == "1":
            print("\n--- YENİ KİTAP EKLE ---")
            name = input("Kitap Adı: ")
            author = input("Yazar Adı: ")
            year = input("Yayın Yılı: ")
            publisher = input("Yayınevi: ")


            if library.addBook(name, author, year, publisher):
                print(f"✓ '{name}' başarıyla eklendi!")
            else:
                print("✗ Kitap eklenirken hata oluştu!")

        elif choice == "2":
            print("\n--- KİTAP SİL ---")
            name = input("Silinecek Kitap Adı: ")

            if library.removeBook(name):
                print(f"✓ '{name}' başarıyla silindi!")
            else:
                print(f"✗ '{name}' bulunamadı!")

        elif choice == "3":
            print("\n--- İSME GÖRE ARA ---")
            name = input("Aranacak Kitap Adı: ")
            results = library.searchByBookName(name)

            if results:
                print(f"\n{len(results)} kitap bulundu:")
                for book in results:
                    print(f"  • {book}")
            else:
                print("✗ Kitap bulunamadı!")

        elif choice == "4":
            print("\n--- YAZARA GÖRE ARA ---")
            author = input("Aranacak Yazar Adı: ")
            results = library.searchByAuthorName(author)

            if results:
                print(f"\n{len(results)} kitap bulundu:")
                for book in results:
                    print(f"  • {book}")
            else:
                print("✗ Bu yazara ait kitap bulunamadı!")

        elif choice == "5":
            print("\n--- TÜM KİTAPLAR ---")
            books = library.listBooks()

            if books:
                print(f"\nKütüphanede {len(books)} kitap var:\n")
                for i, book in enumerate(books, 1):
                    print(f"{i}. {book}")
            else:
                print("Kütüphane boş!")

        elif choice == "6":
            print("\n" + "=" * 40)
            print("Kütüphanemizi kullandığınız için teşekkürler!".center(50))
            print("=" * 40 + "\n")
            break

        else:
            print(" Geçersiz! Lütfen 1-6 arası bir sayı girin.")


if __name__ == "__main__":
    consolMenu()
