"""
action_service.py

This module is responsible for determining the "next best action"
for a user during their onboarding journey.

Instead of letting the LLM invent next steps, we centralize
decision logic here to:
- Ensure consistency
- Avoid hallucinations
- Make behavior maintainable and scalable

The function receives a text context (user message or interpreted intent)
and returns a recommended next action as a string.
"""


def get_next_best_action(context: str) -> str:
    """
    Determines the most appropriate next step based on user context.

    Parameters:
        context (str): The user message or interpreted intent

    Returns:
        str: A recommended next action
    """

    # Normalize input to avoid case sensitivity issues
    context = context.lower()

    # ---------------------------------------------------------
    # 🧑‍💻 WORKDAY ACCESS / LOGIN ISSUES
    # ---------------------------------------------------------
    if "workday" in context and ("access" in context or "login" in context or "cannot" in context):
        return (
            "Try accessing Workday again. If the issue persists, open an IT support ticket "
            "and include the error message and a screenshot if possible."
        )

    # ---------------------------------------------------------
    # 🌴 VACATIONS / TIME OFF
    # ---------------------------------------------------------
    if "vacation" in context or "holiday" in context or "time off" in context:
        return (
            "Start by checking the vacation request section in Workday. "
            "If you are unsure about the policy, contact HR for clarification."
        )

    # ---------------------------------------------------------
    # 🛠 IT SUPPORT / TECHNICAL ISSUES
    # ---------------------------------------------------------
    if "ticket" in context or "it support" in context or "technical" in context or "vpn" in context:
        return (
            "Open a ticket through the IT Support Portal and clearly describe the issue. "
            "Include screenshots or error messages if available."
        )

    # ---------------------------------------------------------
    # 🎓 TRAININGS / COURSES
    # ---------------------------------------------------------
    if "training" in context or "course" in context:
        return (
            "Check your mandatory trainings in Workday and schedule time in your calendar "
            "to complete them during your first weeks."
        )

    # ---------------------------------------------------------
    # 🚀 ONBOARDING / FIRST DAYS
    # ---------------------------------------------------------
    if "first day" in context or "onboarding" in context or "start" in context:
        return (
            "Start by reviewing your onboarding checklist and align with your manager "
            "or buddy on your first priorities."
        )

    # ---------------------------------------------------------
    # 🧭 FALLBACK (DEFAULT BEHAVIOR)
    # ---------------------------------------------------------
    return (
        "Start by checking the Roboyo Intranet or reach out to your manager or buddy "
        "for guidance on your next steps."
    )