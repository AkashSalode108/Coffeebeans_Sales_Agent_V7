☕ CoffeeBeans Sales Voice Agent — Documentation
1️⃣ Project Overview

The CoffeeBeans Sales Voice Agent is a Streamlit-based AI assistant that interacts with potential clients to promote CoffeeBeans services.
It leverages:

LangGraph for state-driven conversation flows

OpenAI API for natural language understanding

LangChain for agent orchestration

2️⃣ Features

Handles customer questions dynamically during calls.

Fully modular backend (backend/services).

Interactive frontend with Streamlit (frontend/ui.py).

Supports audio input/output for future extensions.

Unit tests included for sales logic (tests/).

3️⃣ Project Structure
Coffeebeans_Sales_Agent/
├── app.py                 # Main Streamlit entry point
├── .env                   # Environment variables (OpenAI API key)
├── requirements.txt       # Python dependencies
├── README.md              # Setup and overview
├── backend/
│   └── services/
│       ├── audio_utils.py
│       └── sales_agent.py
├── frontend/
│   └── ui.py
└── tests/
    └── test_sales_agent.py

4️⃣ Setup Instructions
4.1 Create Virtual Environment
python -m venv voice_bot_venv
# Windows
voice_bot_venv\Scripts\activate
# Mac/Linux
source voice_bot_venv/bin/activate

4.2 Install Dependencies
pip install -r requirements.txt

4.3 Add .env file
OPENAI_API_KEY=your_openai_api_key_here

5️⃣ Run the App
streamlit run app.py


Open in browser: http://localhost:8501

6️⃣ Run Tests
pytest tests/ -v

7️⃣ Dependencies & Versions
Package	Version
streamlit	1.37.1
openai	1.40.6
langgraph	0.2.15
langchain-core	0.2.27
python-dotenv	1.0.1
8️⃣ Future Improvements

Add TTS/STT for voice calls

Connect with Twilio for real phone calls

Expand conversation graph for objections handling

Logging and analytics for performance tracking

9️⃣ Notes

.env file and voice_bot_venv/ should not be uploaded to GitHub.

Code is modular: backend and frontend can be extended independently.

10️⃣ Author

Akash Salode