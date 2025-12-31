# Movie Recommender API

A simple FastAPI-based movie recommendation service powered by Google's Gemini AI.

## Overview

This API accepts a movie you like and returns 5 AI-generated movie recommendations based on your preference.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Google AI API Key

Make sure you have your Google AI API key configured. You can set it as an environment variable:

```bash
export GOOGLE_API_KEY="your-api-key-here"
```

## Running the API

Start the FastAPI server with uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### GET `/`
Health check endpoint to verify the API is running.

**Example:**
```bash
curl http://localhost:8000/
```

### GET `/recommend`
Get movie recommendations based on a movie you like.

**Parameters:**
- `movie` (required): The name of the movie you enjoy

**Example:**
```bash
curl "http://localhost:8000/recommend?movie=Space%20Odyssey%202001"
```

Or open in your browser:
```
http://localhost:8000/recommend?movie=Space Odyssey 2001
```

**Response:**
```json
{
  "input_movie": "Space Odyssey 2001",
  "recommendations": "Based on your love for 2001: A Space Odyssey..."
}
```

## Interactive API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
movie-recommender/
├── main.py              # FastAPI application
├── movie.py             # Movie recommendation logic
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Configuration

The AI model is configured in `movie.py` with the following settings:
- Model: `gemini-2.5-flash-lite`
- Temperature: 1.0 (creative)
- Max output tokens: 500
- Safety settings: Block hate speech and dangerous content

## Teaching Notes

This is a minimal FastAPI implementation designed for teaching purposes. Key concepts demonstrated:
- Simple GET endpoint with query parameters
- Integration with external AI API
- Basic error handling
- Auto-generated API documentation
- Clean separation of concerns (API layer vs. business logic)
