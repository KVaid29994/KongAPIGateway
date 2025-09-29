from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
import uuid
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Create FastAPI app instance
app = FastAPI(
    title="Kong Test API",
    description="Simple FastAPI endpoints for testing Kong Gateway with OpenAI integration",
    version="1.0.0"
)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Pydantic models
class ChatRequest(BaseModel):
    message: str
    model: Optional[str] = "gpt-3.5-turbo"
    max_tokens: Optional[int] = 150
    temperature: Optional[float] = 0.7

class ChatResponse(BaseModel):
    response: str
    model: str
    tokens_used: int
    timestamp: datetime

class ConversationRequest(BaseModel):
    messages: List[dict]
    model: Optional[str] = "gpt-3.5-turbo"
    max_tokens: Optional[int] = 150
    temperature: Optional[float] = 0.7

# Root endpoint
@app.get("/hello")
async def root():
    """Root endpoint with welcome message"""
    return {
        "message": "Welcome to Kong Test API! 🚀",
        "time": datetime.now()
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "API is running!",
        "openai_configured": bool(os.getenv("OPENAI_API_KEY")),
        "timestamp": datetime.now()
    }

# Simple chat endpoint
@app.post("/chat", response_model=ChatResponse)
async def chat_with_openai(request: ChatRequest):
    """
    Simple chat endpoint that sends a message to OpenAI and returns the response
    """
    try:
        # Check if OpenAI API key is configured
        if not os.getenv("OPENAI_API_KEY"):
            raise HTTPException(
                status_code=500, 
                detail="OpenAI API key not configured. Please set OPENAI_API_KEY in your .env file."
            )

        # Make request to OpenAI
        response = client.chat.completions.create(
            model=request.model,
            messages=[
                {"role": "user", "content": request.message}
            ],
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )

        # Extract response data
        ai_response = response.choices[0].message.content
        tokens_used = response.usage.total_tokens

        return ChatResponse(
            response=ai_response,
            model=request.model,
            tokens_used=tokens_used,
            timestamp=datetime.now()
        )

    except Exception as e:
        # Handle various OpenAI errors
        error_message = str(e)
        if "authentication" in error_message.lower():
            raise HTTPException(status_code=401, detail="Invalid OpenAI API key")
        elif "rate limit" in error_message.lower():
            raise HTTPException(status_code=429, detail="OpenAI rate limit exceeded")
        elif "api" in error_message.lower():
            raise HTTPException(status_code=500, detail=f"OpenAI API error: {error_message}")
        else:
            raise HTTPException(status_code=500, detail=f"Unexpected error: {error_message}")

# Conversation endpoint (supports multiple messages)
@app.post("/conversation", response_model=ChatResponse)
async def conversation_with_openai(request: ConversationRequest):
    """
    Conversation endpoint that supports multiple messages for context
    """
    try:
        # Check if OpenAI API key is configured
        if not os.getenv("OPENAI_API_KEY"):
            raise HTTPException(
                status_code=500, 
                detail="OpenAI API key not configured. Please set OPENAI_API_KEY in your .env file."
            )

        # Make request to OpenAI with conversation history
        response = client.chat.completions.create(
            model=request.model,
            messages=request.messages,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )

        # Extract response data
        ai_response = response.choices[0].message.content
        tokens_used = response.usage.total_tokens

        return ChatResponse(
            response=ai_response,
            model=request.model,
            tokens_used=tokens_used,
            timestamp=datetime.now()
        )

    except Exception as e:
        error_message = str(e)
        if "authentication" in error_message.lower():
            raise HTTPException(status_code=401, detail="Invalid OpenAI API key")
        elif "rate limit" in error_message.lower():
            raise HTTPException(status_code=429, detail="OpenAI rate limit exceeded")
        else:
            raise HTTPException(status_code=500, detail=f"Error: {error_message}")

# Quick ask endpoint for simple questions
@app.get("/ask/{question}")
async def quick_ask(question: str, model: str = "gpt-3.5-turbo"):
    """
    Quick ask endpoint - pass question as URL parameter
    """
    try:
        if not os.getenv("OPENAI_API_KEY"):
            raise HTTPException(
                status_code=500, 
                detail="OpenAI API key not configured"
            )

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": question}
            ],
            max_tokens=100,
            temperature=0.7
        )

        return {
            "question": question,
            "answer": response.choices[0].message.content,
            "model": model,
            "timestamp": datetime.now()
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

# Get available models endpoint
@app.get("/models")
async def get_available_models():
    """
    Get list of available OpenAI models
    """
    try:
        if not os.getenv("OPENAI_API_KEY"):
            raise HTTPException(
                status_code=500, 
                detail="OpenAI API key not configured"
            )

        models = client.models.list()
        model_names = [model.id for model in models.data if 'gpt' in model.id]
        
        return {
            "available_models": sorted(model_names),
            "recommended": ["gpt-3.5-turbo", "gpt-4"],
            "timestamp": datetime.now()
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching models: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)