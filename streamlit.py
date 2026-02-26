import streamlit as st
st.set_page_config(page_title = "simple store" , page_icon = "🎮")
st.title("Welcome!Browse our eclusive product")
st.divider()
product=[{"name":"playstation" , "price":"85000$" , "image":"C:/Users/HP/Desktop/photo_2026-02-17_14-47-48.jpg"}]

if "cart" not in st.session_state:
    st.session_state.cart =[]
st.image(product[0] ['image'])
st.subheader(product[0] ['name'])
st.info(product[0]["price"])
if st.button(f'buy {product[0]["name"]}') :
    st.session_state.cart.append({"name":product[0]["name"],"price":product[0]["price"]})
    st.success(f'added {product[0]["name"]}')












