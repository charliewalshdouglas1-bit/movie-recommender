# Import FastAPI framework and Query parameter validator
from fastapi import FastAPI, Query
# Import our recommendation function from movie.py
from movie import get_movie_recommendations

# Create the FastAPI application instance
# This object will handle all our HTTP requests and responses
app = FastAPI(
    title="Charlie's Movie Recommender API",  # Shows up in the auto-generated docs
    description="A simple API that recommends movies based on your preferences using AI",
    version="1.0.0"  # API version number
)

# Define a GET endpoint at the root path "/"
# This is a simple health check to verify the API is running
@app.get("/")  # The @ symbol is a decorator - it registers the function below as the handler for GET requests to "/"
def read_root():
    """
    Health check endpoint - returns basic API info.
    
    You can visit http://localhost:8000/ to see this response.
    """
    return {
        "status": "running very well",
        "message": "Movie Recommender API is live!",
        "endpoints": {
            "recommend": "/recommend?movie=<movie_name>"
        }
    }


# Define a GET endpoint at "/recommend"
# The @app.get decorator tells FastAPI this function handles GET requests
@app.get("/recommend")
def recommend_movies(
    # Query parameter: extracts "movie" from the URL query string
    # The "..." means it's required (will return error if missing)
    # FastAPI automatically validates and converts this parameter
    movie: str = Query(..., description="The movie you like", example="Space Odyssey 2001")
):
    """
    Get movie recommendations based on a movie you like.
    
    This endpoint calls our AI model to generate personalized recommendations.
    
    Parameters:
    - **movie**: The name of the movie you enjoy (e.g., "Space Odyssey 2001")
    
    Returns:
    - JSON response with your input movie and AI-generated recommendations
    
    Example usage:
    http://localhost:8000/recommend?movie=The Matrix
    """
    try:
        # Call our recommendation function from movie.py
        # This makes the actual API call to Google's Gemini AI
        recommendations = get_movie_recommendations(movie)
        
        # Return a JSON response with the results
        # FastAPI automatically converts this dict to JSON
        return {
            "input_movie": movie,
            "recommendations": recommendations
        }
    except Exception as e:
        # If anything goes wrong (API error, network issue, etc.)
        # return an error response instead of crashing
        return {
            "error": "Failed to generate recommendations",
            "details": str(e)
        }
