import joblib
from fastapi import FastAPI

model = joblib.load('Mental_Health_Model_pkl')

app=FastAPI()


@app.get('/')
def greet():
    return{'Welcome to Sheriyans AI School'}



def predict(data:dict):
    pass