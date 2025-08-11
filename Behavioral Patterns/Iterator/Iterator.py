from collections.abc import Iterator
from collections.abc import Iterable

#Iterator
class BookIterator(Iterator):
    def __init__(self, books):
        self._books = books
        self._index = 0

    def __next__(self):
        if self._index < len(self._books):
            book = self._books[self._index]
            self._index += 1
            return book
        raise StopIteration

class BookCollection(Iterable):
    def __init__(self):
        self._books = []

    def add_book(self, book):
        self._books.append(book)

    def __iter__(self):
        return BookIterator(self._books)

if __name__ == "__main__":
    collection = BookCollection()
    collection.add_book("Война и мир")
    collection.add_book("Преступление и наказание")
    collection.add_book("Мастер и Маргарита")

    for book in collection:
        print(book)