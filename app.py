import streamlit as st

import config
from llm import generate_answer
from rag import Retriever

st.set_page_config(page_title="ShopEasy Support", page_icon="🛒")
st.title("🛒 ShopEasy Customer Support")
st.caption("Ask about delivery, payments, returns, warranty, loyalty or our store.")


@st.cache_resource(show_spinner="Loading shop documents...")
def load_retriever():
    return Retriever()


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"].replace("$", "\\$"))
        if message["role"] == "assistant":
            st.caption("Source: " + (", ".join(message["sources"]) or "none"))


retriever = load_retriever()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question...", max_chars=500)

if question:
    user_message = {"role": "user", "content": question}
    show(user_message)

    answer, sources = config.NOT_FOUND, []
    try:
        chunks = retriever.search(question)
        if chunks:
            with st.spinner("Checking our policies..."):
                answer = generate_answer(question, chunks)
            not_found = "couldn't find in the shop" in answer.lower().replace("’", "'")
            if not not_found:
                sources = list(dict.fromkeys(c["source"] for c in chunks))
    except Exception as error:
        print("Error:", error)   # visible in Streamlit logs only
        st.error("Sorry, something went wrong. Please try again in a minute.")
    else:
        reply = {"role": "assistant", "content": answer, "sources": sources}
        show(reply)
        st.session_state.messages += [user_message, reply]
