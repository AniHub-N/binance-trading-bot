import streamlit as st

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_quantity,
    validate_price,
    ValidationError,
)

st.set_page_config(
    page_title="Binance Futures Testnet Trading Bot",
    page_icon="📈",
    layout="centered"
)

st.title("📈 Binance Futures Testnet Trading Bot")
st.caption("Python Developer Assignment Bonus - Streamlit UI")
st.caption("Connected to Binance Futures Testnet")

# Account Summary
try:
    client = BinanceClient()

    balances = client.get_balance()

    usdt = next(
        (asset for asset in balances if asset["asset"] == "USDT"),
        None
    )

    if usdt:
        col1, col2 = st.columns(2)

        col1.metric(
            "USDT Balance",
            usdt["balance"]
        )

        col2.metric(
            "Available",
            usdt["availableBalance"]
        )

except Exception as e:
    st.error(f"Unable to fetch account information.\n\n{e}")

st.divider()

try:
    open_orders = client.get_open_orders()
    st.metric("Open Orders", len(open_orders))
except Exception:
    st.metric("Open Orders", "N/A")

# Order Form

symbol = st.text_input(
    "Trading Symbol",
    value="BTCUSDT"
)

side = st.selectbox(
    "Side",
    ["BUY", "SELL"]
)

order_type = st.selectbox(
    "Order Type",
    ["MARKET", "LIMIT"]
)

quantity = st.number_input(
    "Quantity",
    min_value=0.0001,
    value=0.001,
    step=0.001,
    format="%.4f"
)

price = None

if order_type == "LIMIT":
    price = st.number_input(
        "Limit Price",
        min_value=0.01,
        value=70000.0
    )

st.divider()

if st.button("🚀 Place Order", use_container_width=True):

    try:

        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)

        manager = OrderManager()

        if order_type == "MARKET":

            response = manager.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity
            )

        else:

            price = validate_price(price)

            response = manager.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )

        st.success("Order placed successfully!")

        st.subheader("Order Summary")

        st.write(f"**Symbol:** {response.get('symbol')}")
        st.write(f"**Side:** {response.get('side')}")
        st.write(f"**Order Type:** {response.get('type')}")
        st.write(f"**Status:** {response.get('status')}")
        st.write(f"**Order ID:** {response.get('orderId')}")
        st.write(f"**Executed Qty:** {response.get('executedQty')}")

        avg_price = response.get("avgPrice") or response.get("price")

        st.write(f"**Average Price:** {avg_price}")

        st.json(response)

    except ValidationError as e:
        st.error(f"Validation Error: {e}")

    except Exception as e:
        st.error(str(e))