"""Data models and schemas using Pydantic."""

from typing import List
from pydantic import BaseModel, Field, ValidationError


class PersonSchema(BaseModel):
    name: str = Field(..., min_length=1, description="Person's name")
    age: int = Field(..., ge=0, le=100, description="Person's age")
    job: str = Field(..., min_length=1, description="Person's job title")
    
    class Config:
        str_strip_whitespace = True


class DataFrameSchema(BaseModel):
    records: List[PersonSchema] = Field(default_factory=list)
    
    def __len__(self) -> int:
        return len(self.records)


def validate_record(record: dict) -> PersonSchema:
    return PersonSchema(**record)


def validate_records(records: List[dict]) -> List[PersonSchema]:
    validated = []
    for record in records:
        try:
            validated.append(validate_record(record))
        except ValidationError as e:
            print(f"Validation error in record: {record}")
            print(f"  {e}")
    return validated
