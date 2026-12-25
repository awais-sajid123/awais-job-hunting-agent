
"""Tools for the job-hunting agent."""

import csv
import re
from datetime import date
from pathlib import Path

import requests

FOLDER = Path("applications")
PROFILE = Path("profile.md")

MIN_MATCH_SCORE = 90

# Only jobs at these levels are accepted.
ALLOWED_LEVELS = ("junior", "entry-level", "intern", "internship")

# Skills that our matching system can recognize.
SKILLS = {
    "python": ["python"],
    "fastapi": ["fastapi"],
    "javascript": ["javascript"],
    "node.js": ["node.js", "nodejs"],
    "react": ["react"],
    "express": ["express.js", "express"],
    "llm": ["llm", "large language model"]
}

# URLs approved during the current agent run.
APPROVED_JOBS = {}


def read_profile() -> str:
    """Read the user's profile."""
    return PROFILE.read_text(encoding="utf-8")


def extract_skills(text: str) -> set:
    """Find recognized skills mentioned in text."""
    text = text.lower()
    found = set()

    for skill, aliases in SKILLS.items():
        if any(alias in text for alias in aliases):
            found.add(skill)

    return found


def get_required_experience(text: str):
    """Extract explicit numeric experience requirements."""
    text = text.lower()

    years = re.findall(
        r"(\d+(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)",
        text
    )

    months = re.findall(
        r"(\d+)\s*\+?\s*months?",
        text
    )

    requirements = []

    for value in years:
        requirements.append(float(value) * 12)

    for value in months:
        requirements.append(float(value))

    return max(requirements, default=0)


def search_jobs(keyword: str) -> str:
    """Find jobs in Pakistan and USA with at least 90% skill match."""

    APPROVED_JOBS.clear()

    profile = read_profile()
    profile_skills = extract_skills(profile)

    countries = {
        "Pakistan": "PK",
        "USA": "US"
    }

    qualified_jobs = []
    rejected_jobs = []

    for country_name, country_code in countries.items():

        response = requests.get(
            "https://himalayas.app/jobs/api/search",
            params={"q": keyword, "country": country_code},
            timeout=30
        )

        response.raise_for_status()

        jobs = response.json().get("jobs", [])

        for job in jobs:

            title = job.get("title", "")
            company = job.get("companyName", "")
            url = job.get("guid", "")

            if not url or "18+" in title:
                continue

            seniority = job.get("seniority") or []

            if isinstance(seniority, str):
                seniority = [seniority]

            level_text = " ".join(seniority).lower()

            # Reject unknown, mid-level and senior positions.
            if not any(level in level_text for level in ALLOWED_LEVELS):
                rejected_jobs.append(
                    f"{title} at {company}: unsuitable or unspecified seniority"
                )
                continue

            description = " ".join([
                str(job.get("excerpt") or ""),
                str(job.get("description") or ""),
                str(job.get("requirements") or ""),
                str(job.get("skills") or ""),
            ])

            job_text = f"{title} {description}".lower()

            # Reject jobs requiring more than six months.
            required_months = get_required_experience(job_text)

            if required_months > 6:
                rejected_jobs.append(
                    f"{title} at {company}: requires more than 6 months"
                )
                continue

            required_skills = extract_skills(job_text)

            # Cannot verify a meaningful match without identifiable skills.
            if not required_skills:
                rejected_jobs.append(
                    f"{title} at {company}: insufficient skill information"
                )
                continue

            matched_skills = required_skills.intersection(profile_skills)

            match_score = (
                len(matched_skills) / len(required_skills)
            ) * 100

            if match_score < MIN_MATCH_SCORE:
                rejected_jobs.append(
                    f"{title} at {company}: {match_score:.0f}% match"
                )
                continue

            APPROVED_JOBS[url] = {
                "company": company,
                "title": title,
                "score": match_score,
            }

            qualified_jobs.append(
                f"- [{country_name}] {title} at {company}\n"
                f"  Match: {match_score:.0f}%\n"
                f"  Level: {level_text}\n"
                f"  Matched skills: {', '.join(sorted(matched_skills))}\n"
                f"  Link: {url}\n"
                f"  Description: {description[:500]}"
            )

    if not qualified_jobs:
        return (
            "NO QUALIFIED JOBS FOUND.\n"
            "No job met all requirements: minimum 90% skill match, "
            "suitable junior/entry-level/internship seniority, "
            "and no more than 6 months of explicitly required experience.\n"
            "Do not save an application for any rejected job."
        )

    return (
        "APPROVED JOBS (all passed screening):\n\n"
        + "\n\n".join(qualified_jobs)
        + "\n\nRejected jobs:\n"
        + "\n".join(rejected_jobs[:10])
    )


def save_application(
    company: str,
    job_title: str,
    url: str,
    letter: str
) -> str:
    """Save an application only for a job approved by the screening."""

    approved = APPROVED_JOBS.get(url)

    if not approved:
        return (
            "REJECTED: This job was not approved by the "
            "90% matching and experience screening. "
            "No application was saved."
        )

    if approved["company"] != company or approved["title"] != job_title:
        return "REJECTED: Job details do not match the approved listing."

    FOLDER.mkdir(exist_ok=True)

    name = re.sub(
        r"[^a-z0-9]+",
        "-",
        f"{company} {job_title}".lower()
    ).strip("-")[:80]

    (FOLDER / f"{name}.md").write_text(
        letter,
        encoding="utf-8"
    )

    tracker = FOLDER / "tracker.csv"
    is_new = not tracker.exists()

    with tracker.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if is_new:
            writer.writerow([
                "date", "company", "job", "url", "status"
            ])

        writer.writerow([
            date.today(),
            company,
            job_title,
            url,
            "draft"
        ])

    return (
        f"Saved approved application: applications/{name}.md "
        f"({approved['score']:.0f}% match)."
    )


FUNCTIONS = {
    "read_profile": read_profile,
    "search_jobs": search_jobs,
    "save_application": save_application,
}


def describe(name, description, **arguments):
    """Describe tools to the AI model."""

    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {
                    key: {
                        "type": "string",
                        "description": value
                    }
                    for key, value in arguments.items()
                },
                "required": list(arguments)
            }
        }
    }


TOOLS = [
    describe(
        "read_profile",
        "Read the user's skills, experience and job preferences."
    ),
    describe(
        "search_jobs",
        "Search Pakistan and USA remote jobs. "
        "Only returns jobs passing the 90% skill-match "
        "and junior-level experience screening.",
        keyword="One or two words, e.g. python"
    ),
    describe(
        "save_application",
        "Save an application ONLY for a job approved by search_jobs. "
        "Rejected jobs cannot be saved.",
        company="Company name",
        job_title="Job title",
        url="Approved job URL",
        letter="Full application draft"
    ),
]
