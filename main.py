from fastapi import FastAPI

app = FastAPI()

@app.get('/') # path operation decorator operation path
def home(): # path operation function
    return f"hello ji"

@app.get('/about')
def about():
    return {'data': {'info': 'okay ji'}}

@app.get('/about/{id}')
def fetch(id: int):
    return {'data': id}




# fastapi reads the code line by line