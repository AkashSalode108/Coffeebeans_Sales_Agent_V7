from dotenv import load_dotenv
import os
from frontend.ui import app_ui

# Load .env file
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def main():
    app_ui(api_key=OPENAI_API_KEY)

if __name__ == "__main__":
    main()
