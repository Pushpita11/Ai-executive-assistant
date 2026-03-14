def reminder_agent(state):
    schedule = state.get("schedule", "No schedule found.")
    reminder_message = f"Reminder has been created for: {schedule}"
    return {"reminder": reminder_message}