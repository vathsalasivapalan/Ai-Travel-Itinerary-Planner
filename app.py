import warnings

warnings.filters("ignore")


from dotenv import load_dotenv
load_dotenv()

import streamlit as st 
from src.core.planner import TravelPlanner 
from src.utils.logger import get_logger 



logger = get_logger(__name__)

st.set_page_config(page_title ="AI Travel Planner", layout= "wide")
st.title("AI Travel Itinerary Planner")


