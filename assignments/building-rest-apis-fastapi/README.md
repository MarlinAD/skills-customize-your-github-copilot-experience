# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build and test a small REST API for managing a collection of library books using FastAPI, Pydantic, and HTTP methods.

## 📝 Tasks

### 🛠️ Set Up the API and Book Model

#### Description
Create a FastAPI application and define a Pydantic model that represents a book.

#### Requirements
Completed program should:

- Define a `Book` model with `id`, `title`, `author`, and `year` fields.
- Use a positive integer for `id` and a year between `1450` and `2100`.
- Start with a small in-memory list of sample books.
- Create a FastAPI app named `app`.
- Save the starter code as `main.py`.
- Install dependencies with `pip install -r requirements.txt`.
- Run with `uvicorn main:app --reload`.

### 🛠️ Create GET Endpoints

#### Description
Add endpoints that retrieve all books and one book by ID.

#### Requirements
Completed program should:

- Return all books from `GET /books`.
- Return one book from `GET /books/{book_id}`.
- Return HTTP status `404` with a clear JSON detail message when a book ID does not exist.
- Example response for a valid request:
  ```json
  {
    "id": 1,
    "title": "The Pragmatic Programmer",
    "author": "David Thomas and Andrew Hunt",
    "year": 1999
  }
  ```

### 🛠️ Add and Update Books

#### Description
Implement create and update operations for the in-memory book collection.

#### Requirements
Completed program should:

- Accept a new `Book` on `POST /books` and add it to the list.
- Return HTTP status `201` for successful creates.
- Replace the book matching `book_id` on `PUT /books/{book_id}`.
- Use HTTP status `404` when updating an ID that does not exist.
- Prevent duplicate IDs by returning HTTP status `409` when a create or update would reuse an existing ID.

### 🛠️ Delete Books and Test the API

#### Description
Finish the CRUD API with a delete endpoint and verify all operations using the interactive documentation or a test client.

#### Requirements
Completed program should:

- Remove a matching book from `DELETE /books/{book_id}`.
- Return the deleted book and HTTP status `200` on success.
- Return HTTP status `404` when deleting a missing book.
- Test at least one successful and one unsuccessful request for each HTTP method used.
- Verify that invalid Pydantic input, such as a negative ID or an invalid year, is rejected automatically.
