import streamlit as st

st.set_page_config(page_title="ZERO AI", page_icon="🤖")

st.title("🤖 ZERO AI")
st.subheader("Your YouTube Channel Assistant")

st.write("Welcome to ZERO AI!")

st.info("Connect your YouTube channel to get started.")

st.write("Channel: ZEROBOXx")

st.warning("No video will be published without your permission.")

if st.button("Analyze My Channel"):
    st.success("ZERO AI is ready for YouTube integration!")
