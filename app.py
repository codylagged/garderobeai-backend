from fastapi import FastAPI, File, UploadFile, Form
from model.classifier import classify_clothing
from model.color_detector import detect_color
from model.recommender import recommend_outfit
from utils.image_processing import read_image

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend Running"}

@app.post("/analyze/")
async def analyze(
    file: UploadFile = File(...),
    occasion: str = Form(...),
    skin_tone: str = Form(...)
):
    image = await file.read()
    img = read_image(image)

    clothing_type = classify_clothing(img)
    color = detect_color(img)

    recommendation = recommend_outfit(
        clothing_type,
        color,
        occasion,
        skin_tone
    )

    return {
        "clothing_type": clothing_type,
        "color": color,
        "recommendation": recommendation
    }