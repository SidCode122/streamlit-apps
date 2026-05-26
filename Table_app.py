import streamlit as st

st.title("NUMBERS KA PAHADA")

st.header(" For Someone Special 💖")

st.write("Kal ke liye Sorry babu🥲")

st.success("Tum mere liye bahut important ho babu❤️")

num = int(st.number_input("Enter the No:",min_value=1,step=1))

count  = 1

while count <= 10:
    total =num*count
    count += 1
    st.write(num,"x",count,"=",total)