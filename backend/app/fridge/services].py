from schemas.user import UserCreate

# Services are plain Python functions or classes where the actual work happens. They don't know anything about HTTP, URLs, or status codes—they just take Python data, apply your business rules (like hashing a password, calculating a discount, or checking permissions), and talk to the database.

    # Business logic: hash the password, check if email exists, save to DB
    hashed_pw = f"hashed_{user_data.password}"

    # Simulate saving to a database and returning the created record
    new_user = {
        "id": 1,
        "username": user_data.username,
        "email": user_data.email,
        "hashed_password": hashed_pw
    }
    return new_user