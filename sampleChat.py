import os;
import langchain_groq as groq
from langchain_groq import ChatGroq
import streamlit as st

os.environ["GROQ_API_KEY"] = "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"


st.set_page_config(page_title=" Chat ", page_icon="🗪",layout="centered")
st.title("LangChain Groq Chat Example")
chat_history = st.session_state.get("chat_history", [])


for message in chat_history:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    else:
        st.chat_message("assistant").write(message["content"])
chat = ChatGroq(

    model="llama-3.3-70b-versatile",
    temperature=0.7,
)

user_input = st.chat_input("You: ", key="input")

if user_input:
    st.chat_message("user").write(user_input)
    chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("assistant"):
            # Build a single messages list (system prompt + conversation history)
            messages = [{"role": "system", "content": "You are a chatbot "}] + chat_history
            try:
                response = chat.invoke(messages)
                # Support different response shapes: object with .content, or dict
                content = None
                if hasattr(response, "content"):
                    content = response.content
                elif isinstance(response, dict):
                    content = response.get("content")
                if content is None:
                    content = str(response)
                st.write(content)
                chat_history.append({"role": "assistant", "content": content})
            except Exception as e:
                st.error(f"Chat error: {e}")
                chat_history.append({"role": "assistant", "content": f"Error: {e}"})
    st.session_state["chat_history"] = chat_history

#response = chat.invoke([
#    {"role": "system", "content": "You are a helpful assistant."},
#    {"role": "user", "content": "Explain the theory of relativity in simple terms."}])
#print(response.content) 