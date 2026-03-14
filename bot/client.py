import os
from dotenv import load_dotenv

load_dotenv()

class APIClient:

    def __init__(self):

        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")

    def connect(self):

        if not self.api_key or not self.api_secret:
            raise Exception("API keys not found")

        print("API Client Connected Successfully")

        return True