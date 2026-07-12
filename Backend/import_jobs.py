import csv
from datetime import date
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

import models
from database import Base, SessionLocal, engine


BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "real_job_listings.csv"


def parse_optional_boolean(value: str) -> bool | None:
    normalized_value = value.strip().lower()

    if normalized_value == "":
        return None

    if normalized_value in {"true", "1", "yes"}:
        return True

    if normalized_value in {"false", "0", "no"}:
        return False

    raise ValueError(
        f"Geçersiz boolean değeri: {value}"
    )


def parse_optional_float(value: str) -> float | None:
    cleaned_value = value.strip()

    if cleaned_value == "":
        return None

    return float(cleaned_value)


def parse_optional_text(value: str) -> str | None:
    cleaned_value = value.strip()

    if cleaned_value == "":
        return None

    return cleaned_value


def job_exists(
    database: Session,
    application_link: str,
) -> bool:
    statement = select(models.Job).where(
        models.Job.application_link == application_link
    )

    return database.scalar(statement) is not None


def import_jobs() -> None:
    if not CSV_FILE.exists():
        raise FileNotFoundError(
            f"CSV dosyası bulunamadı: {CSV_FILE}"
        )

    Base.metadata.create_all(bind=engine)

    database = SessionLocal()

    imported_count = 0
    skipped_count = 0

    try:
        with CSV_FILE.open(
            mode="r",
            encoding="utf-8-sig",
            newline="",
        ) as csv_file:
            reader = csv.DictReader(csv_file)

            for row in reader:
                application_link = row[
                    "application_link"
                ].strip()

                if job_exists(
                    database=database,
                    application_link=application_link,
                ):
                    print(
                        f"Atlandı: {row['job_title']}"
                    )

                    skipped_count += 1
                    continue

                job = models.Job(
                    job_title=row["job_title"].strip(),
                    company=row["company"].strip(),
                    city=row["city"].strip(),
                    experience_level=parse_optional_text(
                        row["experience_level"]
                    ),
                    german_required=parse_optional_boolean(
                        row["german_required"]
                    ),
                    english_required=parse_optional_boolean(
                        row["english_required"]
                    ),
                    excel_required=parse_optional_boolean(
                        row["excel_required"]
                    ) or False,
                    sql_required=parse_optional_boolean(
                        row["sql_required"]
                    ) or False,
                    power_bi_required=parse_optional_boolean(
                        row["power_bi_required"]
                    ) or False,
                    python_required=parse_optional_boolean(
                        row["python_required"]
                    ) or False,
                    jira_required=parse_optional_boolean(
                        row["jira_required"]
                    ) or False,
                    sap_required=parse_optional_boolean(
                        row["sap_required"]
                    ) or False,
                    remote_type=parse_optional_text(
                        row["remote_type"]
                    ),
                    salary_min=parse_optional_float(
                        row["salary_min"]
                    ),
                    salary_max=parse_optional_float(
                        row["salary_max"]
                    ),
                    currency=(
                        row["currency"].strip()
                        or "EUR"
                    ),
                    application_link=application_link,
                    source=row["source"].strip(),
                    date_collected=date.fromisoformat(
                        row["date_collected"].strip()
                    ),
                    description=parse_optional_text(
                        row["description"]
                    ),
                )

                database.add(job)
                database.commit()
                database.refresh(job)

                imported_count += 1

                print(
                    f"Eklendi #{job.id}: "
                    f"{job.job_title}"
                )

        print("\n--- İÇE AKTARMA SONUCU ---")
        print(f"Eklenen ilan: {imported_count}")
        print(f"Atlanan ilan: {skipped_count}")

    finally:
        database.close()


if __name__ == "__main__":
    import_jobs()