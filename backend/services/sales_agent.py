import openai
import os
from backend.services.audio_utils import TextToSpeech
from langgraph.graph import Graph
# from langgraph.node import Node

class SalesVoiceAgent:
    def __init__(self, api_key: str = None):
        openai.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.tts = TextToSpeech()
        self.history = []

    def get_response(self, customer_input: str) -> str:
        if not customer_input.strip():
            raise ValueError("Customer input cannot be empty.")

        self.history.append({"role": "user", "content": customer_input})
        messages = [{"role": "system", "content": "You are a friendly CoffeeBeans sales agent."}]
        messages.extend(self.history)

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=150
        )
        agent_reply = response.choices[0].message["content"].strip()
        self.history.append({"role": "assistant", "content": agent_reply})
        return agent_reply

    def speak(self, text: str):
        return self.tts.text_to_speech(text)

    def build_conversation_graph(self):
        graph = Graph()

        @graph.node
        def greet_customer(state):
            state["greeting"] = "Hello! How can I assist you today?"
            return state

        @graph.node
        def handle_query(state):
            customer_input = state.get("customer_input", "")
            if customer_input:
                response = self.get_response(customer_input)
                audio = self.speak(response)
                state["response"] = response
                state["audio"] = audio
            return state

        @graph.node
        def end_conversation(state):
            state["goodbye"] = "Thank you for considering CoffeeBeans! Have a great day!"
            return state

        # Connect nodes
        greet_customer.connect(handle_query)
        handle_query.connect(end_conversation)

        return graph
