import re
from datetime import datetime, timedelta
import chainlit as cl

from database_auth import create_user, verify_user
from database import load_db, save_db
from user_profile import load_profile, save_profile
from graph.workflow import create_workflow
from memory.vector_store import get_vector_store
from langchain_core.documents import Document


# ===============================
# Initialize Systems
# ===============================

vector_store = get_vector_store()
app_graph = create_workflow()


# ===============================
# 🚀 On Chat Start
# ===============================

@cl.on_chat_start
async def start():
    cl.user_session.set("authenticated", False)
    cl.user_session.set("user", None)

    await cl.Message(
        content="""
# 🔐 Welcome to AI Executive Productivity Assistant

Please choose:

👉 Type **signup** to create account  
👉 Type **login** to access account
"""
    ).send()


# ===============================
# 💬 On Message
# ===============================

@cl.on_message
async def main(message: cl.Message):

    user_text = message.content.strip()
    lower_text = user_text.lower()

    # =============================
    # 🔐 SIGNUP FLOW
    # =============================

    if lower_text == "signup":
        cl.user_session.set("awaiting_signup_username", True)
        await cl.Message(content="Enter Username:").send()
        return

    if cl.user_session.get("awaiting_signup_username"):
        cl.user_session.set("signup_username", user_text)
        cl.user_session.set("awaiting_signup_username", False)
        cl.user_session.set("awaiting_signup_password", True)
        await cl.Message(content="Enter Password:").send()
        return

    if cl.user_session.get("awaiting_signup_password"):
        username = cl.user_session.get("signup_username")
        password = user_text

        if create_user(username, password):
            await cl.Message(content="✅ Signup successful! Now type login.").send()
        else:
            await cl.Message(content="❌ Username already exists.").send()

        cl.user_session.set("awaiting_signup_password", False)
        return

    # =============================
    # 🔐 LOGIN FLOW
    # =============================

    if lower_text == "login":
        cl.user_session.set("awaiting_login_username", True)
        await cl.Message(content="Enter Username:").send()
        return

    if cl.user_session.get("awaiting_login_username"):
        cl.user_session.set("login_username", user_text)
        cl.user_session.set("awaiting_login_username", False)
        cl.user_session.set("awaiting_login_password", True)
        await cl.Message(content="Enter Password:").send()
        return

    if cl.user_session.get("awaiting_login_password"):
        username = cl.user_session.get("login_username")
        password = user_text

        user = verify_user(username, password)

        if user:
            cl.user_session.set("authenticated", True)
            cl.user_session.set("user", username)

            await cl.Message(content=f"""
# 🤖 Welcome {username}!

I can help you with:

📅 Schedule Meetings  
✉️ Draft Emails  
🔍 Research Topics  
📊 Productivity Analytics  

To schedule a meeting use:
Schedule meeting 2026-02-21 14:30  

Type **dashboard** to see analytics.
""").send()

        else:
            await cl.Message(content="❌ Invalid credentials.").send()

        cl.user_session.set("awaiting_login_password", False)
        return

    # =============================
    # 🔒 CHECK AUTHENTICATION
    # =============================

    authenticated = cl.user_session.get("authenticated", False)
    current_user = cl.user_session.get("user")

    if not authenticated:
        await cl.Message(content="⚠️ Please login first.").send()
        return

    # =============================
    # 👤 PERSONALIZATION
    # =============================

    profile = load_profile()

    if "my name is" in lower_text:
        name = lower_text.replace("my name is", "").strip().title()
        profile["name"] = name
        save_profile(profile)

        await cl.Message(content=f"Nice to meet you, {name}! 😊").send()
        return

    if "i prefer formal emails" in lower_text:
        profile["email_tone"] = "formal"
        save_profile(profile)
        await cl.Message(content="Formal email tone enabled.").send()
        return

    if "i prefer casual emails" in lower_text:
        profile["email_tone"] = "casual"
        save_profile(profile)
        await cl.Message(content="Casual email tone enabled.").send()
        return

    # =============================
    # 📅 MEETING SCHEDULING
    # =============================

    datetime_match = re.search(
        r"\d{4}-\d{2}-\d{2}.*\d{2}:\d{2}",
        user_text
    )

    if "schedule" in lower_text and datetime_match:

        raw_datetime = datetime_match.group()

        clean_datetime = re.search(
            r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}",
            raw_datetime
        )

        if clean_datetime:
            meeting_time = clean_datetime.group()
        else:
            meeting_time = raw_datetime.replace("at", "").strip()

        db = load_db()

        if "meetings" not in db:
            db["meetings"] = []

        db["meetings"].append({
            "title": "Scheduled Meeting",
            "time": meeting_time,
            "user": current_user
        })

        save_db(db)

        await cl.Message(content=f"""
## 📅 Meeting Scheduled Successfully

🗓 Time: {meeting_time}
""").send()

        return

    # =============================
    # 📊 DASHBOARD
    # =============================

    if lower_text == "dashboard":

        current_user = cl.user_session.get("user")

        if not current_user:
            await cl.Message(content="⚠️ Session expired. Please login again.").send()
            return

        db = load_db()
        meetings = db.get("meetings", [])

        user_meetings = [
            m for m in meetings if m.get("user") == current_user
        ]

        now = datetime.now()
        week_ago = now - timedelta(days=7)

        weekly_count = 0

        for m in user_meetings:
            try:
                meeting_time = datetime.strptime(
                    m["time"],
                    "%Y-%m-%d %H:%M"
                )

                if meeting_time >= week_ago:
                    weekly_count += 1

            except:
                continue

        productivity_score = min(100, weekly_count * 20)

        await cl.Message(content=f"""
# 📊 Executive Dashboard

👤 User: {current_user}

📅 Total Meetings: {len(user_meetings)}
📅 Meetings This Week: {weekly_count}

📈 Weekly Productivity Score: {productivity_score}/100
""").send()

        return

    # =============================
    # 🤖 AI WORKFLOW
    # =============================

    docs = vector_store.similarity_search(user_text, k=2)

    memory_context = "\n".join(
        [doc.page_content for doc in docs]
    )

    enhanced_input = f"""
Previous Context:
{memory_context}

Current Request:
{user_text}
"""

    result = app_graph.invoke({"input": enhanced_input})
    final_output = result.get("output", "")

    vector_store.add_documents([
        Document(
            page_content=f"User: {user_text}\nAssistant: {final_output}"
        )
    ])

    await cl.Message(content=final_output).send()