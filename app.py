import streamlit as st
import json
import random
import string
from pathlib import Path


DATABASE = "data.json"


class Bank:

    def __init__(self):
        self.data = []
        self.load_data()

    def load_data(self):
        try:
            if Path(DATABASE).exists():
                with open(DATABASE, "r") as fs:
                    self.data = json.load(fs)
            else:
                self.data = []

        except Exception as err:
            st.error(f"Error loading database: {err}")
            self.data = []

    def update(self):
        try:
            with open(DATABASE, "w") as fs:
                json.dump(self.data, fs, indent=4)
        except Exception as err:
            st.error(f"Error updating database: {err}")

    def account_generate(self):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)

        account_id = alpha + num + spchar
        random.shuffle(account_id)

        return "".join(account_id)

    def create_account(self, name, age, email, pin):

        if age < 18:
            return False, "You must be at least 18 years old."

        if len(str(pin)) != 4:
            return False, "PIN must contain exactly 4 digits."

        account_no = self.account_generate()

        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo.": account_no,
            "Balance": 0
        }

        self.data.append(info)
        self.update()

        return True, info

    def authenticate(self, account_no, pin):

        userdata = [
            user for user in self.data
            if user["accountNo."] == account_no
            and user["pin"] == pin
        ]

        if userdata:
            return userdata[0]

        return None

    def deposit_money(self, account_no, pin, amount):

        user = self.authenticate(account_no, pin)

        if not user:
            return False, "Invalid account number or PIN."

        if amount <= 0:
            return False, "Amount must be greater than 0."

        if amount > 10000:
            return False, "Maximum deposit allowed is ₹10,000."

        user["Balance"] += amount
        self.update()

        return True, user["Balance"]

    def withdraw_money(self, account_no, pin, amount):

        user = self.authenticate(account_no, pin)

        if not user:
            return False, "Invalid account number or PIN."

        if amount <= 0:
            return False, "Amount must be greater than 0."

        if amount > user["Balance"]:
            return False, "Insufficient balance."

        user["Balance"] -= amount
        self.update()

        return True, user["Balance"]

    def get_details(self, account_no, pin):

        user = self.authenticate(account_no, pin)

        return user

    def update_details(
        self,
        account_no,
        pin,
        name,
        email,
        new_pin
    ):

        user = self.authenticate(account_no, pin)

        if not user:
            return False, "Invalid account number or PIN."

        if name:
            user["name"] = name

        if email:
            user["email"] = email

        if new_pin:

            if len(str(new_pin)) != 4:
                return False, "PIN must contain exactly 4 digits."

            user["pin"] = int(new_pin)

        self.update()

        return True, "Account details updated successfully."

    def delete_account(self, account_no, pin):

        user = self.authenticate(account_no, pin)

        if not user:
            return False, "Invalid account number or PIN."

        self.data.remove(user)
        self.update()

        return True, "Account deleted successfully."


bank = Bank()


st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="wide"
)


