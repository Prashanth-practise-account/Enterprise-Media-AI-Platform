from fastapi import APIRouter,UploadFile,File,Form,HTTPException
from pydantic import BaseModel
from typing import Optional,List

router = APIRouter()

@router.post('/upload-vedio')
def upload_video(file:UploadFile):
    