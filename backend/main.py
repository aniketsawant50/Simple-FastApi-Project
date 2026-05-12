from fastapi import FastAPI

#import basemodel from pydentic which is used for the data validation and setting
from pydantic import BaseModel 

#create fastAPI instance
app=FastAPI()


#create pydantic model which defines the structure of the data 
#we have to define the request body i.e. what json structure we expect

class UserRequest(BaseModel):
    name: str   #validation:name should be in string

#get API - return a simple message
#get is used to fetch the data

@app.get("/hello")
def hello():
    return{"message":"Hello form the FastAPI backend"}

#function executed when endpoint is called


#Post API - creates post endpoint
# post is used to send data to backend

@app.post("/greet")
def greet_user(user : UserRequest):
    username = user.name  #Accessing the name form the request body

    message = f"Hello,{username}! Welcome to the FastAPI backend!"
    #Logic: Creating a personalized message

    return {"response ": message}
