from dataclasses import field
from datetime import date, datetime
from decimal import Decimal
from os import name
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import Recurrence


class SubscriptionRequest(BaseModel): 
    name: str = Field(min_length=1 ,max_length=160)
    amount: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    currency: str = Field(default="INR", min_length=3, max_length=3)
    recurrence: Recurrence = Field(default=Recurrence.MONTHLY)
    next_due_date: date
    notes: str | None = None

class SubscriptionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    amount: Decimal
    currency: str
    recurrence: Recurrence
    next_due_date: date
    is_active: bool
    notes: str | None
    created_at: datetime
    updated_at: datetime