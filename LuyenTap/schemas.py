from pydantic import BaseModel


class TeamCreate(BaseModel):
    country_name: str
    coach_name: str
    group_name: str


class TeamResponse(TeamCreate):
    id: int

    class Config:
        from_attributes = True