st.markdown(
    """
    <style>

    .main {
        background-color: #f5f7fb;
    }

    .bank-title {
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 0px;
    }

    .bank-subtitle {
        color: #6b7280;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .card {
        padding: 25px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


with st.sidebar:

    st.markdown("## 🏦 MyBank")

    st.caption("Bank Management System")

    st.divider()

    if st.button("🏠 Dashboard", use_container_width=True):
        st.session_state.page = "Dashboard"

    if st.button("➕ Create Account", use_container_width=True):
        st.session_state.page = "Create Account"

    if st.button("💰 Deposit Money", use_container_width=True):
        st.session_state.page = "Deposit Money"

    if st.button("💸 Withdraw Money", use_container_width=True):
        st.session_state.page = "Withdraw Money"

    if st.button("👤 Account Details", use_container_width=True):
        st.session_state.page = "Account Details"

    if st.button("✏️ Update Details", use_container_width=True):
        st.session_state.page = "Update Details"

    if st.button("🗑️ Delete Account", use_container_width=True):
        st.session_state.page = "Delete Account"

    st.divider()

    st.caption(f"Total Accounts: {len(bank.data)}")


if st.session_state.page == "Dashboard":

    st.markdown(
        '<div class="bank-title">Welcome to MyBank 🏦</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="bank-subtitle">Simple and secure bank account management</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    total_accounts = len(bank.data)

    total_balance = sum(
        user["Balance"] for user in bank.data
    )

    col1.metric(
        "👥 Total Accounts",
        total_accounts
    )

    col2.metric(
        "💰 Total Balance",
        f"₹{total_balance:,}"
    )

    col3.metric(
        "🏦 Bank Status",
        "Active"
    )

    st.divider()

    st.subheader("Bank Services")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info(
            """
            ### ➕ Create Account

            Open a new bank account with your
            personal details and a secure PIN.
            """
        )

        if st.button(
            "Create Account",
            use_container_width=True
        ):
            st.session_state.page = "Create Account"
            st.rerun()

    with col2:

        st.success(
            """
            ### 💰 Deposit Money

            Add money to your bank account.
            Maximum deposit: ₹10,000 per transaction.
            """
        )

        if st.button(
            "Deposit",
            use_container_width=True
        ):
            st.session_state.page = "Deposit Money"
            st.rerun()

    with col3:

        st.warning(
            """
            ### 💸 Withdraw Money

            Withdraw money from your available
            account balance.
            """
        )

        if st.button(
            "Withdraw",
            use_container_width=True
        ):
            st.session_state.page = "Withdraw Money"
            st.rerun()


elif st.session_state.page == "Create Account":

    st.title("➕ Create New Account")

    with st.form("create_account"):

        name = st.text_input("Full Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            value=18
        )

        email = st.text_input("Email Address")

        pin = st.text_input(
            "4 Digit PIN",
            type="password",
            max_chars=4
        )

        submitted = st.form_submit_button(
            "Create Account",
            use_container_width=True
        )

        if submitted:

            if not name:
                st.error("Please enter your name.")

            elif not email:
                st.error("Please enter your email.")

            elif not pin.isdigit() or len(pin) != 4:
                st.error("PIN must contain exactly 4 digits.")

            else:

                success, result = bank.create_account(
                    name,
                    age,
                    email,
                    int(pin)
                )

                if success:

                    st.success(
                        "Account created successfully! 🎉"
                    )

                    st.info(
                        f"Your Account Number is: **{result['accountNo.']}**"
                    )

                    st.warning(
                        "Please save your account number safely."
                    )

                else:
                    st.error(result)


elif st.session_state.page == "Deposit Money":

    st.title("💰 Deposit Money")

    with st.form("deposit"):

        account_no = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password",
            max_chars=4
        )

        amount = st.number_input(
            "Deposit Amount",
            min_value=1,
            max_value=10000,
            step=100
        )

        submitted = st.form_submit_button(
            "Deposit Money",
            use_container_width=True
        )

        if submitted:

            if not pin.isdigit():

                st.error("Invalid PIN.")

            else:

                success, result = bank.deposit_money(
                    account_no,
                    int(pin),
                    amount
                )

                if success:

                    st.success(
                        "Money deposited successfully! 💰"
                    )

                    st.metric(
                        "Updated Balance",
                        f"₹{result:,}"
                    )

                else:

                    st.error(result)


elif st.session_state.page == "Withdraw Money":

    st.title("💸 Withdraw Money")

    with st.form("withdraw"):

        account_no = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password",
            max_chars=4
        )

        amount = st.number_input(
            "Withdrawal Amount",
            min_value=1,
            step=100
        )

        submitted = st.form_submit_button(
            "Withdraw Money",
            use_container_width=True
        )

        if submitted:

            if not pin.isdigit():

                st.error("Invalid PIN.")

            else:

                success, result = bank.withdraw_money(
                    account_no,
                    int(pin),
                    amount
                )

                if success:

                    st.success(
                        "Money withdrawn successfully! 💸"
                    )

                    st.metric(
                        "Remaining Balance",
                        f"₹{result:,}"
                    )

                else:

                    st.error(result)


elif st.session_state.page == "Account Details":

    st.title("👤 Account Details")

    with st.form("details"):

        account_no = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password",
            max_chars=4
        )

        submitted = st.form_submit_button(
            "View Details",
            use_container_width=True
        )

        if submitted:

            if not pin.isdigit():

                st.error("Invalid PIN.")

            else:

                user = bank.get_details(
                    account_no,
                    int(pin)
                )

                if user:

                    st.success("Account found!")

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write("### Personal Information")

                        st.write(
                            f"**Name:** {user['name']}"
                        )

                        st.write(
                            f"**Age:** {user['age']}"
                        )

                        st.write(
                            f"**Email:** {user['email']}"
                        )

                    with col2:

                        st.write("### Account Information")

                        st.write(
                            f"**Account Number:** {user['accountNo.']}"
                        )

                        st.metric(
                            "Balance",
                            f"₹{user['Balance']:,}"
                        )

                else:

                    st.error(
                        "Invalid account number or PIN."
                    )


elif st.session_state.page == "Update Details":

    st.title("✏️ Update Account Details")

    with st.form("update"):

        account_no = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "Current PIN",
            type="password",
            max_chars=4
        )

        st.divider()

        name = st.text_input(
            "New Name",
            placeholder="Leave empty to keep current name"
        )

        email = st.text_input(
            "New Email",
            placeholder="Leave empty to keep current email"
        )

        new_pin = st.text_input(
            "New PIN",
            type="password",
            max_chars=4,
            placeholder="Leave empty to keep current PIN"
        )

        submitted = st.form_submit_button(
            "Update Details",
            use_container_width=True
        )

        if submitted:

            if not pin.isdigit():

                st.error("Invalid current PIN.")

            elif new_pin and (
                not new_pin.isdigit()
                or len(new_pin) != 4
            ):

                st.error(
                    "New PIN must contain exactly 4 digits."
                )

            else:

                success, result = bank.update_details(
                    account_no,
                    int(pin),
                    name,
                    email,
                    new_pin
                )

                if success:

                    st.success(result)

                else:

                    st.error(result)


elif st.session_state.page == "Delete Account":

    st.title("🗑️ Delete Account")

    st.warning(
        "⚠️ This action is permanent. Your account cannot be recovered after deletion."
    )

    with st.form("delete"):

        account_no = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password",
            max_chars=4
        )

        confirm = st.checkbox(
            "I understand that this account will be permanently deleted."
        )

        submitted = st.form_submit_button(
            "Delete Account",
            use_container_width=True
        )

        if submitted:

            if not confirm:

                st.error(
                    "Please confirm account deletion."
                )

            elif not pin.isdigit():

                st.error("Invalid PIN.")

            else:

                success, result = bank.delete_account(
                    account_no,
                    int(pin)
                )

                if success:

                    st.success(result)

                    st.session_state.page = "Dashboard"

                    st.rerun()

                else:

                    st.error(result)