# Processes to automate documentation
# Freezing Protocols
#from  MART-Research\Lab_Counter\MorphologyCount.py import *
import os
import streamlit as st
import pandas as pd 
# run 
# streamlit run doc.py
#Packages 
import uuid
import random
import string

st.title("Welcome Lab Rats")

st.write(pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
}))

st.chat_input('Name: ')

field_num = st.number_input("Number of fields", key="field_num")

st.container()
    
st.text_input("input", key='inp')

st.session_state.inp

# Oocyte/Embryo feezing procedure documentation 
def freeze():
    pat_id=[]
    date=[]
    EmbGrade=[]
    Media=[]
    Tag=[]
    Contain=[]
    Tank={'A':[], 'B':[], 'C':[], 'D':[]}
    UniqueID=[]
    



# Sperm preperation procedure documentation

# SFA procedure documentation
def SpeCon():
    count = int(input())
    n_rows = int(input())
    concentration = count / n_rows 
    rapid = int(input())
    slow = int(input())
    no_prog = int(input())
    immot = int(input())
    mot_count = int(input())
    motility = rapid / mot_count 
    #tzi = (head+neck+tail+cytoplasm) / count



# Oocyte retrival procedure documentation
def opu():
    d=input()

# Oocyte insemination procedure documentation

# Embryo culture procedure documentation

# Embryo Micromanipulation procedure documentation

# Embryo biopsy procedure documentation

# Embryo Transfer procedure documentation

# Sperm Cryopresevation procedure documentation

# Laboratory Equipment procedure documentation

# Laboratory Routines procedure documentation

# Reproting Proces procedure documentation


# Create Custom form
#def custom():
 #   new = input('Create Form (Y/N)')
  #  if new == 'Y':
   #     field = input('Field Name: ')
    #    if field == True:
     #       (f'{field}_Name') = []
      #  new
    #elif new == 'N':
     #   pass

#loop to generate new streamlit input(fields) and then save session_sate
global dt
dt = ['INT(Number)', 'Text', 'Time', 'Date']



if st.button('Create Doc', key='cre_doc'):
    def doc_cre():
        n_fields= st.number_input('Number of fields',step=1, format="%d")
        for x in range(n_fields): 
            d_val = st.selectbox("Field data type", dt)
            if d_val == "INT(Number)":
                st.number_input('Enter Value')
            elif d_val == "Time":
                st.time_input('Enter Value')
            elif d_val == "Date":
                st.date_input('Enter Value')
            elif d_val == "Text":
                st.text_input('Enter Value')

# OS temporary files 
#os.tempfile()