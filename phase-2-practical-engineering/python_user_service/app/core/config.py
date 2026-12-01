import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "My AI Application")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
MODEL_NAME = os.getenv("MODEL_NAME", "default-model")