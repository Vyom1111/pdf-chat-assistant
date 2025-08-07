from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import uuid
from chat import get_assistant

app = FastAPI()
UPLOAD_DIR = "docs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

session_map = {}

@app.post("/upload/")
async def upload_pdf(file: UploadFile):
    filename = f"{uuid.uuid4()}.pdf"
    path = os.path.join(UPLOAD_DIR, filename)
    
    with open(path, "wb") as f:
        f.write(await file.read())

    session_id = str(uuid.uuid4())
    session_map[session_id] = path

    return {"session_id": session_id, "message": "PDF uploaded and loaded."}

@app.post("/url/")
async def load_pdf_url(url: str = Form(...)):
    session_id = str(uuid.uuid4())
    session_map[session_id] = url
    return {"session_id": session_id, "message": "PDF from URL loaded."}

@app.post("/chat/")
async def chat(session_id: str = Form(...), query: str = Form(...), user: str = Form("user")):
    if session_id not in session_map:
        return JSONResponse(status_code=404, content={"error": "Session not found"})

    pdf_source = session_map[session_id]
    assistant = get_assistant(pdf_source, user=user, session_id=session_id)
    response = assistant.chat(query)
    return {"response": response}
