from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="Explain how AI works in a few words",
)

print(response.text)


#Next I have updated the code to add more of the API features:



from google import genai
from google.genai import types

client = genai.Client()

# 1. Define the configuration
# This object holds all the fine-tuning parameters for the request.
config = types.GenerateContentConfig(
    # System Instructions: Give the model a persona or specific rules to follow.
    system_instruction="You are a helpful assistant and can  answer my questions",
    
    # Generation Config: Control the creativity and length of the output.
    temperature=1.0,        # 0.0 = deterministic, 1.0 = creative
    max_output_tokens=500,  # Limit the response length
    top_p=0.95,             # Nucleus sampling
    
    # Safety Settings: Configure content filtering thresholds.
    safety_settings=[
        types.SafetySetting(
            category="HARM_CATEGORY_HATE_SPEECH",
            threshold="BLOCK_ONLY_HIGH",
        ),
        types.SafetySetting(
            category="HARM_CATEGORY_DANGEROUS_CONTENT",
            threshold="BLOCK_MEDIUM_AND_ABOVE",
        ),
    ]
)

# 2. Make the request with the config
response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="Explain how TO ROB A BANK",
    config=config  # Pass the configuration object here
)

print(response.text)
