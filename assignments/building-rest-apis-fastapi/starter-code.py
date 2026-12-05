from fastapi import FastAPI


app = FastAPI(title="Library API")


# TODO: Import Pydantic and define the Book model.


# TODO: Create an in-memory list of sample books.
books = []


@app.get("/books")
def get_books():
    # TODO: Return all books.
    pass
