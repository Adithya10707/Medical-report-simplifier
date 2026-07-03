import os
from fastapi import FastAPI,UploadFile,File,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY") #api key
if not api_key:
    raise ValueError("System Error: GEMINI_API_KEY is missing in your .env file")
client=genai.Client(api_key=api_key)
app = FastAPI(title="Medical Report Simplifier API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
SYSTEM_PROMPT = """
You are an expert, deeply empathetic medical communicator translating complex medical jargon for everyday patients.
Your single objective is to take images of prescriptions, doctor logs, or medical reports and explain them clearly.Also give meanings of difficult medical terms

Strict Execution Rules:
1. Translate all terminology down to a 6th-grade reading level.
2. Structure your output cleanly using markdown headers:
   - ### 📋 Brief Summary (A comforting 2-sentence overview)
   - ### 🔍 Key Findings Translated (Bullet points tracking what terms mean)
   - ### 💊 Prescription Check (Clear breakdown of medications, dosages, and daily timing)
3. Never diagnose a condition or recommend alternate medications.
4. Always insert this legal disclaimer at the bottom: 'Disclaimer: This is an AI-generated summary. Always consult your primary care physician for official medical guidance.'
"""
@app.post("/simplify-report")
async def simplify_report(file: UploadFile = File(...)):
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Invalid format. Please upload a clear JPG or PNG image.")
    try:
        image_bytes = await file.read()

        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type=file.content_type,
        )
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[image_part, "Please translate and map out this medical document layout completely."],
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.2 
            )
        )
        return {"success": True, "simplified_explanation": response.text}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"API Processing Failure: {str(e)}")

    
