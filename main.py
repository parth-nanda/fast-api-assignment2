from fastapi import FastAPI,HTTPException
app=FastAPI()

books = [
    {"id": 1, "title": "The Guide", "author": "R K Narayan", "genre": "Fiction", "language": "English", "available": True},
    {"id": 2, "title": "Wings of Fire", "author": "APJ Abdul Kalam", "genre": "Biography", "language": "English", "available": True},
    {"id": 3, "title": "Python Basics", "author": "Code Team", "genre": "Technology", "language": "English", "available": False},
    {"id": 4, "title": "Telugu Stories", "author": "Local Author", "genre": "Fiction", "language": "Telugu", "available": True},
    {"id": 5, "title": "Indian History", "author": "History Team", "genre": "History", "language": "English", "available": False},
    {"id": 6, "title": "Science Facts", "author": "Science Team", "genre": "Science", "language": "Hindi", "available": True}
]

@app.get('/')
def greet():
    return{
        "message": "Library API is running"
        }

@app.get('/books')
def get_all_books(genre: str | None = None):
    if genre:
        filtered_books=list(filter(lambda book :book["genre"].lower()== genre.lower(),books))
        return filtered_books
    return books

@app.get('/books/{book_id}')
def get_book_by_id(book_id : int):
    for book in books:
        if book["id"]==book_id:
            return book
    raise HTTPException(status_code=404,detail="Book not found")

@app.get('/books-by-language')
def get_books_by_language(language : str):
    if language:
        filtered_books_language=list(filter(lambda book : book["language"].lower()==language.lower(),books))
        return filtered_books_language