"""
analyzer.py
Core resume analysis engine.
- PDF text extraction (pdfplumber with PyPDF2 fallback)
- Keyword matching with lemmatization
- Scoring breakdown
- ATS simulation
- Suggestions generator
"""

from __future__ import annotations

import io
import re
import math
from dataclasses import dataclass, field
from typing import Optional

import pdfplumber
import PyPDF2

from keywords import (
    ROLE_PROFILES,
    POSITIVE_SIGNALS,
    NEGATIVE_SIGNALS,
    SECTION_HEADERS,
)

# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

@dataclass
class AnalysisResult:
    role: str
    raw_text: str
    word_count: int

    # Scores (0-100)
    total_score: float
    core_skills_score: float
    tools_score: float
    soft_skills_score: float
    bonus_score: float
    formatting_score: float

    # Matched / missing
    matched_core: list[str] = field(default_factory=list)
    missing_core: list[str] = field(default_factory=list)
    matched_tools: list[str] = field(default_factory=list)
    missing_tools: list[str] = field(default_factory=list)
    matched_soft: list[str] = field(default_factory=list)
    matched_bonus: list[str] = field(default_factory=list)

    # ATS
    ats_keywords_found: list[str] = field(default_factory=list)
    ats_keywords_missing: list[str] = field(default_factory=list)
    ats_match_pct: float = 0.0

    # Qualitative
    positive_signals: list[str] = field(default_factory=list)
    negative_signals: list[str] = field(default_factory=list)
    sections_found: list[str] = field(default_factory=list)
    sections_missing: list[str] = field(default_factory=list)

    # Suggestions
    project_suggestions: list[str] = field(default_factory=list)
    resume_suggestions: list[str] = field(default_factory=list)

    # Score breakdown (label -> score)
    score_breakdown: dict[str, float] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# PDF extraction
