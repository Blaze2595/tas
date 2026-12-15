from pydantic import BaseModel

class userRequestData(BaseModel):
    username : str
    email : str
    phone : str
    password : str