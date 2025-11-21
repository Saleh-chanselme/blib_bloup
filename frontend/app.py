import streamlit as st
import requests
from requests.exceptions import HTTPError 
from dotenv import load_dotenv
import os

load_dotenv()
url_api = os.getenv("API_URL", "http://127.0.0.1:8000/ping")

st.title("🤖 Blip Bloup 🤖")

if st.button("Ping"):
    try :
        response = requests.post(url=url_api)
        if response.status_code == 200:
            st.success("Ping sent successfully!")
            st.json(response.json())
        else:
            st.error(f"Error: {response.status_code}")

    except HTTPError as http_err:
        st.write(f"Http Error Occurred {http_err}")
    except Exception as e:
        st.write(f"Other error occurred {e}")