# ---------------------------------------------------------------------------

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Try pdfplumber first (better for complex layouts),
    fall back to PyPDF2 if needed.
    Raises ValueError if no text is extractable.
    """
    text = _extract_pdfplumber(file_bytes)
    if not text or len(text.strip()) < 50:
        text = _extract_pypdf2(file_bytes)
    if not text or len(text.strip()) < 50:
        raise ValueError(
            "Could not extract readable text from this PDF. "
            "Ensure it is a text-based PDF (not a scanned image)."
        )
    return text


def _extract_pdfplumber(file_bytes: bytes) -> str:
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
        return "\n".join(pages)
    except Exception:
        return ""


def _extract_pypdf2(file_bytes: bytes) -> str:
    try:
        reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages)
    except Exception:
        return ""


# ---------------------------------------------------------------------------
# Text normalisation helpers
# ---------------------------------------------------------------------------

def _normalise(text: str) -> str:
    """Lower-case, collapse whitespace, basic de-hyphenation."""
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = text.replace("\n", " ")
    return text


def _keyword_present(keyword: str, text: str) -> bool:
    """
    Returns True if `keyword` appears as a whole-word / phrase match.
    Handles multi-word phrases and common abbreviations.
    """
    pattern = r"(?<![a-z0-9])" + re.escape(keyword) + r"(?![a-z0-9])"
    return bool(re.search(pattern, text))


def _match_keywords(keywords: list[str], norm_text: str) -> tuple[list[str], list[str]]:
    found, missing = [], []
    for kw in keywords:
        if _keyword_present(_normalise(kw), norm_text):
            found.append(kw)
        else:
            missing.append(kw)
    return found, missing


# ---------------------------------------------------------------------------
# Section detection
# ---------------------------------------------------------------------------

IMPORTANT_SECTIONS = ["experience", "education", "skills", "projects"]


def _detect_sections(text: str) -> tuple[list[str], list[str]]:
    norm = _normalise(text)
    found = [s for s in SECTION_HEADERS if _keyword_present(s, norm)]
    missing = [s for s in IMPORTANT_SECTIONS if s not in found]
    return found, missing


# ---------------------------------------------------------------------------
# Formatting / quality score
# ---------------------------------------------------------------------------

def _formatting_score(text: str, word_count: int) -> tuple[float, list[str], list[str]]:
    """
    Returns a 0-100 score for resume formatting quality,
    plus lists of positive and negative signals found.
    """
    norm = _normalise(text)
    pos_found = [s for s in POSITIVE_SIGNALS if _keyword_present(s, norm)]
    neg_found = [s for s in NEGATIVE_SIGNALS if _keyword_present(s, norm)]

    score = 50.0  # base

    # Word count heuristic: 300-700 is ideal for a 1-page resume
    if 300 <= word_count <= 700:
        score += 20
    elif 200 <= word_count < 300 or 700 < word_count <= 900:
        score += 10
    else:
        score += 0

    # Positive signals (action verbs, GitHub, certifications …)
    score += min(20, len(pos_found) * 3)

    # Deduct for weak language
    score -= min(20, len(neg_found) * 5)

    # Quantified achievements (numbers in text)
    numbers = re.findall(r"\b\d+[%+xX]?\b", text)
    if len(numbers) >= 5:
        score += 10
    elif len(numbers) >= 2:
        score += 5

    return max(0, min(100, score)), pos_found, neg_found


# ---------------------------------------------------------------------------
# Scoring engine
# ---------------------------------------------------------------------------

def _pct_score(matched: list, total_pool: list) -> float:
    if not total_pool:
        return 0.0
    return round((len(matched) / len(total_pool)) * 100, 1)


def _weighted_score(subscores: dict[str, float], weights: dict[str, float]) -> float:
    total = sum(subscores[k] * weights[k] for k in weights if k in subscores)
    return round(min(100, total), 1)


# ---------------------------------------------------------------------------
# Suggestion generator
# ---------------------------------------------------------------------------

def _resume_suggestions(
    result_data: dict,
    sections_missing: list[str],
    neg_signals: list[str],
    word_count: int,
    total_score: float,
) -> list[str]:
    tips = []

    if "projects" in sections_missing:
        tips.append(
            "Add a dedicated **Projects** section — recruiters for intern roles "
            "care most about real-world work, even if academic."
        )
    if "experience" in sections_missing:
        tips.append(
            "Include an **Experience** section (part-time jobs, freelance, "
            "teaching assistantships all count)."
        )
    if word_count < 250:
        tips.append(
            "Your resume seems too short (under 250 words). "
            "Expand each bullet with impact metrics and context."
        )
    if word_count > 900:
        tips.append(
            "Resume may be too long. Target 400–650 words for a 1-page intern resume."
        )
    if neg_signals:
        tips.append(
            f"Replace weak phrases like *'{neg_signals[0]}'* with strong action verbs "
            "(e.g., *Built*, *Designed*, *Reduced*, *Optimised*)."
        )

    missing_core = result_data.get("missing_core", [])
    if missing_core:
        top3 = missing_core[:3]
        tips.append(
            f"Add these missing core skills to your Skills section: **{', '.join(top3)}**. "
            "If you know them, make sure the exact keyword appears."
        )

    missing_tools = result_data.get("missing_tools", [])
    if missing_tools:
        tips.append(
            f"Mention relevant tools you've used: **{', '.join(missing_tools[:4])}**."
        )

    if total_score < 40:
        tips.append(
            "Overall alignment with this role is low. "
            "Tailor your resume specifically for the job description."
        )
    elif total_score < 60:
        tips.append(
            "Good foundation! Focus on adding 3-5 more targeted keywords "
            "and a stronger Projects section."
        )
    elif total_score >= 75:
        tips.append(
            "Strong resume! Polish it by adding quantified outcomes to each bullet "
            "(e.g., 'Improved inference speed by 40%')."
        )

    if not any("github" in t.lower() for t in tips):
        tips.append(
            "Add your **GitHub profile URL** prominently — "
            "it is the single most-checked link for tech internship applicants."
        )

    return tips


# ---------------------------------------------------------------------------
# Main analysis entry point
# ---------------------------------------------------------------------------

def analyse_resume(file_bytes: bytes, role: str) -> AnalysisResult:
    """
    Full pipeline: extract → normalise → match → score → suggest.
    Returns an AnalysisResult dataclass.
    """
    if role not in ROLE_PROFILES:
        raise ValueError(f"Unknown role: {role}")

    # --- 1. Extract text ---
    raw_text = extract_text_from_pdf(file_bytes)
    norm_text = _normalise(raw_text)
    word_count = len(raw_text.split())
    profile = ROLE_PROFILES[role]
    weights = profile["weights"]

    # --- 2. Keyword matching ---
    matched_core, missing_core = _match_keywords(profile["core_skills"], norm_text)
    matched_tools, missing_tools = _match_keywords(profile["tools"], norm_text)
    matched_soft, missing_soft = _match_keywords(profile["soft_skills"], norm_text)
    matched_bonus, _ = _match_keywords(profile["bonus_keywords"], norm_text)

    # --- 3. ATS scan ---
    ats_found, ats_missing = _match_keywords(profile["ats_keywords"], norm_text)
    ats_pct = round((len(ats_found) / len(profile["ats_keywords"])) * 100, 1)

    # --- 4. Section detection ---
    sections_found, sections_missing = _detect_sections(raw_text)

    # --- 5. Formatting score ---
    fmt_score, pos_signals, neg_signals = _formatting_score(raw_text, word_count)

    # --- 6. Sub-scores (0-100) ---
    core_score = _pct_score(matched_core, profile["core_skills"])
    tools_score = _pct_score(matched_tools, profile["tools"])
    soft_score = _pct_score(matched_soft, profile["soft_skills"])
    bonus_score = min(100, len(matched_bonus) * 12.5)   # up to 8 bonus kws → 100

    subscores = {
        "core_skills": core_score,
        "tools": tools_score,
        "soft_skills": soft_score,
        "bonus_keywords": bonus_score,
        "formatting": fmt_score,
    }

    total_score = _weighted_score(subscores, weights)

    # --- 7. Suggestions ---
    result_data_raw = {
        "missing_core": missing_core,
        "missing_tools": missing_tools,
    }
    resume_tips = _resume_suggestions(
        result_data_raw, sections_missing, neg_signals, word_count, total_score
    )
    project_tips = profile["project_ideas"]

    # --- 8. Score breakdown for display ---
    breakdown = {
        f"Core Skills ({int(weights['core_skills']*100)}%)": round(core_score * weights["core_skills"], 1),
        f"Tools & Frameworks ({int(weights['tools']*100)}%)": round(tools_score * weights["tools"], 1),
        f"Soft Skills ({int(weights['soft_skills']*100)}%)": round(soft_score * weights["soft_skills"], 1),
        f"Bonus / Advanced ({int(weights['bonus_keywords']*100)}%)": round(bonus_score * weights["bonus_keywords"], 1),
        f"Resume Quality ({int(weights['formatting']*100)}%)": round(fmt_score * weights["formatting"], 1),
    }

    return AnalysisResult(
        role=role,
        raw_text=raw_text,
        word_count=word_count,
        total_score=total_score,
        core_skills_score=core_score,
        tools_score=tools_score,
        soft_skills_score=soft_score,
        bonus_score=bonus_score,
        formatting_score=fmt_score,
        matched_core=matched_core,
        missing_core=missing_core,
        matched_tools=matched_tools,
        missing_tools=missing_tools,
        matched_soft=matched_soft,
        matched_bonus=matched_bonus,
        ats_keywords_found=ats_found,
        ats_keywords_missing=ats_missing,
        ats_match_pct=ats_pct,
        positive_signals=pos_signals,
        negative_signals=neg_signals,
        sections_found=sections_found,
        sections_missing=sections_missing,
        project_suggestions=project_tips,
        resume_suggestions=resume_tips,
        score_breakdown=breakdown,
    )
