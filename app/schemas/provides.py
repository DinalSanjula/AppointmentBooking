
from pydantic import BaseModel, field_validator, Field, ConfigDict


class ProviderCreate(BaseModel):
    name:str = Field(min_length=2, max_length=80,)
    specialization:str = Field(min_length=2, max_length=60)

    @field_validator("name", "specialization")
    @classmethod
    def validate_whitespacs(cls, value :str) -> str:
        if not value.strip():
            raise ValueError("Field Cannot  contain only whitespaces")

        if value != value.strip():
            raise ValueError ('Leading and trailing whitespaces are not allowed')

        return value

class ProviderResponse(BaseModel):
    id:str
    name:str
    specialization:str


    model_config = ConfigDict(
        from_attributes=True
    )






