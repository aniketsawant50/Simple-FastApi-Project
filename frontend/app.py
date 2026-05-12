import streamlit as st
import requests  #importing requests library to make API calls

BACKEND_URL = "http://127.0.0.1:8000"  #URL of the FASTAPI backend


st.title("FastAPI and Streamlit Integration")
st.header("Welcome to the fastAPI and streamlit Integration Demo")

if st.button("Call GET API"):
    response = requests.get(f"{BACKEND_URL}/hello") #Make the GET request to the hello endpoint

    data = response.json() #Parsing the JSON response from the backend

    st.success(data["message"]) #Displing the success message form the backend

st.header("POST Request example")

name = st.text_input("Enter the name")

if st.button("Call POST API"):

    payload = {"name ": name}  #creating the payload for the POST Request

    #final JSON: 

    '''
    {
    "name": "Aniket"
    }'''
    
    response = requests.post(f"{BACKEND_URL}/greet",json =payload) #Making a POST request to the /greet endpoint

    data = response.json()  #parsing the JSON response from the backend

