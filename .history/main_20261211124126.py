import joblib
from fastapi import FastAPI

model = joblib.load('Mental_Health_Model_pkl')

app=FastAPI()



#a first pydantic model
class StudentData(BaseModel):
   


@app.get('/')
def greet():
    return{'Welcome to Sheriyans AI School'}



@app.post('/predict')
def predict(data:dict):
    pass