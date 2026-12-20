from app.config import settings

# print(f"AWS Access Key ID: {settings.aws_access_key_id}")

# from app.db import init

# init()

from app.services.llm import respond
response = respond("You are a helpful assistant.", "What is the capital of France?")
print(response)
