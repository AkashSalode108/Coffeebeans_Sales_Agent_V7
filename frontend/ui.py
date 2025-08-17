import streamlit as st
from backend.services.sales_agent import SalesVoiceAgent

def app_ui(api_key=None):
    st.title("☕ CoffeeBeans Interactive Sales Agent")
    st.image("assets/coffee_beans_logo.png", width=200)

    if api_key is None:
        api_key = st.text_input("Enter OpenAI API Key", type="password")

    if "agent" not in st.session_state:
        st.session_state.agent = None

    if api_key and st.session_state.agent is None:
        st.session_state.agent = SalesVoiceAgent(api_key=api_key)

    if st.session_state.agent:
        customer_input = st.text_input("Customer says:")
        if st.button("Send"):
            if not customer_input.strip():
                st.warning("Please type a message!")
            else:
                graph = st.session_state.agent.build_conversation_graph()
                state = graph.run({"customer_input": customer_input})
                response = state.get("response", "")
                audio = state.get("audio", None)

                st.info(f"Agent: {response}")
                if audio:
                    st.audio(audio, format="audio/mp3")
