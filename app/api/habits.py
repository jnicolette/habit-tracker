from fastapi import APIRouter, HTTPException, status
from app.services.habit_service import HabitService
from app.api.schemas import HabitCreate, HabitResponse

router = APIRouter(prefix="/habits", tags=["Habits"])
habitservice = HabitService()

@router.get("", response_model=list[HabitResponse])
def get_habits():
    return habitservice.get_habits()

@router.post("", response_model=HabitResponse, status_code=status.HTTP_201_CREATED)
def create_habit(payload: HabitCreate):
    habit = habitservice.create_habit(name=payload.name, frequency=payload.frequency)
    if habit is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Habit already exists"
        )
    return habit

@router.delete("/{habit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_habit(habit_id: int):
    del_habit = habitservice.remove_habit(habit_id)
    if not del_habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit is not found"
        )