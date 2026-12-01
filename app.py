import streamlit as st
from dotenv import load_dotenv
from src.core.planner import TravelPlanner
from src.utils.logger import get_logger
import warnings

# ────────────────────────────────────────────────
# Setup
# ────────────────────────────────────────────────
load_dotenv()
warnings.filterwarnings("ignore")
logger = get_logger(__name__)

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a more premium look
st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #1e88e5, #0d47a1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.3rem;
    }
    .subtitle {
        text-align: center;
        color: #546e7a;
        font-size: 1.15rem;
        margin-bottom: 2rem;
    }
    .stButton > button {
        background: linear-gradient(90deg, #1976d2, #0d47a1);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.7rem 2rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 16px rgba(25, 118, 210, 0.3);
    }
    div[data-testid="stExpander"] {
        border: 1px solid #e0e0e0;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ────────────────────────────────────────────────
# Header
# ────────────────────────────────────────────────
st.markdown('<div class="main-header">🌍 AI Travel Itinerary Planner</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Create personalized travel plans in seconds with AI</div>', unsafe_allow_html=True)

# ────────────────────────────────────────────────
# Sidebar Inputs
# ────────────────────────────────────────────────
with st.sidebar:
    st.header("✨ Plan Your Trip")
    
    city = st.text_input("📍 Destination City", placeholder="e.g. Kyoto, Tokyo, Paris")
    
    days = st.slider("🗓️ Number of Days", min_value=1, max_value=14, value=5)
    
    interests = st.text_input(
        "🎯 Interests", 
        placeholder="e.g. temples, food, nature, shopping",
        help="Separate multiple interests with commas"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        style = st.selectbox("💰 Travel Style", ["Budget", "Mid-range", "Luxury"])
    with col2:
        pace = st.selectbox("🚶 Pace", ["Relaxed", "Balanced", "Packed"])
    
    month = st.selectbox(
        "📅 Travel Month (optional)",
        ["Any", "January", "February", "March", "April", "May", "June",
         "July", "August", "September", "October", "November", "December"]
    )
    
    generate = st.button("Generate Itinerary", type="primary", use_container_width=True)

# ────────────────────────────────────────────────
# Main Content Area
# ────────────────────────────────────────────────
if generate:
    if not city or not interests:
        st.warning("Please enter both a city and at least one interest.")
    else:
        with st.spinner("Crafting your perfect itinerary..."):
            try:
                planner = TravelPlanner()
                
                itinerary = planner.create_itinerary(
                    city=city,
                    days=days,
                    interests=[i.strip() for i in interests.split(",") if i.strip()],
                    style=style,
                    pace=pace,
                    month=None if month == "Any" else month
                )
                
                logger.info(f"Itinerary generated for {city}")

                # Success display
                st.success(f"Your {days}-day itinerary for **{city}** is ready!")
                
                st.markdown("---")
                st.subheader("📄 Your Personalized Travel Plan")
                
                # Nice card-like container
                with st.container(border=True):
                    st.markdown(itinerary)
                
                # Optional download button
                st.download_button(
                    label="Download Itinerary",
                    data=itinerary,
                    file_name=f"{city.lower().replace(' ', '_')}_itinerary.md",
                    mime="text/markdown",
                    use_container_width=True
                )
                
            except Exception as e:
                st.error("Something went wrong while generating the itinerary.")
                logger.error(f"Error generating itinerary: {str(e)}")
                st.exception(e)

else:
    # Welcome / empty state
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.info("""
        **How to use:**
        1. Enter your destination city
        2. Choose number of days and travel style
        3. Add your interests (food, culture, nature, etc.)
        4. Click **Generate Itinerary**
        
        The AI will create a day-by-day plan tailored to you.
        """)