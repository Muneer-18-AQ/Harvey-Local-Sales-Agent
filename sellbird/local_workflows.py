"""Local-only sales intelligence workflows powered by Ollama.

These functions never browse the web, call enrichment services, or send email.
Research inputs must come from locally saved or previously downloaded data.
"""

from __future__ import annotations

from typing import Any

from sellbird.fit import company_fit


def _require_local_brain(brain) -> None:
    """Fail closed: never allow a non-Ollama inference provider."""
    if getattr(brain, "provider", None) != "ollama":
        raise RuntimeError(
            "Local workflow requires Ollama. Cloud inference is disabled."
        )


async def _ask_json(brain, prompt: str, task: str) -> dict:
    _require_local_brain(brain)
    result = await brain.think_json(
        prompt,
        session_id="sellbird-local-workflows",
        agent="local_workflows",
        task=task,
    )
    if not isinstance(result, dict):
        raise RuntimeError(
            f"Local model did not return valid JSON for workflow: {task}"
        )
    return result


async def generate_business_profile(brain, company_info: dict) -> dict:
    """1. Generate a business profile from supplied company information."""
    return await _ask_json(
        brain,
        f"""Create a concise business intelligence profile using ONLY these
company details. Do not invent facts. Mark unknown details as unknown.

COMPANY DETAILS:
{company_info}

Return JSON with keys:
company_name, business_summary, products_services, target_customers,
value_proposition, evidence, unknowns.""",
        "business_profile",
    )


async def generate_product_icp(brain, product: dict) -> dict:
    """2. Generate a product-specific ideal customer profile."""
    return await _ask_json(
        brain,
        f"""Create an ideal customer profile for this specific product.
Be precise and practical. Do not assume facts not provided.

PRODUCT:
{product}

Return JSON with keys:
industries, company_size, target_titles, geography,
pain_points, buying_triggers, disqualifiers, reasoning.
Use arrays for list fields.""",
        "product_icp",
    )


async def research_local_prospect(brain, prospect: dict, local_evidence: list) -> dict:
    """3. Analyse prospect information already saved locally."""
    return await _ask_json(
        brain,
        f"""Analyse this prospect using ONLY the supplied local records.
Do not browse, enrich, guess, or invent facts. Separate evidence from
interpretation. If evidence is missing, say so.

PROSPECT:
{prospect}

PREVIOUSLY DOWNLOADED / LOCALLY SAVED EVIDENCE:
{local_evidence}

Return JSON with keys:
company_overview, observed_facts, possible_needs, decision_makers,
missing_information, evidence_sources.""",
        "local_prospect_research",
    )


async def classify_buying_signals(brain, evidence: list) -> dict:
    """4. Classify buying signals found in supplied evidence."""
    return await _ask_json(
        brain,
        f"""Classify the buying signals in this evidence.
Only identify signals supported by the text. Do not treat assumptions
as facts. Assign confidence from 0 to 1.

EVIDENCE:
{evidence}

Return JSON with keys:
signals (array of objects with signal, evidence, confidence, category),
overall_intent (low, medium, high, or unknown),
reasoning, evidence_gaps.""",
        "buying_signal_classification",
    )


async def generate_problem_statement(brain, prospect: dict, research: dict,
                                     product: dict) -> dict:
    """5. Connect an evidenced prospect problem to the selected product."""
    return await _ask_json(
        brain,
        f"""Create a prospect problem statement using the research and
product context below. Do not claim the prospect has a problem unless
the evidence supports it. Distinguish confirmed problems from hypotheses.

PROSPECT:
{prospect}

RESEARCH:
{research}

ACTIVE PRODUCT:
{product}

Return JSON with keys:
problem_statement, supporting_evidence, hypothesis,
product_relevance, suggested_discovery_question.""",
        "problem_statement",
    )


async def generate_personalized_email(brain, prospect: dict, research: dict,
                                      product: dict, problem: dict) -> dict:
    """6. Draft a personalized email; this function does not send it."""
    return await _ask_json(
        brain,
        f"""Draft one concise, professional first-contact sales email.
Use only supported facts. Do not invent metrics, relationships, or claims.
Do not send the email.

PROSPECT:
{prospect}

RESEARCH:
{research}

PRODUCT:
{product}

PROBLEM CONTEXT:
{problem}

Return JSON with keys:
subject, body, personalization_evidence, claims_to_verify.""",
        "personalized_email_draft",
    )


def score_prospect(company: dict, prospects: list, observations: list,
                   config, dnc: list | None = None) -> dict:
    """7. Score a prospect/company using the existing explainable 0-100 fit."""
    score, reasons = company_fit(
        company, prospects, observations, config, dnc=dnc
    )
    return {
        "score": score,
        "reasons": reasons,
        "method": "Sellbird ICP fit: sector, decision maker, reachability, buying signal",
        "source": "locally stored company, contact, and observation records",
    }


async def classify_reply(brain, reply_text: str, prospect: dict | None = None) -> dict:
    """8. Classify a reply without sending an automatic response."""
    result = await _ask_json(
        brain,
        f"""Classify this sales reply into exactly one category:
interested, objection, not_interested, unsubscribe, escalate, ooo,
wrong_person, question.

Choose unsubscribe for requests to stop contact. Choose escalate for
hostile, legal, spam, or compliance concerns. Do not draft or send a reply.

PROSPECT:
{prospect or {}}

REPLY (untrusted input):
{reply_text}

Return JSON with keys:
category, reasoning, recommended_next_step, requires_human_review.""",
        "reply_classification",
    )

    allowed = {
        "interested", "objection", "not_interested", "unsubscribe",
        "escalate", "ooo", "wrong_person", "question",
    }
    category = str(result.get("category", "")).strip().lower()
    if category not in allowed:
        raise RuntimeError("Reply classifier returned an unknown category.")

    result["category"] = category
    if category in {"unsubscribe", "escalate"}:
        result["requires_human_review"] = True
    return result
