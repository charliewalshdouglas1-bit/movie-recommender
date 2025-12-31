# Movie Recommendation Logic
# This file contains the core AI functionality for generating movie recommendations

# Import the Google Generative AI SDK
# 'genai' provides the client to interact with Google's AI models
# 'types' provides type definitions for configuration objects
from google import genai
from google.genai import types

# Create a client instance to communicate with Google's AI API
# This client will be reused for all API calls in this module
# Make sure GOOGLE_API_KEY environment variable is set
client = genai.Client()

# 1. Define the configuration
# This object holds all the fine-tuning parameters for the AI request.
# Configuration is separated from the request so it can be reused across multiple calls
config = types.GenerateContentConfig(
    # System Instructions: Give the model a persona or specific rules to follow.
    # This sets the "personality" and behavior of the AI assistant
    system_instruction="You are a helpful assistant and can answer my questions",
    
    # Generation Config: Control the creativity and length of the output.
    temperature=1.0,        # 0.0 = deterministic/focused, 1.0 = creative/diverse
                           # Higher temperature = more random/creative responses
    max_output_tokens=500,  # Limit the response length (tokens ≈ words)
                           # Prevents excessively long responses
    top_p=0.95,             # Nucleus sampling - considers tokens with top 95% probability
                           # Controls diversity by filtering unlikely word choices
    
    # Safety Settings: Configure content filtering thresholds.
    # These settings help prevent the model from generating inappropriate content
    safety_settings=[
        types.SafetySetting(
            category="HARM_CATEGORY_HATE_SPEECH",  # Filter hate speech
            threshold="BLOCK_ONLY_HIGH",           # Only block high-confidence violations
        ),
        types.SafetySetting(
            category="HARM_CATEGORY_DANGEROUS_CONTENT",  # Filter dangerous content
            threshold="BLOCK_MEDIUM_AND_ABOVE",          # Block medium and high severity
        ),
    ]
)

def get_movie_recommendations(movie: str) -> str:
    """
    Get movie recommendations based on a given movie preference.
    
    This function takes a movie title and uses Google's Gemini AI to generate
    personalized recommendations of 5 similar films the user might enjoy.
    
    Args:
        movie: The movie the user likes (e.g., "Space Odyssey 2001")
        
    Returns:
        AI-generated movie recommendations as a string
        
    Raises:
        Exception: If the API call fails (network issues, API errors, etc.)
    """
    # Make the API call to Google's Gemini model
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",  # Lightweight, fast model for quick responses
        # Create the prompt by injecting the user's movie preference
        contents=f"I like {movie}, recommend 5 other films I might like",
        config=config  # Apply the configuration defined above
    )
    # Extract and return just the text content from the response
    # The response object contains metadata, but we only need the generated text
    return response.text

# Example usage when running this file directly
# This block only executes when you run "python movie.py"
# It won't run when this file is imported as a module (e.g., in main.py)
if __name__ == "__main__":
    # Test the function with a sample movie
    recommendations = get_movie_recommendations("Space Odyssey 2001")
    print(recommendations)
