import streamlit as st

st.set_page_config(
    page_title="For Chichi ♡",
    page_icon="💗",
    layout="centered"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Quicksand', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #ffe5ef, #eee4ff);
}

.main .block-container {
    max-width: 700px;
    padding-top: 3rem;
}

h1, h2, h3, p, label {
    color: #754d70 !important;
}

.stButton button {
    background: #e9b6d1;
    color: #653d60;
    border: 1px solid #d99fc1;
    border-radius: 18px;
    font-weight: 700;
    padding: 0.6rem 1.5rem;
}

.stButton button:hover {
    background: #dba4c5;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

if "screen" not in st.session_state:
    st.session_state.screen = 0

# ---------- PASSWORD ----------
if not st.session_state.unlocked:
    st.markdown(
        "<h1 style='text-align:center;'>A little surprise 💗</h1>",
        unsafe_allow_html=True
    )

    st.write("Before entering, prove you're the birthday princess.")
    st.caption("Hint: Your favourite Avenger character 🦸‍♂️")

    password = st.text_input(
        "Enter the secret password",
        type="password"
    )

    if st.button("Unlock ♡"):
        if password.strip().lower() == "ironman":
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("Wrong password! Try again 😭")

    st.stop()

# ---------- INTRO ----------
if st.session_state.screen == 0:
    st.markdown(
        "<h1 style='text-align:center;'>HAPPY 14TH, CHICHI!! 🎀</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>For Mokshita ♡</h3>",
        unsafe_allow_html=True
    )

    st.write("Also known as Chichi.")
    st.write("8 years of friendship, countless memories and unlimited nonsense.")
    st.write("I made a tiny game for your very special day.")
    st.write("Ready, darling?")

    if st.button("LESSGOOO 💗"):
        st.session_state.screen = 1
        st.rerun()

# ---------- QUESTION 1 ----------
elif st.session_state.screen == 1:
    st.title("Level 1 🎀")
    st.subheader("Our friendship in one sentence:")

    answer = st.radio(
        "Choose your answer:",
        [
            "A public safety concern",
            "A perfectly normal friendship",
            "A peaceful experience"
        ],
        key="q1"
    )

    if st.button("Submit"):
        if answer == "A public safety concern":
            st.success("CORRECT. Unfortunately. 😭")
            st.session_state.screen = 2
            st.rerun()
        else:
            st.error("Girl, do you even know us?")

# ---------- QUESTION 2 ----------
elif st.session_state.screen == 2:
    st.title("Level 2 💌")
    st.subheader("Describe one of our conversations:")

    answer = st.radio(
        "Choose wisely:",
        [
            "A 4-hour story with 17 side plots",
            "A short and sensible conversation",
            "A formal business meeting"
        ],
        key="q2"
    )

    if st.button("Submit"):
        if answer == "A 4-hour story with 17 side plots":
            st.success("YOU KNOW US TOO WELL.")
            st.session_state.screen = 3
            st.rerun()
        else:
            st.error("Try again, Chichi 😭")

# ---------- QUESTION 3 ----------
elif st.session_state.screen == 3:
    st.title("Level 3 💗")
    st.subheader("What's our most used word?")

    answer = st.radio(
        "Think carefully...",
        ["Literally", "Okay", "Bruh"],
        key="q3"
    )

    if st.button("Lock in 🔒"):
        if answer == "Bruh":
            st.success("BRUHHH. CORRECT. 😭")
            st.session_state.screen = 4
            st.rerun()
        else:
            st.error("BRUH. HOW DID YOU GET THAT WRONG?")

# ---------- FINAL MESSAGE ----------
elif st.session_state.screen == 4:
    st.balloons()

    st.markdown(
        "<h1 style='text-align:center;'>HAPPY BIRTHDAY, CHICHI!! 💗</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h2 style='text-align:center;'>You're my unofficial wife gurlll. 💗</h2>",
        unsafe_allow_html=True
    )

    st.write("""
    Eight years, and now almost 9, of memories, laughter, random conversations
    and moments I'll always be grateful for.

    Thank you for being such an important part of my life.
    I hope your 14th year brings you endless happiness,
    new adventures and everything you've been wishing for.

    Never stop being your chaotic, wonderful self.

    Love you loads, Chichi. 
    And I know that'll never change.
    You're def stuck with me, always and forever.🎀✌🏻😋
    """)

    st.divider()

    st.markdown(
        "<h3 style='text-align:center;'>Made with love, just for you ♡</h3>",
        unsafe_allow_html=True
    )

    if st.button("Play again ↻"):
        st.session_state.screen = 0
        st.rerun()
