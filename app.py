import streamlit as st
import requests
from datetime import date, timedelta
from urllib.parse import quote
import calendar

# GB Castle | Yelagiri — Streamlit booking app
# Run: streamlit run app.py
# Add to requirements.txt: streamlit, requests

st.set_page_config(
    page_title="GB Castle | Yelagiri",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');
.stApp {
  background: linear-gradient(145deg, #121c16 0%, #1b2821 55%, #26372b 100%);
  color: #f5f0e6;
  font-family: 'Plus Jakarta Sans', sans-serif;
}
h1,h2,h3 { font-family: 'Playfair Display', serif !important; color: #f5f0e6; }
.gold { color: #c2a66e; letter-spacing: 3px; text-transform: uppercase; font-size: .78rem; }
.hero { padding: 3rem 0 2rem; }
.hero-title { font-size: clamp(2.5rem, 6vw, 5rem); line-height: 1.08; font-style: italic; }
.hero-title span { color: #c2a66e; font-style: normal; }
.panel { background: rgba(245,240,230,.06); border: 1px solid rgba(194,166,110,.25);
         border-radius: 18px; padding: 1.35rem; margin: .5rem 0 1rem; }
div[data-testid="stForm"] { background: rgba(245,240,230,.04); border: 1px solid #3b4a3f; border-radius: 16px; padding: 1rem; }
.stButton button, .stFormSubmitButton button {
  background: #c2a66e; color: #121c16; border: 0; border-radius: 30px;
  font-weight: 600; padding: .65rem 1.2rem;
}
.stButton button:hover, .stFormSubmitButton button:hover { background: #d5bd8d; color: #121c16; }
div[data-baseweb="input"] input, div[data-baseweb="select"] { background: #f5f0e6; color: #121c16; }
label, p, span { color: inherit; }
hr { border-color: rgba(245,240,230,.15); }
footer { color: #c2a66e; }
</style>
""", unsafe_allow_html=True)

# ---------- Property details / images ----------
PHOTO_IDS = [
    "1a6kJOPxcTKeFy7a6IH5KOYz3EDCXXn-n",
    "1V6GIlp8vxCK3FQw69yB-cEEyooxClrl0",
    "1eUzOmargOrsYp4sKNdawFiCkHm4Zavhz",
    "1jRxzsVeaHCE8klZRNOLNBSNLu6eFoHrS",
    "1UKhooYlxvszgbMGc-7IUOxqWtyqaO4hW",
    "1WPzHzz8RSCXce80w6ApKoF7InnQ9v5iF",
    "1MwL8mOhxFXAnog4ZvIZZJc8VdK16sckP",
    "1qTQbqwkdWAgk8JFefzF-z_TFVLM9CRIc",
    "1b_eekr89EWEldjYToUUYYUW9co3ImfGB",
    "1q8eaqRxS6B2942qNc9fnkrw3MidXQKgr",
    "1roc-aJFHQybIwuDAt5imbJ50mcZ-fOa4",
    "1QiGJvVQxox7AKwGjgUUEy3KUPTEWFD5X",
    "1ffYpg7Nu3exhOfnq8Mb_fnt6ReYpU-q8",
    "1tLP35m0WuR2Xd7lWC1bBW8VN5SbPAB2A",
    "1tYccv35-fhrzO0iwRtTBb65B1HwxoU4f",
    "1Sh6eg6yYEZo_M638Cvl1X7okzqetQNWj",
]
PHOTO_URLS = [f"https://drive.google.com/thumbnail?id={pid}&sz=w1200" for pid in PHOTO_IDS]

CALENDAR_API_URL = "https://script.google.com/macros/s/AKfycbzUeENyg86IfIrg0yVMTI2me7XtIKkt9teJS9-oELR36FhULV1uOVCJ4I0y1SXgj-MWoA/exec"
PROPERTY_PHONE = "8939747688"

# ---------- Session state ----------
defaults = {
    "page": "Home",
    "guest_name": "",
    "phone": "",
    "adults": 2,
    "kids": 0,
    "room_type": "AC Room",
    "occupancy": "Full Villa",
    "campfire": False,
    "drinks": True,
    "indoor_games": True,
    "outdoor_games": True,
    "check_in": date.today() + timedelta(days=1),
    "check_out": date.today() + timedelta(days=2),
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

def go(page):
    st.session_state.page = page

def get_booked_dates():
    try:
        response = requests.get(CALENDAR_API_URL, timeout=8)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list):
            return set(str(x)[:10] for x in data)
    except Exception:
        pass
    return set()

# ---------- Header / navigation ----------
col_logo, col_nav = st.columns([3, 2])
with col_logo:
    st.markdown('<div class="gold">YELAGIRI HILLS · TAMIL NADU</div><h1>♢ GB CASTLE</h1>', unsafe_allow_html=True)
with col_nav:
    nav1, nav2, nav3 = st.columns(3)
    if nav1.button("Experience", use_container_width=True):
        go("Home")
    if nav2.button("Pictures", use_container_width=True):
        go("Gallery")
    if nav3.button("Book a stay", use_container_width=True):
        go("Booking")

st.divider()

# ---------- Home ----------
if st.session_state.page == "Home":
    st.markdown('<div class="hero"><div class="gold">THE VIEW IS YOURS</div><div class="hero-title">Wake inside the hills of <span>Yelagiri.</span></div><p style="max-width:650px">Fall asleep in linen, wake to eucalyptus mist. Escape into mountain air, valley views and quiet moments at GB Castle.</p></div>', unsafe_allow_html=True)
    left, right = st.columns([1.15, 1])
    with left:
        st.image(PHOTO_URLS[0], use_container_width=True)
        st.markdown("### A slower kind of stay")
        st.write("Eucalyptus mornings · Bonfire nights · Escaping into the mist")
        st.markdown('<div class="panel"><b>Villa rooms</b><br>AC & Non-AC options<br><br><b>Campfire</b><br>Available on request<br><br><b>Location</b><br>Yelagiri Hills, Tamil Nadu</div>', unsafe_allow_html=True)
        if st.button("Plan your stay →", type="primary"):
            go("Booking")
    with right:
        st.image(PHOTO_URLS[1], use_container_width=True)
        st.image(PHOTO_URLS[2], use_container_width=True)
    st.markdown("### The GB Castle experience")
    experience = [
        ("01 · MORNING MIST", "Where mornings arrive wrapped in clouds.", "A special quiet in the hills as fog rolls through the valley."),
        ("02 · SLOW VACATION", "A genuine escape from the rush of the city.", "Leave behind traffic and deadlines. Let time stretch across green valleys."),
        ("03 · CRISP AIR", "Breathe deep in the mountain air.", "Enjoy cool breezes and a refreshing change of pace."),
        ("04 · VALLEY VIEWS", "Sunsets and stargazing above the hills.", "Spend evenings outdoors beneath open skies and mountain ridges."),
    ]
    for title, heading, desc in experience:
        with st.expander(title):
            st.markdown(f"### {heading}")
            st.write(desc)

# ---------- Gallery ----------
elif st.session_state.page == "Gallery":
    st.markdown('<div class="gold">PROPERTY SHOWCASE</div><h1>Pictures of GB Castle</h1><p>Explore bedrooms, living spaces and balcony views.</p>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, url in enumerate(PHOTO_URLS):
        with cols[i % 3]:
            st.image(url, use_container_width=True)
    if st.button("Book a stay →"):
        go("Booking")

# ---------- Booking ----------
elif st.session_state.page == "Booking":
    st.markdown('<div class="gold">RESERVATION · GB CASTLE YELAGIRI</div><h1>Plan your villa stay</h1>', unsafe_allow_html=True)
    with st.form("booking_form"):
        st.subheader("01 · Guest details")
        guest_name = st.text_input("Full name", value=st.session_state.guest_name)
        phone = st.text_input("Phone number", value=st.session_state.phone, placeholder="Enter a contact number")
        st.subheader("02 · Your dates")
        today = date.today()
        check_in = st.date_input("Check-in", value=max(st.session_state.check_in, today), min_value=today)
        check_out = st.date_input("Check-out", value=max(st.session_state.check_out, check_in + timedelta(days=1)), min_value=check_in + timedelta(days=1))
        st.subheader("03 · Guest count")
        adults = st.number_input("Adults (13+)", min_value=1, max_value=30, value=st.session_state.adults)
        kids = st.number_input("Kids (2–12)", min_value=0, max_value=30, value=st.session_state.kids)
        st.subheader("04 · Climate control")
        room_type = st.radio("Room preference", ["AC Room", "Non-AC Room"], horizontal=True, index=0 if st.session_state.room_type == "AC Room" else 1)
        st.subheader("05 · Occupancy")
        occupancy = st.radio("Villa arrangement", ["Full Villa", "Half Villa (Sharing)"], horizontal=True, index=0 if st.session_state.occupancy == "Full Villa" else 1)
        st.subheader("06 · Optional features")
        campfire = st.checkbox("Campfire (on request)", value=st.session_state.campfire)
        drinks = st.checkbox("Drinks permission", value=st.session_state.drinks)
        indoor_games = st.checkbox("Indoor games — carrom, board games & cards", value=st.session_state.indoor_games)
        outdoor_games = st.checkbox("Outdoor games — badminton, cricket & lawn space", value=st.session_state.outdoor_games)
        submitted = st.form_submit_button("Review my selections →", use_container_width=True)

    if submitted:
        if not guest_name.strip():
            st.error("Please enter your name.")
        elif len("".join(ch for ch in phone if ch.isdigit())) < 10:
            st.error("Please enter a valid phone number.")
        elif check_out <= check_in:
            st.error("Check-out must be after check-in.")
        else:
            st.session_state.update({
                "guest_name": guest_name.strip(), "phone": phone.strip(),
                "check_in": check_in, "check_out": check_out,
                "adults": int(adults), "kids": int(kids), "room_type": room_type,
                "occupancy": occupancy, "campfire": campfire, "drinks": drinks,
                "indoor_games": indoor_games, "outdoor_games": outdoor_games,
            })
            go("Review")
            st.rerun()

# ---------- Review / WhatsApp ----------
elif st.session_state.page == "Review":
    s = st.session_state
    nights = (s.check_out - s.check_in).days
    addons = []
    if s.campfire: addons.append("Campfire (on request)")
    if s.drinks: addons.append("Drinks permission")
    if s.indoor_games: addons.append("Indoor games")
    if s.outdoor_games: addons.append("Outdoor games")
    st.markdown('<div class="gold">REVIEW SELECTIONS · GB CASTLE</div><h1>Your selected preferences</h1><p>Check your details before sending a booking enquiry through WhatsApp.</p>', unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(f"### {s.guest_name}")
    st.write(f"**Check-in:** {s.check_in.strftime('%a, %d %b %Y')}")
    st.write(f"**Check-out:** {s.check_out.strftime('%a, %d %b %Y')}")
    st.write(f"**Duration:** {nights} night(s)")
    st.write(f"**Guests:** {s.adults} adult(s) · {s.kids} kid(s)")
    st.write(f"**Contact:** {s.phone}")
    st.write(f"**Climate:** {s.room_type}")
    st.write(f"**Occupancy:** {s.occupancy}")
    st.write("**Add-ons:** " + (", ".join(addons) if addons else "None selected"))
    st.markdown('</div>', unsafe_allow_html=True)
    message = (
        "Hello GB Castle, I would like to enquire about a booking.\\n\\n"
        f"Name: {s.guest_name}\\nPhone: {s.phone}\\n"
        f"Check-in: {s.check_in.strftime('%d %b %Y')}\\n"
        f"Check-out: {s.check_out.strftime('%d %b %Y')}\\n"
        f"Nights: {nights}\\nGuests: {s.adults} adults, {s.kids} kids\\n"
        f"Room: {s.room_type}\\nOccupancy: {s.occupancy}\\n"
        f"Add-ons: {', '.join(addons) if addons else 'None'}\\n\\n"
        "Please confirm availability and pricing. Thank you."
    )
    whatsapp_url = f"https://wa.me/{PROPERTY_PHONE}?text={quote(message)}"
    c1, c2 = st.columns(2)
    if c1.button("← Edit selections", use_container_width=True):
        go("Booking")
        st.rerun()
    c2.link_button("Confirm & open WhatsApp →", whatsapp_url, use_container_width=True)
    st.info("This sends an enquiry only. Availability and final pricing must be confirmed by GB Castle.")

# ---------- Footer ----------
st.divider()
st.markdown(
    f"<div style='display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;color:#c2a66e'>"
    f"<div><b>GB CASTLE · YELAGIRI</b><br>Yelagiri Hills, Tamil Nadu, India</div>"
    f"<div>Contact: {PROPERTY_PHONE}<br>Experience modern luxury in the hills.</div></div>",
    unsafe_allow_html=True,
)
