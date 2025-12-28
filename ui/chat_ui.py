import streamlit as st

def chat_interface(chain):
    st.subheader("Ask Questions About the Paper")

    query = st.text_input("Enter your question")

    if query:
        result = chain(query)
        st.write("### Answer")
        st.write(result["result"])

        with st.expander("Sources"):
            for doc in result["source_documents"]:
                st.write(doc.metadata)
