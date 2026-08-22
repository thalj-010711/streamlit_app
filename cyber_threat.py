import streamlit as st
import pandas as pd
import re

st.title("Cyber Threat Management System")
st.write("Cyber Threat Incident Registration System")

if "records" not in st.session_state:
    st.session_state.records=[]

def validate_incident_id(value):
    return bool(re.match(r"^CTM[0-9]{3}$",value))

def validate_name(value):
    return bool(re.match(r"^[A-Za-z ]+$",value))

def validate_email(value):
    return bool(re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",value))

def validate_phone(value):
    return bool(re.match(r"^[6-9][0-9]{9}$",value))

def validate_description(value):
    return bool(re.match(r"^[A-Za-z0-9 .,!?'-]{10,}$",value))

with st.form("registration_form"):
    st.subheader("Cyber Threat Incident Registration")

    incident_id=st.text_input("Incident ID")
    name=st.text_input("Reporter Name")
    email=st.text_input("Email")
    phone=st.text_input("Phone Number")
    threat_type=st.selectbox("Threat Type",["Phishing","Malware","Ransomware","DDoS Attack","Data Breach","Unauthorized Access"])
    severity=st.radio("Severity Level",["Low","Medium","High","Critical"])
    incident_date=st.date_input("Incident Date")
    affected_systems=st.multiselect("Affected Systems",["Email","Database","Web Server","Network","Employee System","Cloud Storage"])
    description=st.text_area("Incident Description")
    confirmation=st.checkbox("I confirm that the information provided is correct.")

    register=st.form_submit_button("Register")

    if register:
        if incident_id=="" or name=="" or email=="" or phone=="" or description=="" or len(affected_systems)==0:
            st.warning("Please fill in all required fields.")
        elif not validate_incident_id(incident_id):
            st.error("Invalid Incident ID. Use format CTM001.")
        elif not validate_name(name):
            st.error("Invalid reporter name. Use alphabets and spaces only.")
        elif not validate_email(email):
            st.error("Please enter a valid email address.")
        elif not validate_phone(phone):
            st.error("Please enter a valid 10-digit phone number.")
        elif not validate_description(description):
            st.error("Description must contain at least 10 valid characters.")
        elif not confirmation:
            st.error("Please confirm the information before registering.")
        else:
            record={
                "Incident ID":incident_id,
                "Reporter Name":name,
                "Email":email,
                "Phone":phone,
                "Threat Type":threat_type,
                "Severity":severity,
                "Incident Date":incident_date,
                "Affected Systems":", ".join(affected_systems),
                "Description":description
            }

            st.session_state.records.append(record)

            st.success("Registration completed successfully!")

if st.session_state.records:
    st.subheader("Registered Cyber Threat Records")
    df=pd.DataFrame(st.session_state.records)
    st.dataframe(df)