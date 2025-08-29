import streamlit as st
import random
from datetime import date

# -----------------------------
# Zodiac date ranges
# -----------------------------
ZODIAC = {
    "Aries":       ((3, 21), (4, 19)),
    "Taurus":      ((4, 20), (5, 20)),
    "Gemini":      ((5, 21), (6, 20)),
    "Cancer":      ((6, 21), (7, 22)),
    "Leo":         ((7, 23), (8, 22)),
    "Virgo":       ((8, 23), (9, 22)),
    "Libra":       ((9, 23), (10, 22)),
    "Scorpio":     ((10, 23), (11, 21)),
    "Sagittarius": ((11, 22), (12, 21)),
    "Capricorn":   ((12, 22), (1, 19)),  # crosses year
    "Aquarius":    ((1, 20), (2, 18)),
    "Pisces":      ((2, 19), (3, 20)),
}

def get_zodiac_sign(month: int, day: int):
    for sign, ((sm, sd), (em, ed)) in ZODIAC.items():
        if sm < em:  # normal ranges
            if (month == sm and day >= sd) or (month == em and day <= ed):
                return sign
            if sm < month < em:
                return sign
        else:  # Capricorn case (crosses year end)
            if (month == sm and day >= sd) or (month == em and day <= ed):
                return sign
            if month > sm or month < em:
                return sign
    return None

# -----------------------------
# Story content
# -----------------------------
TRAITS = {
    "Aries": ["bold", "energetic", "courageous"],
    "Taurus": ["patient", "grounded", "loyal"],
    "Gemini": ["curious", "adaptable", "expressive"],
    "Cancer": ["intuitive", "protective", "nurturing"],
    "Leo": ["radiant", "confident", "charismatic"],
    "Virgo": ["practical", "observant", "thoughtful"],
    "Libra": ["balanced", "diplomatic", "charming"],
    "Scorpio": ["intense", "mysterious", "transformative"],
    "Sagittarius": ["adventurous", "optimistic", "wise"],
    "Capricorn": ["disciplined", "ambitious", "reliable"],
    "Aquarius": ["innovative", "independent", "visionary"],
    "Pisces": ["dreamy", "compassionate", "sensitive"]
}

ACTIONS = [
    "take a leap into something new",
    "spend time organizing your thoughts",
    "share your ideas with a friend",
    "trust your instincts on an important choice",
    "slow down and appreciate small comforts",
    "explore something that sparks your curiosity",
    "focus on a long-term plan",
]

VIBES = [
    "a sense of clarity",
    "a wave of calm confidence",
    "a playful energy",
    "a deep sense of focus",
    "a spark of creativity",
    "a feeling of balance",
]

LUCKY = {
    "colors": ["blue", "red", "gold", "green", "violet", "silver", "white"],
    "numbers": list(range(1, 10)),
    "symbols": ["🌙", "⭐", "🔥", "🌊", "🍀", "🌹", "🦋", "🌞"]
}

def generate_story(name: str, sign: str) -> str:
    today = date.today().strftime("%B %d, %Y")
    traits = ", ".join(random.sample(TRAITS[sign], 2))
    action = random.choice(ACTIONS)
    vibe = random.choice(VIBES)
    color = random.choice(LUCKY["colors"])
    number = random.choice(LUCKY["numbers"])
    symbol = random.choice(LUCKY["symbols"])

    who = f"{name}, " if name else ""

    story = (
        f"On {today}, {who}as a **{sign}**, your nature shines as {traits}. "
        f"Today is guided by {vibe}, nudging you to {action}. "
        f"Keep your eyes open for opportunities that align with your inner strength. "
        f"Your lucky color is **{color}**, your lucky number is **{number}**, "
        f"and your guiding symbol is {symbol}. Trust this energy to carry you forward."
    )
    return story

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Horoscope Story Generator", page_icon="✨")
st.title("✨ Personalized Horoscope Story Generator")

col1, col2 = st.columns(2)
with col1:
    name = st.text_input("Your name (optional)")
with col2:
    bday = st.date_input("Your birthdate", value=date(2000, 1, 1))

if st.button("Generate Horoscope"):
    sign = get_zodiac_sign(bday.month, bday.day)
    if sign:
        st.subheader("🔮 Your Horoscope Story")
        st.write(generate_story(name, sign))
        st.caption(f"Sign detected: **{sign}** (based on {bday.strftime('%b %d')})")
    else:
        st.error("Could not determine zodiac sign. Please check your input.")
