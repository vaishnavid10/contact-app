import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Contact App", page_icon="📖")
st.title("Contact App Using API")
st.write("click the button below to ftech the users data from API")


if st.button("Fetch Data"):
    responce = requests.get("https://jsonplaceholder.typicode.com/users")
    users = (responce.json())

    st.success("data fetch sucessfully")
    user_list = []
    
    for user in users:
        user_data ={
            "ID": user["id"],
            "Name": user["name"],
            "Username": user["username"],
            "Email": user["email"],
            "Phone": user["phone"],
            "City": user["address"]["city"],
            "Company":user["company"]
        }
        user_list.append(user_data)

    df = pd.DataFrame(user_list)
    st.subheader("user information")
    st.dataframe(df,use_container_width=True)