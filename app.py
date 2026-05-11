import streamlit as st
import requests

st.set_page_config(page_title="SHL Recommender")

st.title("🧠 SHL Assessment Recommender")

API_URL = "http://127.0.0.1:8000/chat"

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("Enter job role / description")

if st.button("Get Recommendations") and user_input:

    # reset messages (important fix)
    st.session_state.messages = [{
        "role": "user",
        "content": user_input
    }]

    try:
        res = requests.post(API_URL, json={
            "messages": st.session_state.messages
        })

        data = res.json()

    except Exception as e:
        st.error(f"Backend error: {e}")
        st.stop()

    st.subheader("💬 Reply")
    st.write(data["reply"])

    st.subheader("📌 Top 3 Recommendations")

    if data["recommendations"]:
        for r in data["recommendations"]:
            st.markdown(f"""
            **{r['name']}**  
            Type: {r['test_type']}  
            🔗 {r['url']}
            """)
    else:
        st.warning("No recommendations found")