import pandas as pd
import numpy as np
import streamlit as st

st.title('Welcome To streamLit : ')
name = st.text_input("Enter Your name : ")
st.write(f"Hello, {name}")

options = ["Machine Learning","Web Development","App development"]
choose = st.selectbox("choose Your favourite Domain : ",options)
st.write(f"You select : {choose}")

data = {
    "name" : ["Atanu","Aniket",'Subha',"Tanmoy"],
    "Age" : [20,19,40,50],
    "Location" : ["New York","Kolkata","Mumbai","Chennai"]
}

df = pd.DataFrame(data)
st.write(df)

upload_file = st.file_uploader('Choose Your csv file',type="csv")
if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.write(df)