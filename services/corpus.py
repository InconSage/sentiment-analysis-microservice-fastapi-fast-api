
from fastapi import (
    APIRouter,
    Request,
    Depends,
    Response,
    File, 
    UploadFile, 
    HTTPException,
    status)
from schemas.corpus import (
    CorpusCreationSchema,
    CorpusListResponseSchema,
    CorpusResponseSchema
    )
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import ( 
    and_, 
    or_, 
    func,
    not_)
from ml_models.model_predict import predict_sentiment
import os, shutil
from typing import List
from database.db import get_db
from models.corpus import Corpus
from datetime import datetime
from sqlalchemy.orm import joinedload



#!MEDIA_DIRECTORY
UPLOAD_DIR = "media/images"
os.makedirs(UPLOAD_DIR, exist_ok=True)



#!GET_CUSTOMER_DETAILS_FUNCTION
#!===========================================================================================
def get_all_corpus_service(db:Session,limit:int=10,offset:int=0):
    try:
        corpus_list=db.query(Corpus).order_by(Corpus.created_at.desc()).limit(limit).offset(offset).all()
        return {
            "data":corpus_list,
            "msg":"Successfully Fetched Customers",
            "status":status.HTTP_200_OK
                }
    except Exception as e:
       return {
            "data":[],
            "msg":f"{e}",
            "status":status.HTTP_500_INTERNAL_SERVER_ERROR
                }





#!CREATE_CUSTOMER_API
#!===========================================================================================
def create_corpus_sentiment_analysis_service(corpus:CorpusCreationSchema,db:Session):
    try:
        sentiment=predict_sentiment(text_content=corpus.text_content)
        title=corpus.title
        text_content=corpus.text_content
        new_corpus=Corpus(
        title=title,
        text_content=text_content,
        sentiment=sentiment,
        text_size=len(text_content)
        )
        db.add(new_corpus)
        db.commit()
        db.refresh(new_corpus)
        return {
            "msg": "Customer Created Successfully",
            "data":[new_corpus],
            "status":status.HTTP_201_CREATED
        }
    except Exception as e:
        return {
            "msg": f"{e}",
            "data":[],
            "status":status.HTTP_500_INTERNAL_SERVER_ERROR
        }
    

