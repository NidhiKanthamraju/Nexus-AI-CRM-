from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional

class CustomerIn(BaseModel):
    name: str; email: EmailStr; company: str = "Independent"; phone: str = ""; status: str = "Active"; segment: str = "Growth"; source: str = "Website"
class CustomerOut(CustomerIn):
    id: int; lifetime_value: float; orders_count: int
    model_config = ConfigDict(from_attributes=True)
class LeadIn(BaseModel):
    name: str; email: EmailStr; company: str = ""; source: str = "Website"; stage: str = "New"; score: int = 50; value: float = 0; owner: str = "Alex Morgan"
class LeadOut(LeadIn):
    id: int
    model_config = ConfigDict(from_attributes=True)
class DealIn(BaseModel):
    title: str; company: str; value: float; stage: str = "Discovery"; probability: int = 30; owner: str = "Alex Morgan"; expected_close: str = "2026-12-30"
class DealOut(DealIn):
    id: int
    model_config = ConfigDict(from_attributes=True)
class TaskIn(BaseModel):
    title: str; due_date: str; priority: str = "Medium"; completed: bool = False; assignee: str = "Alex Morgan"
class TaskOut(TaskIn):
    id: int
    model_config = ConfigDict(from_attributes=True)
class ChatIn(BaseModel):
    message: str
