import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from pydantic import BaseModel, Field

load_dotenv()

DEFAULT_MODEL = "gemini-3.5-flash-lite"


class ExperienceItem(BaseModel):
    role: str = Field(description="Job title or role held")
    company: str = Field(description="Company or organization name")
    duration: str | None = Field(default=None, description="Employment dates or duration if listed")
    highlights: list[str] = Field(default_factory=list, description="Key responsibilities or achievements")


class ProjectItem(BaseModel):
    name: str = Field(description="Project title")
    technologies: list[str] = Field(default_factory=list, description="Tools, languages, or frameworks used")
    description: str = Field(description="Concise summary of what was built and its impact")


class ResumeAnalysis(BaseModel):
    candidate_name: str | None = Field(default=None, description="Candidate full name if present")
    skills: list[str] = Field(default_factory=list, description="Technical and domain skills extracted from the resume")
    education: list[str] = Field(default_factory=list, description="Degrees, institutions, and graduation years")
    experience: list[ExperienceItem] = Field(default_factory=list, description="Work experience entries")
    projects: list[ProjectItem] = Field(default_factory=list, description="Notable projects from the resume")
    ats_compatibility_score: int = Field(
        ge=0,
        le=100,
        description="Alignment score from 0 to 100 comparing the resume against the target job description",
    )
    match_rationale: str = Field(
        description="Concise, objective explanation of why this score was assigned based on overlapping and missing qualifications"
    )
    missing_skills_and_keywords: list[str] = Field(
        default_factory=list,
        description="Important skills, tools, or keywords present in the job description but missing or weak in the resume",
    )
    improvement_suggestions: list[str] = Field(
        default_factory=list,
        description="Specific, actionable edits to improve alignment without inventing experience",
    )
    improved_summary: str = Field(
        description="Rewritten 3-4 sentence professional summary tailored to the target role using only verified resume facts"
    )


def _generate_with_retry(
    client: genai.Client,
    model_name: str,
    prompt: str,
    max_attempts: int = 3,
    base_delay: float = 2.0,
) -> types.GenerateContentResponse:
    """Retries transient 503/429 API overload responses with exponential backoff."""
    last_error: Exception | None = None

    for attempt in range(1, max_attempts + 1):
        try:
            return client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=ResumeAnalysis,
                    temperature=0.2,
                ),
            )
        except errors.APIError as exc:
            last_error = exc
            is_transient = exc.code in {429, 503} or "UNAVAILABLE" in str(exc).upper()
            if not is_transient or attempt == max_attempts:
                raise
            time.sleep(base_delay * (2 ** (attempt - 1)))

    raise RuntimeError("Model request failed after retries.") from last_error


def analyze_resume(resume_text: str, job_description: str) -> ResumeAnalysis:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set. Add it to your .env file or Streamlit Secrets.")

    model_name = os.getenv("GEMINI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
    client = genai.Client(api_key=api_key)

    prompt = f"""You are an expert technical recruiter and ATS resume evaluator.
Analyze the candidate's resume against the target job description.

Rules:
1. Extract skills, education, experience, and projects strictly from the resume text. Do not invent roles, metrics, or skills.
2. Score alignment realistically from 0 to 100 based on required skills, relevant experience, and domain fit.
3. Identify concrete missing skills or keywords from the job description.
4. Provide actionable, honest revision suggestions and a tailored 3-4 sentence professional summary grounded strictly in the candidate's actual background.

TARGET JOB DESCRIPTION:
{job_description}

CANDIDATE RESUME TEXT:
{resume_text}
"""

    response = _generate_with_retry(client=client, model_name=model_name, prompt=prompt)

    if response.parsed is not None:
        return response.parsed
    return ResumeAnalysis.model_validate_json(response.text)