import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Kitchen Cafe",
    page_icon="🍽️",
    layout="centered",
)

# --- HEADER ---
st.title("🍽️ Kitchen Cafe")
st.markdown("Welcome to **Kitchen Cafe**! Select your delicious meals below and place your order.")

# --- MENU DATA ---
menu = {
    "Margherita Pizza": {"price": 8.99, "image": "https://i.imgur.com/U4P6X0M.jpg"},
    "Veggie Burger": {"price": 6.50, "image": "https://i.imgur.com/qZ9H7J6.jpg"},
    "Caesar Salad": {"price": 5.99, "image": "https://i.imgur.com/R0Q7Xef.jpg"},
    "Spaghetti Bolognese": {"price": 10.50, "image": "https://i.imgur.com/qF8z1I4.jpg"},
    "Chocolate Cake": {"price": 4.50, "image": "https://i.imgur.com/ETzS9uP.jpg"},
    "Coffee": {"price": 2.99, "image": "https://i.imgur.com/W6qzK3Z.jpg"},
}

# --- ORDER SELECTION ---
st.header("Menu")
order = {}

for item, details in menu.items():
    with st.container():
        cols = st.columns([1, 2])
        with cols[0]:
            st.image(details["image"], width=120)
        with cols[1]:
            st.subheader(item)
            st.write(f"Price: ${details['price']}")
            qty = st.number_input(f"Quantity for {item}", min_value=0, max_value=10, value=0, key=item)
            if qty > 0:
                order[item] = {"quantity": qty, "price": details["price"]}

# --- ORDER SUMMARY ---
if order:
    st.header("🛒 Your Order")
    total = 0
    for item, details in order.items():
        item_total = details["quantity"] * details["price"]
        st.write(f"{item} x {details['quantity']} = ${item_total:.2f}")
        total += item_total
    st.subheader(f"Total: ${total:.2f}")

    # PLACE ORDER BUTTON
    if st.button("Place Order"):
        st.success("✅ Your order has been placed successfully! Enjoy your meal!")
        st.balloons()
else:
    st.info("Please select items from the menu to place an order.")