from database import get_db
db=get_db()
books=db["books"]
def add_book():
    title=input("Title: ")
    author=input("Author: ")
    genre=input("Genre: ")
    year=int(input("Year: "))
    available=input("Avaliable (yes/no)? ").lower()=='yes'
    books.insert_one({
        "title":title,
        "author":author,
        "genre":genre,
        "year":year,
        "available":available
    })
    print("Book added")
def view_books():
    for book in books.find():
        print(book)
def search_books():
    title=input("Title: ")
    author=input("Author: ")
    genre=input("Genre: ")
    year=int(input("Year: "))
    available=input("Avaliable (yes/no)? ").lower()=='yes'
    print("searched")
def delete_books():
    title=input("Title: ")
    books.delete_one({"title":title})
    print("Book deleted")
def update_books():
    title=input("Title: ")
    author=input("Author: ")
    genre=input("Genre: ")
    year=int(input("Year: "))
    available=input("Avaliable (yes/no)? ").lower()=='yes'
    books.update_one({"title":title},{"$set":{"author":author,"genre":genre,"year":year}})
    print("Book updated")
add_book()

