import streamlit as st
import sqlite3

# ---------------------------
# Database Connection
# ---------------------------
conn = sqlite3.connect("coffee.db", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS coffee(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    votes INTEGER DEFAULT 0
)
""")

# Default coffee items
coffees = [
    "Espresso",
    "Cappuccino",
    "Latte",
    "Mocha",
    "Americano",
    "Cold Brew"
]

# Insert default items only once
for coffee in coffees:
    cursor.execute(
        "INSERT OR IGNORE INTO coffee(name, votes) VALUES(?,0)",
        (coffee,)
    )

conn.commit()

# ---------------------------
# Functions
# ---------------------------
def get_coffees():
    cursor.execute("SELECT * FROM coffee ORDER BY votes DESC")
    return cursor.fetchall()

def vote(coffee_id):
    cursor.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id=?",
        (coffee_id,)
    )
    conn.commit()

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(
    page_title="Coffee Rating App",
    page_icon="☕",
    layout="centered"
)

st.title("☕ Coffee Rating Application")

st.write("Vote for your favorite coffee!")

st.divider()

coffee_list = get_coffees()

for coffee_id, name, votes in coffee_list:

    col1, col2, col3 = st.columns([4,2,2])

    with col1:
        st.subheader(name)

    with col2:
        st.metric("Votes", votes)

    with col3:
        if st.button("👍 Vote", key=coffee_id):
            vote(coffee_id)
            st.success(f"You voted for {name}!")
            st.rerun()

st.divider()

st.subheader("🏆 Current Rankings")

ranking = get_coffees()

for i, (_, name, votes) in enumerate(ranking, start=1):
    st.write(f"**{i}. {name}** — {votes} votes")
