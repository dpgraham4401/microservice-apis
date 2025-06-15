from datetime import datetime
from typing import Annotated
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, field_validator, Field

from enum import Enum


class Size(Enum):
    small = "small"
    medium = "medium"
    big = "big"


class Status(Enum):
    created = "created"
    paid = "paid"
    progress = "progress"
    cancelled = "cancelled"
    dispatched = "dispatched"
    delivered = "delivered"


class OrderItem(BaseModel):
    order_id: UUID = Field(default_factory=uuid4, alias="id")
    product: str
    size: Size
    status: Status
    created: datetime
    quantity: Annotated[int, Field(ge=1, strict=True)] = 1

    model_config = ConfigDict(extra="forbid")

    @field_validator("quantity")
    def quantity_non_nullable(cls, value):
        assert value is not None, "quantity may not be None"
        return value


class CreateOrderSchema(BaseModel):
    order: Annotated[OrderItem, Field(gt=0)]
    model_config = ConfigDict(extra="forbid")


class GetOrderSchema(BaseModel):
    order_id: UUID = Field(alias="id")
    created: datetime
    status: Status

    model_config = ConfigDict(populate_by_name=True)
