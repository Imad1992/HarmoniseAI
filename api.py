from fastapi import FastAPI
from pydantic import BaseModel, Field
from engine import match
app=FastAPI(title='HarmoniseAI')
class Request(BaseModel):
    left:list[str]=Field(min_length=1,max_length=100)
    right:list[str]=Field(min_length=1,max_length=100)
    threshold:float=Field(default=.65,ge=0,le=1)
@app.get('/health')
def health(): return {'status':'ok'}
@app.post('/match')
def compare(req:Request): return match(req.left,req.right,req.threshold)
