from app.services.ai_provider import generate_response

response = generate_response(
    "Say Hello"
)

print(response)