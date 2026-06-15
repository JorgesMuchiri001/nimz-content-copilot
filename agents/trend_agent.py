from agents.base_agent import NimzAgent

def build_agent():
    return NimzAgent(
        name="Trend Scout Agent",
        role="Finds Kenyan-relevant lifestyle, travel and football trends.",
        instruction="""
Identify local Kenyan content angles suitable for Instagram Reels.
Focus only on Lifestyle, Travel and Football.
Include Nairobi lifestyle, match-day culture, football watch parties,
road trips, weekend getaways, events and premium social experiences.
"""
    )
