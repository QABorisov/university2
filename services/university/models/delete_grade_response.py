from pydantic import BaseModel, ConfigDict


class DeleteGradeResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    detail: str
