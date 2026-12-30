from fastapi import FastAPI

app=FastAPI()

@app.get('/')
def home():
    return {
        'status':'ok',
        'message':'hello!! this one is different!!!'
    }