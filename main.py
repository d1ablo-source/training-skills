from fastapi import FastAPI, HTTPException
from logging_config import logger


app = FastAPI()




@app.get("/")
def root():
    logger.info("Home page requested")
    return {"message": "Hello"}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id == 1:
        logger.info("User %s found", user_id)
        return {"name": "Alex"}  
    logger.warning("User %s not found", user_id)
    raise HTTPException(status_code=404, detail="User not found")


@app.get("/divide/{a}/{b}")
def divide(a: float, b: float) -> float:
    try:
        result = a / b
        logger.info("Successfully divided %s by %s", a, b)
        return result
    except ZeroDivisionError:
        logger.exception("Cannot divide %s by zero", a)
        raise HTTPException(status_code=400, detail="ZeroDivisionError")

