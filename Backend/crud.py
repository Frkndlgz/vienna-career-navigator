from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import models
import schemas


def create_job(
    db: Session,
    job_data: schemas.JobCreate,
) -> models.Job:
    job = models.Job(
        job_title=job_data.job_title,
        company=job_data.company,
        city=job_data.city,
        experience_level=job_data.experience_level,
        german_required=job_data.german_required,
        english_required=job_data.english_required,
        excel_required=job_data.excel_required,
        sql_required=job_data.sql_required,
        power_bi_required=job_data.power_bi_required,
        python_required=job_data.python_required,
        jira_required=job_data.jira_required,
        sap_required=job_data.sap_required,
        remote_type=job_data.remote_type,
        salary_min=job_data.salary_min,
        salary_max=job_data.salary_max,
        currency=job_data.currency,
        application_link=str(job_data.application_link),
        source=job_data.source,
        date_collected=job_data.date_collected,
        description=job_data.description,
    )

    db.add(job)

    try:
        db.commit()
        db.refresh(job)
    except IntegrityError:
        db.rollback()
        raise

    return job


def get_jobs(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[models.Job]:
    statement = (
        select(models.Job)
        .order_by(models.Job.created_at.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def get_job_by_id(
    db: Session,
    job_id: int,
) -> models.Job | None:
    statement = select(models.Job).where(
        models.Job.id == job_id
    )

    return db.scalar(statement)


def delete_job(
    db: Session,
    job: models.Job,
) -> None:
    db.delete(job)
    db.commit()