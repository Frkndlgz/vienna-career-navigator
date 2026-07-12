from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class JobBase(BaseModel):
    job_title: str = Field(min_length=2, max_length=150)
    company: str = Field(min_length=2, max_length=150)
    city: str = Field(default="Vienna", min_length=2, max_length=100)

    experience_level: str | None = None

    german_required: bool | None = None
    english_required: bool | None = None

    excel_required: bool = False
    sql_required: bool = False
    power_bi_required: bool = False
    python_required: bool = False
    jira_required: bool = False
    sap_required: bool = False

    remote_type: str | None = None

    salary_min: float | None = Field(default=None, ge=0)
    salary_max: float | None = Field(default=None, ge=0)

    currency: str = Field(default="EUR", min_length=3, max_length=10)

    application_link: HttpUrl
    source: str = Field(min_length=2, max_length=100)
    date_collected: date

    description: str | None = None


class JobCreate(JobBase):
    pass


class JobResponse(JobBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class MessageResponse(BaseModel):
    message: str