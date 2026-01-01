from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

REPLICATE_API_TOKEN = "r8_XTfFTvOYZpcufIp6Blv5DnIzbXgFTiv3Ss4fn"

class VideoRequest(BaseModel):
    text: str

@app.post("/api/text-to-video")
def text_to_video(data: VideoRequest):
    response = requests.post(
        "https://api.replicate.com/v1/predictions",
        headers={
            "Authorization": f"Token {REPLICATE_API_TOKEN}",
            "Content-Type": "application/json"
        },
        json={
            "version": "MODEL_VERSION_ID",
            "input": {
                "prompt": data.text
            }
        }
    )

    return response.json()
