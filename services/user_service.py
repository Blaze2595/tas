import database.user_dbservice as userdb
from models.user import userRequestData

def get_users():
    return userdb.get_users()

def check_tas_user(username : str):
    return userdb.get_users_by_username(username) != None

def add_new_user(user : userRequestData):
    try:
        userdb.add_new_user(user)
        return 'New user added successfully'
    except Exception:
        raise