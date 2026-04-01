import streamlit as st

st.title('This is a text Input : ')
name = st.text_input("Enter Your name :")

age = st.slider("Enter Your age : ",0,100,20)
st.write("your age is : ",age)

options = ["java","Python","C++"]
choose = st.selectbox("Choose your favourite langage : ",options)
st.write(f"You selected {choose}")

if name : 
    st.write(f"Hello, {name}")