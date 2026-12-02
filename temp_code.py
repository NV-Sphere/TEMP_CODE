import streamlit as st
import csv
import datetime
from collections import deque
import theme

FILE = "expenses_31day.csv"
B_FILE = "budget.txt"
CATS = ["🍔 Food", "🚗 Travel", "🛍️ Shopping", "🧾 Bills", "🎯 Other"]
S = st.session_state


# 1. STACK MATH CHECKER
def calc(text):
    # TODO:
    # 1. Create an empty list: stack = []
    # 2. Loop through each character 'ch' in text:
    #    - If ch == "(", append it to stack
    #    - Elif ch == ")", if len(stack) == 0 return None, else stack.pop()
    #    - Elif ch not in "0123456789+-*/. ", return None
    # 3. After loop, if len(stack) > 0 or text.strip() == "", return None
    # 4. Inside try: return round(float(eval(text)), 2)
    #    Inside except Exception: return None
    return None


# 2. FILE LOAD & SAVE
def load():
    # TODO:
    # 1. Create empty list: rows = []
    # 2. Inside try:
    #    - Open FILE in "r" mode with encoding="utf-8" using 'with'
    #    - Create reader = csv.reader(f) and skip header with next(reader)
    #    - Loop r in reader: if len(r) == 4, append dict:
    #      {"Day": int(r[0]), "Category": r[1], "Note": r[2], "Amount": float(r[3])}
    # 3. Inside except Exception: pass
    # 4. Return rows
    return []


def save():
    # TODO:
    # 1. Open FILE in "w" mode with newline="" and encoding="utf-8" using 'with'
    # 2. Create w = csv.writer(f)
    # 3. Write header row: ["Day", "Category", "Note", "Amount"]
    # 4. Loop x in S.data and write:
    #    [x["Day"], x["Category"], x["Note"], x["Amount"]]
    pass


def load_budget():
    # TODO:
    # 1. Inside try:
    #    - Open B_FILE in "r" mode using 'with'
    #    - Split text by "," into m, d and return int(m), int(d)
    # 2. Inside except Exception: return 15000, 500
    return 15000, 500


def save_budget(m, d):
    # TODO:
    # 1. Open B_FILE in "w" mode using 'with'
    # 2. Write f"{m},{d}" into the file
    pass


# 3. ADD, UNDO & REDO
def add(day, cat, note, amt):
    # TODO:
    # 1. If note == "", set note = "General"
    # 2. Append {"Day": day, "Category": cat, "Note": note, "Amount": amt} to S.data
    # 3. Clear S.redo using .clear()
    # 4. Call save()
    pass


def undo():
    # TODO:
    # 1. If len(S.data) > 0:
    #    - Pop last item from S.data and append it to S.redo
    #    - Call save()
    pass


def redo():
    # TODO:
    # 1. If len(S.redo) > 0:
    #    - Pop last item from S.redo and append it to S.data
    #    - Call save()
    pass


# 4. TOTALS & GRAPHS
def total(day=0):
    # TODO:
    # 1. Set ans = 0
    # 2. Loop x in S.data:
    #    - If day == 0 or x["Day"] == day: add x["Amount"] to ans
    # 3. Return round(ans)
    return 0


def day_graph():
    # TODO:
    # 1. Create empty dict: days = {}
    # 2. Loop d in range(1, 32): set days[str(d).zfill(2)] = 0
    # 3. Loop x in S.data:
    #    - key = str(x["Day"]).zfill(2)
    #    - Add x["Amount"] to days[key]
    # 4. Return days
    return {}


def cat_graph():
    # TODO:
    # 1. Create empty dict: cats = {}
    # 2. Loop x in S.data:
    #    - c = x["Category"]
    #    - cats[c] = cats.get(c, 0) + x["Amount"]
    # 3. Return cats
    return {}


# 5. START APP & MEMORY
theme.apply()
if "data" not in S:
    S.data = load()
    S.redo = deque()
    S.month, S.daily = load_budget()

# 6. HEADER & BUDGET POPUP
c1, c2, c3, c4 = st.columns([4, 2, 1, 1], vertical_alignment="center")
c1.title("💳 EXPENSE TRACKER")

with c2.popover("✏️ Edit Budget"):
    m = st.number_input("Monthly Budget (₹)", min_value=500, value=S.month, step=500)
    d = st.number_input("Daily Limit (₹)", min_value=50, value=S.daily, step=50)
    st.caption(f"Tip: ₹{m} ÷ 31 ≈ ₹{m // 31}/day")
    if st.button("💾 Save", type="primary"):
        S.month, S.daily = m, d
        save_budget(m, d)
        st.rerun()

if c3.button("⏪ Undo"):
    undo()
    st.rerun()

if c4.button("⏩ Redo"):
    redo()
    st.rerun()

# 7. TOP 4 CARDS & PROGRESS BAR
spent = total()
left_amt = S.month - spent

m1, m2, m3, m4 = st.columns(4)
m1.metric("💰 Monthly Budget", f"₹{S.month}")
m2.metric("📅 Daily Limit", f"₹{S.daily}")
m3.metric("💸 Total Spent", f"₹{spent}")
m4.metric("🟢 Remaining", f"₹{left_amt}")

bar = min(spent / S.month, 1.0)
st.progress(bar)

# 8. LEFT FORM & RIGHT GRAPHS
left, right = st.columns([1, 1.3], gap="large")

with left:
    st.subheader("➕ Quick Add Expense")
    today = datetime.date.today().day
    day = st.selectbox("Select Day (1 to 31)", list(range(1, 32)), index=today - 1)
    d_spent = total(day)

    if d_spent > S.daily:
        st.warning(f"⚠️ Day {day} Spent: ₹{d_spent} (Over ₹{S.daily} limit!)")
    else:
        st.info(f"✅ Day {day} Spent: ₹{d_spent} / ₹{S.daily}")

    amt = st.text_input("Amount or Math (₹)", placeholder="e.g. 250 or (120+80)*2")
    cat = st.selectbox("Category", CATS)
    note = st.text_input("Note", placeholder="e.g. Lunch with friends")

    if st.button("✨ Add Expense", type="primary"):
        val = calc(amt)
        if val and val > 0:
            add(day, cat, note, val)
            st.rerun()
        else:
            st.error("Invalid amount or brackets!")

with right:
    st.subheader("📈 Monthly Analytics")
    t1, t2 = st.tabs(["📅 31-Day Graph", "📊 By Category"])
    with t1:
        dg = day_graph()
        if len(dg) > 0:
            st.bar_chart(dg, color="#38BDF8", height=230)
        else:
            st.info("Add an expense to see the 31-Day Graph!")
    with t2:
        cg = cat_graph()
        if len(cg) > 0:
            st.bar_chart(cg, color="#38BDF8", height=230)
        else:
            st.info("Add an expense to see category spending!")

    st.subheader("📜 Recent Transactions")
    if len(S.data) > 0:
        st.dataframe(S.data[::-1], use_container_width=True, hide_index=True, height=180)
        try:
            with open(FILE, "rb") as f:
                st.download_button("⬇️ Export CSV", f, FILE)
        except FileNotFoundError:
            pass
    else:
        st.caption("No expenses yet. Add your first expense!")