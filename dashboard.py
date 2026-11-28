import streamlit as st
import pandas as pd
from bank_account import BankAccount

st.set_page_config(page_title="Bank Account Management", page_icon="🏦", layout="wide")
st.title("🏦 Bank Account Management System")
st.caption("OOP demonstration: classes, objects and constructors")

@st.cache_data
def load_accounts():
    return pd.read_csv("accounts.csv")

if "records" not in st.session_state:
    st.session_state.records = load_accounts().to_dict("records")

records = st.session_state.records
df = pd.DataFrame(records)

st.sidebar.header("Dashboard Filters")
types = ["All"] + sorted(df["Account Type"].unique().tolist())
statuses = ["All"] + sorted(df["Status"].unique().tolist())
kind = st.sidebar.selectbox("Account type", types)
status = st.sidebar.selectbox("Account status", statuses)
search = st.sidebar.text_input("Search customer / account number")

view = df.copy()
if kind != "All": view = view[view["Account Type"] == kind]
if status != "All": view = view[view["Status"] == status]
if search:
    view = view[
        view["Customer Name"].str.contains(search, case=False, na=False) |
        view["Account No"].str.contains(search, case=False, na=False)
    ]

a,b,c,d = st.columns(4)
a.metric("Total accounts", len(df))
b.metric("Total balance", f"₹{df['Balance (₹)'].sum():,.0f}")
c.metric("Active accounts", int((df["Status"] == "Active").sum()))
d.metric("Account types", df["Account Type"].nunique())

left,right = st.columns(2)
with left:
    st.subheader("Balance by account type")
    st.bar_chart(df.groupby("Account Type")["Balance (₹)"].sum())
with right:
    st.subheader("Account status")
    st.bar_chart(df.groupby("Status").size())

st.subheader("Account directory")
st.dataframe(view, use_container_width=True, hide_index=True)

st.subheader("Perform a demo transaction")
options = {f"{r['Account No']} — {r['Customer Name']}": i for i,r in enumerate(records)}
chosen = st.selectbox("Select account", list(options))
idx = options[chosen]
record = records[idx]
obj = BankAccount(record["Account No"], record["Customer Name"],
                  record["Account Type"], record["Balance (₹)"], record["Status"])
st.write(f"Current balance: **₹{obj.check_balance():,.2f}**")
amount = st.number_input("Transaction amount (₹)", min_value=0.0, step=100.0)
x,y = st.columns(2)
if x.button("Deposit", use_container_width=True):
    ok,msg = obj.deposit(amount)
    st.success(msg) if ok else st.error(msg)
    if ok:
        records[idx]["Balance (₹)"] = obj.balance
        st.session_state.records = records
        st.rerun()
if y.button("Withdraw", use_container_width=True):
    ok,msg = obj.withdraw(amount)
    st.success(msg) if ok else st.error(msg)
    if ok:
        records[idx]["Balance (₹)"] = obj.balance
        st.session_state.records = records
        st.rerun()

st.info("Educational demo only. Data is fictional and transaction changes last only for the current app session; this is not a real banking system.")
