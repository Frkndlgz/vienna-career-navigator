import os
import subprocess
import sys

from sqlalchemy import select

import models
from database import Base, SessionLocal, engine
from import_jobs import import_jobs


def prepare_database() -> None:
    Base.metadata.create_all(bind=engine)

    database = SessionLocal()

    try:
        existing_job = database.scalar(
            select(models.Job.id).limit(1)
        )
    finally:
        database.close()

    if existing_job is None:
        print(
            "Database is empty. "
            "Importing verified job listings..."
        )
        import_jobs()
    else:
        print(
            "Database already contains job listings."
        )


def start_server() -> None:
    port = os.environ.get(
        "PORT",
        "10000",
    )

    command = [
        sys.executable,
        "-m",
        "uvicorn",
        "main:app",
        "--host",
        "0.0.0.0",
        "--port",
        port,
    ]

    subprocess.run(
        command,
        check=True,
    )


if __name__ == "__main__":
    prepare_database()
    start_server()