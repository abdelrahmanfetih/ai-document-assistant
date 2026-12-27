import requests
import streamlit as st

st.title("Advanced Document RAG System")

st.markdown("Ask questions about your documents!")

query = st.text_input("Enter your question:")

if st.button("Ask"):
    if query:
        with st.spinner("Searching documents..."):
            try:
                response = requests.post(
                    "http://localhost:8001/api/v1/query", json={"query": query}
                )
                if response.status_code == 200:
                    answer = response.json()["answer"]
                    st.success("Answer:")
                    st.write(answer)
                else:
                    st.error(f"Error: {response.status_code}")
            except requests.exceptions.RequestException as e:
                st.error(f"Failed to connect to API: {e!s}")
    else:
        st.warning("Please enter a question.")
