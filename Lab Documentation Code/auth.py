# Authentication file to create user accounts and save passwords
import os
import streamlit as st
import uuid
import random
import string
import pandas as pd

st.title("Authenticate Identity")
if st.button('Admin', key='Admin'):
    def log_on():
        st.text_input('Password', key='pasw')
        if st.session_state.pasw == os.getenv("password"):
            st.text('Log in succesful')
        else:
            st.text('Password incorrect')

# Procedure id should be linked to the staff that logged in
def CreateAccount():
    print("Creating a new account...")
    print("Create a Username and password.")
    while True:
        UserNames= st.text_input("Username: ")
        Password= st.text_input("Password: ")
        ConfirmPass= st.text_input("Confirm Password: ")
        if Password != ConfirmPass:
            print("ERROR, Password does not match.")
        else:
            break
    global AccountInfo, StaffID
    AccountInfo={UserNames:Password}
    StaffID = random.choices(string.ascii_letters + string.digits)
    #StaffID = uuid.uuid4()
    
def LogIN():
    print("Logging in...")
    while True:
        LogUserName=st.text_input("Username: ")
        LogPassword=st.text_input("Password: ")
        for i in AccountInfo.keys():
            if LogUserName not in AccountInfo.keys():
                print("ERROR, Username not found.")
            else:
                pass
        for i in AccountInfo.values():
            if LogPassword not in AccountInfo.values():
                print("ERROR, Password incorrect.")
            else:
                print(f"Welcome, {LogUserName}, {StaffID} ")
        break               

# print(AccountInfo.keys())


CreateAccount()
LogIN()