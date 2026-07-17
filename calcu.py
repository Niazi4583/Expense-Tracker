import streamlit as st

st.set_page_config(
    page_title="Expense Calculator",
    page_icon="💰",
    layout="wide"
)
st.title(" Monthly Expense Calculator")
st.caption("Manage your monthly expenses easily.")

st.divider()
st.sidebar.title("👤 Login")
username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")

if st.sidebar.button("Login"):

    if username == "awais" and password == "1234":
        st.sidebar.success("Login Successful ✅")
    else:
        st.sidebar.error("Wrong Username or Password")
        st.stop()

col1, col2 = st.columns(2)

with col1:
    date = st.date_input("📅 Date")

with col2:
    currency = st.selectbox(
        "💵 Currency",
        ["PKR", "USD", "Pound", "Euro", "Dinar"]
    )

st.divider()

col1, col2 = st.columns(2)

with col1:
    amount = st.number_input(
        "💸 Enter Amount",
        min_value=0.0,
        step=100.0
    )
    category = st.selectbox(
        "📂 Category",
        [
            "Food",
            "Fuel",
            "Bills",
            "Water",
            "Study",
            "Shopping"
        ]
    )
with col2:
    payment = st.selectbox(
        "💳 Payment Method",
        ["Cash", "Card", "EasyPaisa", "JazzCash"]
    )

    note = st.text_area("📝 Note")

st.divider()
if st.button("➕ Save Expense", use_container_width=True):

    st.success("Expense Saved Successfully ✅")

    st.subheader("📊 Expense Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric("Amount", f"{amount}")
    c2.metric("Category", category)
    c3.metric("Payment", payment)

    st.info(f"""
Date : {date}
Currency : {currency}
Category : {category}
Payment : {payment}
Amount : {amount}
Note : {note}
""")