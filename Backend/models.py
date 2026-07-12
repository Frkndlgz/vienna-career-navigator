from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    job_title: Mapped[str] = mapped_column(
        String(150),
        index=True,
        nullable=False,
    )

    company: Mapped[str] = mapped_column(
        String(150),
        index=True,
        nullable=False,
    )

    city: Mapped[str] = mapped_column(
        String(100),
        default="Vienna",
        nullable=False,
    )

    experience_level: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    german_required: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
    )

    english_required: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
    )

    excel_required: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    sql_required: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    power_bi_required: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    python_required: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    jira_required: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    sap_required: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    remote_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    salary_min: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    salary_max: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    currency: Mapped[str] = mapped_column(
        String(10),
        default="EUR",
        nullable=False,
    )

    application_link: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        unique=True,
    )

    source: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    date_collected: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )