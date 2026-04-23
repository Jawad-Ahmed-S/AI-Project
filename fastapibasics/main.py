from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from note_services import addNote , getNotes
from llm_service import get_ai_response
app = FastAPI()

# class addNoteClass(BaseModel):
#     text :str

# class queryNoteClass(BaseModel):
#     text :str

@app.post("/ask")
def askAi(query:str):
    contextNotes = getNotes(query)
    
    answer = get_ai_response(query,contextNotes)
    return {"answer":answer}

@app.post("/addNote")
def addNoteApi(text:str):
    addNote(text)
    return {"status","Node Added"}

@app.post("/queryNote")
def queryNoteApi(text:str):
    results = getNotes(text)
    return {"results":results}