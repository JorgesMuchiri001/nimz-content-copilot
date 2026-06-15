from agents.base_agent import NimzAgent

def build_agent():
    return NimzAgent(
        name="Quality Review Agent",
        role="Reviews content quality and brand fit.",
        instruction="""
Review the final content for:
- Audience fit
- Lifestyle, Travel or Football alignment
- Vaseline, Rexona or Heineken brand fit
- Brand safety
- Viral potential
- Authenticity
- Kenyan cultural relevance

Give a score out of 10 and improvement recommendations.
"""
    )
