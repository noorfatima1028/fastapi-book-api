from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee"},
    {"id": 3, "title": "1984", "author": "George Orwell"},
    {"id": 4, "title": "Pride and Prejudice", "author": "Jane Austen"},
    {"id": 5, "title": "The Catcher in the Rye", "author": "J.D. Salinger"},
    {"id": 6, "title": "The Hobbit", "author": "J.R.R. Tolkien"},
]

@app.get("/books")
async def get_all_books():
    return books

@app.post("/books")
async def create_book() -> dict:
    pass

@app.get("/books/{book_id}")
async def get_book(book_id: int) -> dict:
    for book in books:
        if book["id"] == book_id:
            return book

@app.put("/books/{book_id}")
async def update_book(book_id: int) -> dict:
    pass

@app.delete("/books/{book_id}")
async def delete_book(book_id: int) -> dict:
    pass






