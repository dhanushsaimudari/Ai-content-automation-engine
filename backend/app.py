from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List
from google import genai
from google.genai import types
import os

# --- 1. Define Data Models ---
class TopicRequest(BaseModel):
    topic: str
    niche: str
    duration: int # Target duration in minutes

class Scene(BaseModel):
    timestamp: str = Field(description="The timestamp range for this section, scaled appropriately based on total video length.")
    voiceover: str = Field(description="The complete spoken script text for the narrator/host.")
    visual_prompt: str = Field(description="Detailed prompt for an image/video AI generator to create matching visuals for this scene.")

class VideoContent(BaseModel):
    title: str = Field(description="An incredibly catchy, high-CTR YouTube title optimized for the chosen niche.")
    seo_keywords: str = Field(description="A comma-separated string of highly searchable tags and SEO keywords.")
    script: List[Scene] = Field(description="Chronological breakdown of the video script segments.")

# --- 2. Initialize FastAPI ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Replace with your actual key or use os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key="YOUR_GEMINI_API_KEY_HERE")

# --- 3. Create the API Endpoint ---
@app.post("/generate", response_model=VideoContent)
async def generate_script(request: TopicRequest):
    print(f"Generating a {request.duration}-minute script for Niche: {request.niche}, Topic: {request.topic}")
    
    try:
        # Dynamic system instruction that morphs to match the selected niche
        system_instruction = f"""
        You are a world-class YouTube scriptwriter, producer, and content strategist specializing in the '{request.niche}' niche.
        Your goal is to write a highly engaging script tailored perfectly to the pacing, vocabulary, tone, and visual style expected by the audience of this niche.
        
        RULES:
        1. Script Length pacing: The script must feel complete and naturally fit a {request.duration}-minute video. 
        2. Visual Prompts: Adapt the style (e.g., cinematic, clean tech review graphics, comedic sketch styling, infographics) depending on the selected niche.
        """

        prompt_content = f"Create a comprehensive YouTube video script about the topic: '{request.topic}'. The target video runtime is {request.duration} minutes."

        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt_content,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                response_schema=VideoContent,
                temperature=0.7,
            ),
        )
        
        return response.parsed
        
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))