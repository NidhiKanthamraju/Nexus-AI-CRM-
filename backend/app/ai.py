from .config import settings

def answer(prompt: str, context: dict) -> str:
    if settings.anthropic_api_key:
        try:
            import anthropic
            client=anthropic.Anthropic(api_key=settings.anthropic_api_key)
            response=client.messages.create(model=settings.anthropic_model,max_tokens=500,system="You are Nexus AI, a concise and commercially minded CRM copilot. Use only the supplied CRM context; clearly say when data is insufficient. Give practical next steps.",messages=[{"role":"user","content":f"CRM DATA: {context}\n\nREQUEST: {prompt}"}])
            return "\n".join(block.text for block in response.content if getattr(block,"type",None)=="text")
        except Exception as exc:
            return f"Claude could not be reached ({type(exc).__name__}). Check ANTHROPIC_API_KEY and try again. Demo insight: prioritize follow-up with at-risk accounts and high-value open opportunities."
    p=prompt.lower()
    if "email" in p or "draft" in p: return "Subject: Checking in on your goals\n\nHi there,\n\nI wanted to check in and see how things are progressing. Based on your recent activity, I think there may be an opportunity for us to help you get even more value. Would you be open to a quick conversation this week?\n\nBest,\nAlex"
    if "risk" in p or "churn" in p: return f"Retention watchlist: {', '.join(context.get('at_risk',[]) or ['No accounts currently flagged'])}. Recommended action: schedule a personal check-in, review recent orders, and offer a relevant success session."
    return f"Here's your CRM snapshot: {context.get('customers',0)} customers, {context.get('leads',0)} active leads, {context.get('orders',0)} orders and ${context.get('pipeline',0):,.0f} in open pipeline.\n\nRecommended next steps:\n1. Prioritize high-intent leads and deals with upcoming close dates.\n2. Contact at-risk customers with a personal check-in.\n3. Review open proposals and log the next action for each account.\n\nConnect your Claude API key to enable context-aware natural-language answers."
