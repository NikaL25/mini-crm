from pydantic import BaseModel
from typing import List, Optional

class OperatorBase(BaseModel):
    name: str
    active: bool = True
    load_limit: int = 5

class OperatorCreate(OperatorBase):
    pass

class OperatorRead(OperatorBase):
    id: int
    class Config:
        orm_mode = True

class SourceBase(BaseModel):
    name: str

class SourceCreate(SourceBase):
    pass

class SourceRead(SourceBase):
    id: int
    class Config:
        orm_mode = True

class OperatorSourceCreate(BaseModel):
    operator_id: int
    weight: int

class LeadBase(BaseModel):
    external_id: str

class LeadCreate(LeadBase):
    pass

class LeadRead(LeadBase):
    id: int
    class Config:
        orm_mode = True

class ContactCreate(BaseModel):
    external_id: str
    source_id: int
    payload: Optional[str]

class ContactRead(BaseModel):
    id: int
    lead_id: int
    source_id: int
    operator_id: Optional[int]
    payload: Optional[str]
