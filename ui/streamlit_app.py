import streamlit as st
import requests

st.title("Advanced Document RAG System")

st.markdown("Ask questions about your documents!")

query = st.text_input("Enter your question:")

if st.button("Ask"):
    if query:
        with st.spinner("Searching documents..."):
            try:
                response = requests.post("http://localhost:8001/api/v1/query", json={"query": query})
                if response.status_code == 200:
                    answer = response.json()["answer"]
                    st.success("Answer:")
                    st.write(answer)
                else:
                    st.error(f"Error: {response.status_code}")
            except Exception as e:
                st.error(f"Failed to connect to API: {str(e)}")
    else:
        st.warning("Please enter a question.")