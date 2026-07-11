from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

from database import get_db
from models import Team
from schemas import TeamCreate

router = APIRouter()


@router.get("/teams")
def get_all_teams(db: Session = Depends(get_db)):
    return db.query(Team).all()


@router.get("/teams/{team_id}")
def get_team(team_id: int, db: Session = Depends(get_db)):
    team = db.query(Team).filter(Team.id == team_id).first()

    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    return team


@router.post("/teams")
def create_team(team: TeamCreate, db: Session = Depends(get_db)):
    new_team = Team(
        country_name=team.country_name,
        coach_name=team.coach_name,
        group_name=team.group_name
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return new_team


@router.put("/teams/{team_id}")
def update_team(team_id: int, data: TeamCreate, db: Session = Depends(get_db)):
    team = db.query(Team).filter(Team.id == team_id).first()

    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    team.country_name = data.country_name
    team.coach_name = data.coach_name
    team.group_name = data.group_name

    db.commit()
    db.refresh(team)

    return team


@router.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):
    team = db.query(Team).filter(Team.id == team_id).first()

    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    db.delete(team)
    db.commit()

    return {"message": "Delete successfully"}


@router.get("/teams/search")
def search_team(country_name: str, db: Session = Depends(get_db)):
    return db.query(Team).filter(
        Team.country_name.like(f"%{country_name}%")
    ).all()


@router.get("/teams/sort")
def sort_team(order: str = "desc", db: Session = Depends(get_db)):
    if order.lower() == "asc":
        return db.query(Team).order_by(
            asc(Team.group_name)
        ).all()

    return db.query(Team).order_by(
        desc(Team.group_name)
    ).all()