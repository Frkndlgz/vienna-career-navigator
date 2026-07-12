from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import Base, engine, get_db


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Vienna Career Navigator API",
    description=(
        "API for managing Vienna job listings "
        "and analyzing career market data."
    ),
    version="1.0.0",
)


app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static",
)


@app.get(
    "/",
    include_in_schema=False,
)
def frontend_home() -> FileResponse:
    return FileResponse(
        FRONTEND_DIR / "index.html"
    )


@app.get(
    "/api",
    response_model=schemas.MessageResponse,
    tags=["System"],
)
def api_home() -> schemas.MessageResponse:
    return schemas.MessageResponse(
        message="Vienna Career Navigator API is running."
    )


@app.get(
    "/health",
    tags=["System"],
)
def health_check() -> dict[str, str]:
    return {
        "status": "healthy"
    }


@app.post(
    "/jobs",
    response_model=schemas.JobResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Jobs"],
)
def create_job(
    job_data: schemas.JobCreate,
    db: Session = Depends(get_db),
) -> models.Job:
    if (
        job_data.salary_min is not None
        and job_data.salary_max is not None
        and job_data.salary_min > job_data.salary_max
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="salary_min cannot be greater than salary_max.",
        )

    try:
        return crud.create_job(
            db=db,
            job_data=job_data,
        )
    except IntegrityError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A job with this application link already exists.",
        ) from exc


@app.get(
    "/jobs",
    response_model=list[schemas.JobResponse],
    tags=["Jobs"],
)
def list_jobs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
) -> list[models.Job]:
    return crud.get_jobs(
        db=db,
        skip=skip,
        limit=limit,
    )


@app.get(
    "/jobs/{job_id}",
    response_model=schemas.JobResponse,
    tags=["Jobs"],
)
def get_job(
    job_id: int,
    db: Session = Depends(get_db),
) -> models.Job:
    job = crud.get_job_by_id(
        db=db,
        job_id=job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job listing not found.",
        )

    return job


@app.delete(
    "/jobs/{job_id}",
    response_model=schemas.MessageResponse,
    tags=["Jobs"],
)
def delete_job(
    job_id: int,
    db: Session = Depends(get_db),
) -> schemas.MessageResponse:
    job = crud.get_job_by_id(
        db=db,
        job_id=job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job listing not found.",
        )

    crud.delete_job(
        db=db,
        job=job,
    )

    return schemas.MessageResponse(
        message=f"Job listing {job_id} deleted successfully."
    )