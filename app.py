from flask import Flask, render_template, request, jsonify
from library import Library


app = Flask(__name__, template_folder='frontend')

library = Library()


#Kütüphaneyee kitap ekleme#
library.addBook("1984", "George Orwell", 1949, "Kurgu Yayınevi")
library.addBook("Suç ve Ceza", "Fyodor Dostoyevski", 1866, "Klasik Yayınları")
library.addBook("Beyaz Diş", "Jack London", 1906, "Macera Kitap")
library.addBook("Bozkurtlar", "Nihal Atsiz", 1946, "Tarih Yayınları")
library.addBook("Tutunamayanar", "Oguz Atay", "1970", "Edebiyat Kitap")
library.addBook("İcimizdeki Seytan", "Sebahattin Ali", "1940", "Modern Kitap")

#flask için gereklilikler#
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/books', methods=['GET'])
def get_books():
    books = library.listBooks()


    books_data = [book.toDict() for book in books]

    return jsonify({
        'success': True,
        'books': books_data,
        'count': len(books_data)
    })


@app.route('/api/books/add', methods=['POST'])
def add_book():
    data = request.get_json()

    name = data.get('name', '').strip()
    author = data.get('author', '').strip()
    year = data.get('year', '')
    publisher = data.get('publisher', '').strip()



    if not name or not author or not year or not publisher:
        return jsonify({
            'success': False,
            'message': 'Tüm alanları doldurunuz!'
        }), 400

    try:

        int_year = int(year)
        if int_year < 1000 or int_year > 2025: # 1000-2025 yılları arası kabulümüz#
            raise ValueError("Geçersiz yıl")
    except ValueError:
        return jsonify({
            'success': False,
            'message': 'Geçerli bir yıl giriniz!'
        }), 400



    if library.addBook(name, author, year, publisher): #Library kütüphanesinde tanımladığımız fonk. burada kullanıyorum#
        return jsonify({
            'success': True,
            'message': f'"{name}" başarıyla eklendi!'
        })
    else:

        return jsonify({
            'success': False,
            'message': 'Kitap eklenirken bilinmeyen bir hata oluştu!'
        }), 500


@app.route('/api/books/remove', methods=['DELETE'])
def remove_book():
    data = request.get_json()
    name = data.get('name', '').strip()

    if not name:
        return jsonify({
            'success': False,
            'message': 'Kitap adı gereklidir!'
        }), 400

    if library.removeBook(name):
        return jsonify({
            'success': True,
            'message': f'"{name}" başarıyla silindi!'
        })
    else:
        return jsonify({
            'success': False,
            'message': f'"{name}" bulunamadı!'
        }), 404


@app.route('/api/books/search/name', methods=['GET'])
def search_by_name():
    name = request.args.get('q', '').strip()

    if not name:
        return jsonify({
            'success': False,
            'message': 'Arama terimi gereklidir!'
        }), 400

    results = library.searchByBookName(name)

    books_data = [book.toDict() for book in results]

    return jsonify({
        'success': True,
        'books': books_data,
        'count': len(books_data),
        'search_term': name
    })


@app.route('/api/books/search/author', methods=['GET'])
def search_by_author():
    author = request.args.get('q', '').strip()

    if not author:
        return jsonify({
            'success': False,
            'message': 'Yazar adı gereklidir!'
        }), 400

    results = library.searchByAuthorName(author)

    books_data = [book.toDict() for book in results]

    return jsonify({
        'success': True,
        'books': books_data,
        'count': len(books_data),
        'search_term': author
    })


@app.route('/api/stats', methods=['GET'])
def get_stats():
    books = library.listBooks()


    authors = {}
    publishers = {}
    for book in books:
        authors[book.author] = authors.get(book.author, 0) + 1
        publishers[book.publisher] = publishers.get(book.publisher, 0) + 1

    return jsonify({
        'success': True,
        'total_books': len(books),
        'total_authors': len(authors),
        'total_publishers': len(publishers),
        'authors': authors,
        'publishers': publishers
    })


if __name__ == '__main__':
    print("\n" + "=" * 40)
    print("KÜTÜPHANE YÖNETİM SİSTEMİ - WEB ARAYÜZÜ".center(40))
    print("=" * 40)
    print("\n🌐 Web arayüzü: http://localhost:5000")
    print("\n" + "=" * 40 + "\n")


    app.run(debug=True, host='0.0.0.0', port=5000)