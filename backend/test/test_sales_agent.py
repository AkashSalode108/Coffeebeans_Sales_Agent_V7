import pytest
from backend.services.sales_agent import SalesVoiceAgent

def test_agent_response(monkeypatch):
    class DummyResponse:
        choices = [{"message": {"content": "Hello, I can help you!"}}]

    monkeypatch.setattr("openai.ChatCompletion.create", lambda **kwargs: DummyResponse())

    agent = SalesVoiceAgent(api_key="fake-key")
    response = agent.get_response("Hi")
    assert response == "Hello, I can help you!"
