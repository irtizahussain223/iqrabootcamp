# FastAPI Student Task

## Objective

Practice building a RESTful API with FastAPI, PostgreSQL, and clean code structure (services/selectors).

## Task Description

Create your own FastAPI app with a new resource (e.g., Book, User, Product, etc.) and implement full CRUD endpoints. Use the separation of concerns pattern (services/selectors) as shown in the demo.

### Requirements

1. **Model & Schema**
   - Define a new SQLAlchemy model and Pydantic schemas for your resource.
2. **CRUD Endpoints**
   - Implement create, read (single & list), update, and delete endpoints for your resource.
3. **Services & Selectors**
   - Use service and selector classes to handle business logic and queries.
4. **Database**
   - Use PostgreSQL (or SQLite for local testing).
5. **Testing**
   - (Optional) Add a test file for your endpoints using pytest and httpx.

### Example Ideas

- Book: title, author, published_year
- User: username, email, is_active
- Product: name, price, stock

## Submission

- Save your app as `student_main.py` in this folder.
- Make sure it runs with `uvicorn student_main:app --reload`.

## Tips

- Refer to the provided `main.py` and `test_main.py` for structure and examples.
- Focus on clean separation of concerns.
- Keep it simple and functional!
