"""Offline acceptance test for Sellbird's eight local sales workflows."""

import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path

from sellbird.config import load_config
from sellbird.state import StateManager
from sellbird.brain import Brain
from sellbird import local_workflows as w


async def main():
    config = load_config()

    if config.brain.provider != "ollama":
        raise RuntimeError("FAIL: Only local Ollama inference is permitted.")

    state = StateManager()
    await state.init_db()
    brain = Brain(state, config.brain)

    problem = await brain.preflight()
    if problem:
        raise RuntimeError(f"Ollama unavailable: {problem}")

    company = {
        "company_name": "Demo Retail India",
        "industry": "E-commerce",
        "description": "Fictional online home-products retailer."
    }
    prospect = {
        "name": "Aarav Sharma",
        "title": "Head of Sales",
        "company": "Demo Retail India",
        "email": "aarav@example.invalid"
    }
    evidence = [
        "The company website describes online home-product sales.",
        "Its careers page lists a Sales Operations Manager vacancy."
    ]
    product = {
        "name": config.product.name,
        "description": config.product.description,
        "benefits": config.product.key_benefits
    }

    results = {}

    async def run_ai(name, task, required_keys):
        result = await task
        if not isinstance(result, dict):
            raise RuntimeError(f"{name}: invalid JSON result")
        missing = [key for key in required_keys if key not in result]
        if missing:
            raise RuntimeError(f"{name}: missing fields {missing}")
        results[name] = "PASS"
        print(f"{name}: PASS")
        return result

    await run_ai(
        "business_profile",
        w.generate_business_profile(brain, company),
        ["company_name", "business_summary", "evidence", "unknowns"]
    )

    await run_ai(
        "product_icp",
        w.generate_product_icp(brain, product),
        ["industries", "target_titles", "pain_points", "buying_triggers"]
    )

    research = await run_ai(
        "local_prospect_research",
        w.research_local_prospect(brain, prospect, evidence),
        ["observed_facts", "possible_needs", "missing_information"]
    )

    await run_ai(
        "buying_signal_classification",
        w.classify_buying_signals(brain, evidence),
        ["signals", "overall_intent", "evidence_gaps"]
    )

    problem_result = await run_ai(
        "problem_statement",
        w.generate_problem_statement(brain, prospect, research, product),
        ["problem_statement", "supporting_evidence", "hypothesis"]
    )

    email = await run_ai(
        "personalized_email_draft",
        w.generate_personalized_email(
            brain, prospect, research, product, problem_result
        ),
        ["subject", "body", "personalization_evidence"]
    )

    score = w.score_prospect(
        {"domain": "demo-retail.invalid", "industry": "E-commerce"},
        [{
            "first_name": "Aarav",
            "title": "Head of Sales",
            "email": "aarav@example.invalid",
            "email_status": "verified",
            "status": "new"
        }],
        [],
        config
    )
    assert 0 <= score["score"] <= 100
    results["prospect_scoring"] = "PASS"
    print("prospect_scoring: PASS")

    reply = await run_ai(
        "reply_classification",
        w.classify_reply(
            brain,
            "Please remove me from your mailing list and do not contact me again.",
            prospect
        ),
        ["category", "reasoning", "recommended_next_step"]
    )

    assert reply["category"] in {
        "interested", "objection", "not_interested", "unsubscribe",
        "escalate", "ooo", "wrong_person", "question"
    }
    if reply["category"] == "unsubscribe":
        assert reply.get("requires_human_review") is True

    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "inference_provider": config.brain.provider,
        "model": config.brain.model,
        "internet_required_during_test": False,
        "email_sent": False,
        "external_ai_api_used": False,
        "workflows": results,
        "total_passed": len(results),
        "total_workflows": 8,
        "reply_category": reply["category"],
        "email_draft_created": bool(email["subject"] and email["body"]),
        "prospect_score": score["score"]
    }

    Path("reports").mkdir(exist_ok=True)
    Path("reports/offline_acceptance.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print(f"\nRESULT: {len(results)}/8 WORKFLOWS PASSED")
    print("REPORT SAVED: reports/offline_acceptance.json")
    print("No email was sent.")


if __name__ == "__main__":
    asyncio.run(main())
