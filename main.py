from fastapi import FastAPI
from controllers import user_controller

app = FastAPI(
    title="TAS",
    description="Travel Application",
    version="1.0.0")

app.include_router(user_controller.router)

@app.get("/")
def home():
    return {"message":"App is working"}