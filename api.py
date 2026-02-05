from dotenv import load_dotenv, find_dotenv
import os

env_path = find_dotenv()
print("Found .env at:", env_path)

load_dotenv(env_path)

print("OPENAI_API_KEY from env:", os.getenv("OPENAI_API_KEY"))
