import streamlit as st
from datetime import datetime


# ----------------------------
# ATM CLASS (OOP)
# ----------------------------
class ATM:
    def __init__(self, balance=10000):
        self.balance = balance
        self.history = ["Account created successfully"]

    def check_balance(self):
        return self.balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append(
                f"Deposited Rs. {amount:,.0f} at {datetime.now().strftime('%H:%M:%S')}"
            )
            return True
        return False

    def withdraw(self, amount):
        if amount <= 0:
            return "invalid"

        if amount > self.balance:
            return "insufficient"

        self.balance -= amount
        self.history.append(
            f"Withdrawn Rs. {amount:,.0f} at {datetime.now().strftime('%H:%M:%S')}"
        )
        return "success"

    def get_history(self):
        return self.history[::-1]


# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="ATM Simulation",
    page_icon="🏦",
    layout="centered"
)

# ----------------------------
# CUSTOM CSS
# ----------------------------
st.markdown("""
<style>
.main {
    background-color: #f4f7fb;
}

.title-box {
    background: linear-gradient(90deg, #0f2027, #203a43, #2c5364);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    color: white;
    font-size: 34px;
    font-weight: bold;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
    margin-bottom: 20px;
}

.balance-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    color: green;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# SESSION STATE
# ----------------------------
if "atm" not in st.session_state:
    st.session_state.atm = ATM()

if "message" not in st.session_state:
    st.session_state.message = ""

atm = st.session_state.atm

# ----------------------------
# HEADER
# ----------------------------
st.markdown(
    '<div class="title-box">🏦 ATM Simulation System</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="balance-card">Current Balance: Rs. {atm.check_balance():,.0f}</div>',
    unsafe_allow_html=True
)

# ----------------------------
# MENU
# ----------------------------
option = st.selectbox(
    "Select Transaction",
    ["Check Balance", "Deposit Money", "Withdraw Money", "Transaction History"]
)

# Clear old message when switching tabs
if option == "Check Balance":
    st.session_state.message = ""

# ----------------------------
# CHECK BALANCE
# ----------------------------
if option == "Check Balance":
    st.success(f"Available Balance: Rs. {atm.check_balance():,.0f}")

# ----------------------------
# DEPOSIT
# ----------------------------
elif option == "Deposit Money":
    amount = st.number_input(
        "Enter amount to deposit",
        min_value=1,
        step=100
    )

    if st.button("Deposit"):
        if atm.deposit(amount):
            st.session_state.message = f"""
💰 Transaction Successful

You have deposited Rs. {amount:,.0f} successfully.
Updated Balance: Rs. {atm.check_balance():,.0f}
"""
            st.success("Deposit Successful ✅")
        else:
            st.error("Invalid amount")

# ----------------------------
# WITHDRAW
# ----------------------------
elif option == "Withdraw Money":
    amount = st.number_input(
        "Enter amount to withdraw",
        min_value=1,
        step=100
    )

    if st.button("Withdraw"):
        result = atm.withdraw(amount)

        if result == "success":
            st.session_state.message = f"""
🏧 Transaction Successful

You have withdrawn Rs. {amount:,.0f} successfully.
Remaining Balance: Rs. {atm.check_balance():,.0f}
"""
            st.success("Withdrawal Successful ✅")

        elif result == "insufficient":
            st.error("Insufficient balance ❌")

        else:
            st.warning("Invalid amount")

# ----------------------------
# HISTORY
# ----------------------------
elif option == "Transaction History":
    st.subheader("Recent Transactions")

    for item in atm.get_history():
        st.write("•", item)

# ----------------------------
# MESSAGE BOX
# ----------------------------
if st.session_state.message:
    st.info(st.session_state.message)