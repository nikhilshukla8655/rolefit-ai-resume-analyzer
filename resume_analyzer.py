import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()


class ExperienceItem(BaseModel):
    role: str = Field(description="Job title or role")
    company: str = Field(description="Company or organization name")
    duration: str = Field(description="Time period or duration if mentioned")
    highlights: list[str] = Field(description="Key responsibilities or achievements")


class ProjectItem(BaseModel):
    name: str = Field(description="Project title")
    description: str = Field(description="Brief summary of what was built")
    technologies: list[str] = Field(description="Tools, frameworks, or languages used")


class ResumeAnalysis(BaseModel):
    candidate_name: str | None = Field(default=None, description="Name if found in resume")
    skills: list[str] = Field(description="Technical and soft skills extracted from the resume")
    education: list[str] = Field(description="Degrees, institutions, and graduation details")
    experience: list[ExperienceItem] = Field(description="Work or internship experience items")
    projects: list[ProjectItem] = Field(description="Notable projects extracted from the resume")
    ats_compatibility_score: int = Field(
        ge=0,
        le=100,
        description="ATS-style match score from 0 to 100 based on alignment with the job description",
    )
    match_rationale: str = Field(
        description="Concise explanation of why the resume received this compatibility score"
    )
    missing_skills_and_keywords: list[str] = Field(
        description="Important skills, tools, or keywords from the job description missing or weak in the resume"
    )
    improvement_suggestions: list[str] = Field(
        description="Specific, actionable edits to strengthen alignment with the role"
    )
    improved_summary: str = Field(
        description="A tailored, impact-focused professional summary aligned with the job description"
    )


def analyze_resume(resume_text: str, job_description: str) -> ResumeAnalysis:
    """Evaluates resume text against a job description and returns structured results."""
    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")
    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set. Add it to your .env file.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are a technical hiring specialist and ATS evaluation analyst.
Analyze the candidate's resume against the target job description below.
Ground all extracted items strictly in the resume text—do not invent experience or skills the candidate does not have.
When writing `improved_summary`, reframe existing real skills and achievements clearly for the target role without fabricating credentials.

JOB DESCRIPTION:
{job_description}

RESUME TEXT:
{resume_text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ResumeAnalysis,
            temperature=0.2,
        ),
    )

    if response.parsed is None:
        raise RuntimeError("Gemini did not return a valid structured analysis.")

    return response.parsed