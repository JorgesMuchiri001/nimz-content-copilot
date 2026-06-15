from agents.trend_agent import build_agent as build_trend_agent
from agents.ideation_agent import build_agent as build_ideation_agent
from agents.script_agent import build_agent as build_script_agent
from agents.hashtag_agent import build_agent as build_hashtag_agent
from agents.brand_agent import build_agent as build_brand_agent
from agents.quality_agent import build_agent as build_quality_agent


def run_nimz_workflow(content_goal: str, knowledge_base: dict, retrieved_context: str = "") -> dict:
    trend_agent = build_trend_agent()
    ideation_agent = build_ideation_agent()
    script_agent = build_script_agent()
    hashtag_agent = build_hashtag_agent()
    brand_agent = build_brand_agent()
    quality_agent = build_quality_agent()

    trends = trend_agent.run(
        f"Find 5 content trends or angles for this goal: {content_goal}",
        knowledge_base,
        retrieved_context
    )

    ideas = ideation_agent.run(
        f"""
Based on these trends:
{trends}

Generate 5 Instagram Reel concepts for:
{content_goal}
""",
        knowledge_base,
        retrieved_context
    )

    script = script_agent.run(
        f"""
Choose the strongest idea from below and create a full reel script:

{ideas}
""",
        knowledge_base,
        retrieved_context
    )

    caption_hashtags = hashtag_agent.run(
        f"""
Create a caption and hashtags for this reel script:

{script}
""",
        knowledge_base,
        retrieved_context
    )

    brand_fit = brand_agent.run(
        f"""
Suggest possible brand partnership angles for this content:

{script}
""",
        knowledge_base,
        retrieved_context
    )

    quality_review = quality_agent.run(
        f"""
Review this final content package:

SCRIPT:
{script}

CAPTION AND HASHTAGS:
{caption_hashtags}

BRAND FIT:
{brand_fit}
""",
        knowledge_base,
        retrieved_context
    )

    return {
        "content_goal": content_goal,
        "trends": trends,
        "ideas": ideas,
        "script": script,
        "caption_hashtags": caption_hashtags,
        "brand_fit": brand_fit,
        "quality_review": quality_review
    }
