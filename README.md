## Execution Flow

# Get Request flow
1. User clicks the button
2. streamlit sends GET button
3. FastAPI receives the request
4. hello() function return JSON
5. Backend returns JSON
6. Streamlit desplays message

# Post Reqest flow
1. user enters name and slicks button
2. Streamlit will create JSON payload
3. The post request is send to backend
4. FASTAPI will validate JSON
5. greet_user() will be executed
6. JSON response is returned
7. Streamlit will display the result


