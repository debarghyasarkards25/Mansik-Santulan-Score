import joblib
from fastapi import FastAPI

model = joblib.load('Mental_Health_Model_pkl')

app=FastAPI()



#a first pydantic model
class StudentData(BaseModel):
    ['Age',
 'Gender',
 'Country',
 'Academic_Level',
 'Most_Used_Platform',
 'Purpose_Of_Use',
 'Avg_Daily_Usage_Hours',
 'Daily_Unlocks',
 'Study_Hours',
 'Physical_Activity_Hours',
 'Sleep_Hours_Per_Night',
 'Stress_Level',
 'Mental_Health_Score',
 'Grouped_country']


@app.get('/')
def greet():
    return{'Welcome to Sheriyans AI School'}


@app.post('/predict')
def predict(data:dict):
    pass