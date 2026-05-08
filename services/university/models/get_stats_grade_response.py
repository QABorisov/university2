from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class GetStatsGradeResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    count: int = Field(ge=0)
    min: Optional[int]
    max: Optional[int]
    avg: Optional[float]
