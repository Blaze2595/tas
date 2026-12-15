from database.db_models.generated_models import Users
from database.connection import SessionLocal
from sqlalchemy import func
from models.user import userRequestData

db = SessionLocal()

def get_users():
    return db.query(Users).all()

def get_users_by_username(username : str):
    return db.query(Users).filter(func.lower(Users.username) == username.lower()).first()

def add_new_user(_user :userRequestData):
    try:
        new_user = Users(
            username = _user.username,
            email = _user.email,
            phone = _user.phone,
            password = _user.password
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception:
        db.rollback()
        raise

'''
def get_user_by_id(db, user_id):

    return db.query(Users).filter(
        Users.id == user_id
    ).first()

def update_user(db, user_id, user_data):

    user = db.query(Users).filter(
        Users.id == user_id
    ).first()

    if not user:
        return None

    user.name = user_data["name"]
    user.email = user_data["email"]
    user.age = user_data["age"]

    db.commit()
    db.refresh(user)

    return user

def delete_user(db, user_id):

    user = db.query(Users).filter(
        Users.id == user_id
    ).first()

    if not user:
        return False

    db.delete(user)
    db.commit()

    return True

using try-catch
try:

    user_data = {
        "name": "John",
        "email": "john@gmail.com",
        "age": 25
    }

    result = create_user(db, user_data)

    print("User created:", result.id)

except Exception:
    db.rollback()
    raise
    
def create_user(db, user_data):

    new_user = Users(
        name=user_data["name"],
        email=user_data["email"],
        age=user_data["age"]
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user
'''