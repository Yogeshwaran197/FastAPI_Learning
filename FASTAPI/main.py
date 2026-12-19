from fastapi import FastAPI


app = FastAPI()

@app.get("/hello")
def greet():
    return {
        "hello yogesh, welcome to our website"
    }