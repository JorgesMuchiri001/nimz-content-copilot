from agents.base_agent import NimzAgent

def build_agent():
    return NimzAgent(
        name="Hashtag Agent",
        role="Generates captions and hashtags.",
        instruction="""
Create Kenyan-relevant captions and hashtags.
Focus on Lifestyle, Travel and Football.
Include brand-friendly hashtags where natural.
Avoid excessive alcohol-related language for Heineken.
"""
    )
