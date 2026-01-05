from pydantic import BaseModel,Field,field_validator,EmailStr
from typing import Optional,List
from datetime import datetime,date





#!CUSTOMER_CREMATION_SCHEMA
class CorpusCreationSchema(BaseModel):

    title: str = Field(..., min_length=2, max_length=50)
    text_content: str = Field(..., min_length=10, max_length=100000)




#!CUSTOMER_RESPONSE_SCHEMA
class CorpusResponseSchema(BaseModel):
    id:int
    sentiment: Optional[str] = None 
    text_content: str = Field(..., min_length=10, max_length=100000)
    text_size: Optional[int] = None




#!CUSTOMER_LIST_SCHEMA
class CorpusListResponseSchema(BaseModel):
    #!how data is caught and shown per final output json view
    data: Optional[List[CorpusResponseSchema]]=[]
    msg:Optional[str]="No data found"