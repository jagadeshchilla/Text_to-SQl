from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai
import sqlite3

## configure our google api key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## Function to load google gemini model and provide sql query as response

def get_gemini_response(question,prompt):
    model = genai.GenerativeModel(model_name="models/gemma-3-27b-it")
    response=model.generate_content(prompt + "\n\nUser question: " + question)
    return response.text

## function to retrieve query from the database
def read_sql_query(query,db):
    conn=sqlite3.connect(db)
    cursor=conn.cursor()
    cursor.execute(query)
    rows=cursor.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows

### define your prompt

prompt = """
you are an expert in converting english questions to sql query!
The SQL database has the name STUDENT and has the following columns such as NAME, CLASS,
SECTION, MARKS 

For example:
Example 1 - How many entries of records are present?
Example 2 - How many students are there in the class 'Data Science'?

The sql query should be in the following format:
SELECT * FROM STUDENT WHERE CLASS = 'Data Science'
Also make sure sql code must not have ``` in beginning and end of the code
"""


### create a streamlit app
st.set_page_config(page_title="Gemini SQL Query Generator", page_icon=":computer:", layout="wide")

st.title("Gemini SQL Query Generator")
question=st.text_input("Enter your question:",key="question")

submit=st.button("Submit")

if submit:
    response=get_gemini_response(question,prompt)
    print(response)
    data=read_sql_query(response,"students.db")
    st.subheader("SQL Query Results:")
    for row in data:
        st.write(row)
else:
    st.write("Please enter a question to generate SQL query")