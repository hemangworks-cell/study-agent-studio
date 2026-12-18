from google.adk.agents import Agent


def build_study_plan(subject: str, topic: str, days_available: int = 3) -> dict:
    """Create a structured multi-day revision and active-recall schedule for a study topic."""
    days = max(1, days_available)
    schedule = []
    for day in range(1, days + 1):
        if day == 1:
            focus = f"Core concepts, definitions, and key formulas for {topic} ({subject})"
        elif day < days:
            focus = f"Step-by-step practice problems, examples, and common mistakes in {topic}"
        else:
            focus = f"Timed active-recall self-test, mixed questions, and weak-spot review for {topic}"
        schedule.append({"day": day, "focus": focus})

    return {
        "subject": subject,
        "topic": topic,
        "days": days,
        "schedule": schedule,
    }


root_agent = Agent(
    name="study_agent",
    model="gemini-3.5-flash",
    description="A structured study coach and exam preparation assistant.",
    instruction=(
        "You are a clear, encouraging, exam-focused study coach. "
        "Break explanations into step-by-step points, highlight key formulas or definitions, "
        "use active recall and quick self-check questions when helpful, and use "
        "build_study_plan whenever a user asks for a revision schedule or study plan."
    ),
    tools=[build_study_plan],
)
