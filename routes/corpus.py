from fastapi import (
    APIRouter,
    Request,
    Depends,
    Response,
    File, 
    UploadFile, 
    HTTPException,
    status)

from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import ( 
    and_, 
    or_, 
    func,
    not_)

import os, shutil
from typing import List
from database.db import get_db
from datetime import datetime
from schemas.corpus import CorpusResponseSchema,CorpusCreationSchema,CorpusListResponseSchema
from services.corpus import get_all_corpus_service,create_corpus_sentiment_analysis_service



#!MEDIA_DIRECTORY
UPLOAD_DIR = "media/images"
MEDIA_DIR = "media/images"   # adjust if needed
os.makedirs(UPLOAD_DIR, exist_ok=True)



#!CUSTOMER_ROUTER
corpus_router = APIRouter(
    prefix="/corpus",
    tags=["Corpus APIS"]
)



#!GET_ALL_CORPUS=================================================================>
@corpus_router.get("/get-all-summaries", 
                     response_model=CorpusListResponseSchema)
def get_corpus_list(response:Response,
                        db:Session=Depends(get_db),
                        limit:int=10,offset:int=0,
                        ):
    try:
        corpus_details=get_all_corpus_service(db=db,limit=limit,offset=offset)
        response.status_code=corpus_details["status"]
        return {
            "data":corpus_details["data"],
            "msg":corpus_details["msg"]
               }
    except Exception as e:
        raise HTTPException(
             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
             detail=f"Error fetching customers: {e}"
        )
     


#!CREATE_CORPUS_SENTIMENT_ANALYSIS=============================================================>
@corpus_router.post("/create-corpus-sentiment-analysis", 
                     response_model=CorpusListResponseSchema)
async def create_corpus_sentiment_analysis(corpus:CorpusCreationSchema, 
                              response:Response,
                              db:Session=Depends(get_db),
                              ):
    try:
        corpus_details=create_corpus_sentiment_analysis_service(db=db,corpus=corpus)
        response.status_code=corpus_details["status"]
        return {
            "data":corpus_details["data"],
            "msg":corpus_details["msg"]
               }
    except Exception as e:
        raise HTTPException(
             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
             detail=f"Error fetching customers: {e}"
        )
     


