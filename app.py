import streamlit as st
import textwrap
from pathlib import Path
import base64


from utils.llm import generate_response
from utils.chat_storage import (
    load_conversations,
    create_conversation,
    update_conversation,
    delete_conversation,
    rename_conversation
)

logo_path = Path(__file__).parent / "assets" / "logo.png"

with open(logo_path, "rb") as image_file:
    logo_base64 = base64.b64encode(image_file.read()).decode()

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Career Assistant",
    page_icon=f"data:image/png;base64,{logo_base64}",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. CUSTOM PREMIUM CSS
# ==================================================

st.markdown(textwrap.dedent("""
<style>

/* ---------- GLOBAL THEME ---------- */

.stApp {
    background: #0B1020;
    color: #F1F5F9;
    color-scheme: dark;
    font-family: 'Inter', sans-serif;
}

[data-testid="stAppViewContainer"] {
    background: #0B1020;
}

[data-testid="stHeader"] {
    background: #0B1020 !important;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}


/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: #10172A !important;
    border-right: 1px solid #293653;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] hr {
    border-color: #34415F;
}


/* Sidebar buttons */

[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    min-height: 43px;
    text-align: left;
    background: #202B48 !important;
    color: #F1F5F9 !important;
    border: 1px solid #465477 !important;
    border-radius: 11px !important;
    font-weight: 500;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background: #34315E !important;
    border-color: #A78BFA !important;
    color: #FFFFFF !important;
}


/* Three-dot popover */

[data-testid="stSidebar"] [data-testid="stPopover"] > button {
    min-height: 43px;
    width: 100%;
    padding: 0 8px;
    text-align: center;
    background: #202B48 !important;
    color: #F1F5F9 !important;
    border: 1px solid #465477 !important;
    border-radius: 11px !important;
}

[data-testid="stSidebar"] [data-testid="stPopover"] > button:hover {
    background: #34315E !important;
    border-color: #A78BFA !important;
}


/* ---------- SIDEBAR COLLAPSE / EXPAND ICONS ---------- */

[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"],
[data-testid="stSidebarHeader"] button {
    background: #202B48 !important;
    color: #FFFFFF !important;
    border: 1px solid #6572A5 !important;
    border-radius: 8px !important;
    opacity: 1 !important;
    visibility: visible !important;
}

[data-testid="stSidebarCollapseButton"] svg,
[data-testid="collapsedControl"] svg,
[data-testid="stSidebarHeader"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    stroke: #FFFFFF !important;
}

[data-testid="stSidebarCollapseButton"]:hover,
[data-testid="collapsedControl"]:hover {
    background: #34315E !important;
}


/* ---------- MINIMAL AI WORKSPACE HEADER ---------- */

.workspace-header {
    margin: 12px 0 30px 0;
}

.workspace-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 28px;
    flex-wrap: wrap;
    gap: 12px;
}

.workspace-brand {
    display: flex;
    align-items: center;
    gap: 11px;
    color: #F8FAFC;
    font-size: 19px;
    font-weight: 700;
}

.brand-icon {
    width: 40px;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #25234D;
    border: 1px solid #51458A;
    border-radius: 12px;
    font-size: 21px;
}

.workspace-status {
    color: #86EFAC;
    background: #142C2A;
    border: 1px solid #28564B;
    border-radius: 20px;
    padding: 7px 13px;
    font-size: 11px;
    font-weight: 600;
}

.workspace-title {
    color: #F8FAFC;
    font-size: 34px;
    font-weight: 700;
    letter-spacing: -1px;
    margin: 0 0 9px 0;
}

.workspace-description {
    color: #A8B1C5;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 24px;
}


/* ---------- FEATURE CARDS ---------- */

.feature-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
    margin-top: 26px;
}

.feature-card {
    background: linear-gradient(145deg, #19243D, #151E35);
    border: 1px solid #303D5B;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    transition: all 0.25s ease;
}

.feature-card:hover {
    background: #202B48;
    border-color: #8B7BE0;
    transform: translateY(-3px);
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 13px;
}

.feature-title {
    color: #F1F5F9;
    font-size: 16px;
    font-weight: 600;
    margin-bottom: 7px;
}

.feature-description {
    color: #A8B1C5;
    font-size: 13px;
    line-height: 1.6;
}

@media (max-width: 600px) {
    .feature-grid {
        grid-template-columns: 1fr;
    }
}


/* ---------- CHAT HISTORY ---------- */

.sidebar-section-title {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.2px;
    margin: 24px 0 12px 4px;
}

.history-date {
    color: #64748B;
    font-size: 11px;
    font-weight: 600;
    margin: 15px 0 8px 4px;
}


/* ---------- CHAT MESSAGES ---------- */

[data-testid="stChatMessage"] {
    background: #19243D !important;
    border: 1px solid #465477 !important;
    border-radius: 16px !important;
    padding: 18px !important;
    margin-bottom: 14px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] label {
    color: #F1F5F9 !important;
}

[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4 {
    color: #C4B5FD !important;
}

[data-testid="stChatMessage"] a {
    color: #93C5FD !important;
}

[data-testid="stChatMessage"] pre {
    background: #0B1020 !important;
    border: 1px solid #344563 !important;
    border-radius: 10px !important;
}

[data-testid="stChatMessage"] code {
    color: #A5F3FC !important;
}

[data-testid="stChatMessage"] [data-testid="stChatMessageAvatar"] {
    background: #34315E;
    border-radius: 10px;
}


/* ---------- CHAT INPUT ---------- */

[data-testid="stBottom"] {
    background: #0B1020 !important;
}

[data-testid="stBottom"] > div {
    background: #0B1020 !important;
}

[data-testid="stBottomBlockContainer"] {
    background: #0B1020 !important;
    border-top: 1px solid #26334F;
}

[data-testid="stChatInput"] {
    background: #151E35 !important;
    border: 1px solid #6572A5 !important;
    border-radius: 16px !important;
}

[data-testid="stChatInput"] > div {
    background: #151E35 !important;
    border-radius: 16px !important;
}

[data-testid="stChatInput"] textarea {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    background: transparent !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #AAB6D0 !important;
    -webkit-text-fill-color: #AAB6D0 !important;
}


/* ---------- GENERAL BUTTONS ---------- */

.stButton > button {
    background: #202B48 !important;
    color: #F1F5F9 !important;
    border: 1px solid #465477 !important;
    border-radius: 11px !important;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #34315E !important;
    border-color: #A78BFA !important;
    color: #FFFFFF !important;
}


/* ---------- GENERAL TEXT ---------- */

[data-testid="stMarkdownContainer"] p {
    color: #E2E8F0;
    line-height: 1.75;
}

h1, h2, h3, h4 {
    color: #F8FAFC;
}

.stCaption {
    color: #AAB6D0 !important;
}

hr {
    border-color: #34415F !important;
}


/* ---------- FOOTER ---------- */

.footer {
    text-align: center;
    color: #8492B4;
    font-size: 12px;
    padding: 30px 0 10px;
}


/* ---------- RESPONSIVE DESIGN ---------- */

@media (max-width: 600px) {
    .feature-grid {
        grid-template-columns: 1fr;
    }

    .workspace-title {
        font-size: 27px;
    }

    .workspace-top {
        align-items: flex-start;
    }
}

</style>
"""), unsafe_allow_html=True)


# ==================================================
# 3. SESSION STATE AND CONVERSATION STORAGE
# ==================================================

# Load saved conversations when the app starts.
if "conversations" not in st.session_state:
    st.session_state.conversations = load_conversations()

# Create an initial conversation if the history is empty.
if not st.session_state.conversations:
    first_conversation = create_conversation()
    st.session_state.conversations = load_conversations()
    st.session_state.current_conversation_id = first_conversation["id"]

# Select the most recent conversation when no active chat is set.
if "current_conversation_id" not in st.session_state:
    st.session_state.current_conversation_id = (
        st.session_state.conversations[0]["id"]
    )

# Make sure the active conversation still exists.
conversation_ids = {
    conversation["id"]
    for conversation in st.session_state.conversations
}

if st.session_state.current_conversation_id not in conversation_ids:
    st.session_state.current_conversation_id = (
        st.session_state.conversations[0]["id"]
    )

# Load the selected conversation's messages only once per session.
if "messages" not in st.session_state:
    current_conversation = next(
        (
            conversation
            for conversation in st.session_state.conversations
            if conversation["id"] == st.session_state.current_conversation_id
        ),
        None
    )

    st.session_state.messages = (
        current_conversation.get("messages", [])
        if current_conversation
        else []
    )

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

if "rename_chat_id" not in st.session_state:
    st.session_state.rename_chat_id = None

if "active_feature" not in st.session_state:
    st.session_state.active_feature = None

def save_current_conversation():
    """Save the active conversation and refresh the sidebar data."""

    conversations = load_conversations()

    for conversation in conversations:
        if conversation["id"] == st.session_state.current_conversation_id:

            conversation["messages"] = st.session_state.messages

            # Use the first user message as the default conversation title.
            if conversation.get("title", "New Chat") == "New Chat":
                for message in st.session_state.messages:
                    if message["role"] == "user":
                        title = message["content"].strip()
                        if title:
                            conversation["title"] = (
                                title[:35] + ("..." if len(title) > 35 else "")
                            )
                        break

            update_conversation(conversation)
            break

    st.session_state.conversations = load_conversations()


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

   # Brand logo and name
    logo_path = Path(__file__).parent / "assets" / "logo.png"

    brand_col1, brand_col2 = st.columns(
        [0.30, 0.70],
        vertical_alignment="center"
    )

    with brand_col1:
        st.image(str(logo_path), width=65)

    with brand_col2:
        st.markdown(
            """
            <div style="
                font-size: 23px;
                font-weight: 700;
                color: #F8FAFC;
            ">
                CareerAI
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption("YOUR PERSONAL AI COMPANION")
    

       

    st.divider()

    # Chat History
    st.markdown("### 💬 Chat History")

    # Always read the latest saved list before drawing the history.
    st.session_state.conversations = load_conversations()

    # Hide empty conversations titled "New Chat" from the history list.
    # This keeps the top New Chat action from appearing a second time below.
    visible_conversations = [
        conversation
        for conversation in st.session_state.conversations
        if conversation.get("messages")
        or conversation.get("title", "New Chat") != "New Chat"
    ]

    if not visible_conversations:
        st.caption("Your conversations will appear here.")

    else:
        for conversation in visible_conversations:

            conversation_id = conversation["id"]
            title = conversation.get("title", "New Chat")

            if conversation_id == st.session_state.current_conversation_id:
                button_label = f"● {title}"
            else:
                button_label = f"◉ {title}"

            # Conversation title and three-dot menu share one row.
            col1, col2 = st.columns([0.85, 0.15], gap="small")

            with col1:
                if st.button(
                    button_label,
                    key=f"history_{conversation_id}",
                    use_container_width=True
                ):
                    # Save the currently open chat before switching.
                    save_current_conversation()

                    selected_conversation = next(
                        (
                            chat for chat in load_conversations()
                            if chat["id"] == conversation_id
                        ),
                        None
                    )

                    if selected_conversation:
                        st.session_state.current_conversation_id = conversation_id
                        st.session_state.messages = selected_conversation.get(
                            "messages", []
                        )
                        st.session_state.pending_question = None
                        st.session_state.rename_chat_id = None

                    st.rerun()

            with col2:
                # ChatGPT-style options menu on the same row.
                with st.popover("⋯", help="Conversation options"):

                    if st.session_state.rename_chat_id == conversation_id:

                        new_title = st.text_input(
                            "Conversation name",
                            value=title,
                            key=f"rename_input_{conversation_id}"
                        )

                        if st.button(
                            "Save",
                            key=f"save_rename_{conversation_id}",
                            use_container_width=True
                        ):
                            if new_title.strip():
                                rename_conversation(
                                    conversation_id,
                                    new_title.strip()
                                )

                                st.session_state.rename_chat_id = None
                                st.session_state.conversations = load_conversations()
                                st.rerun()
                            else:
                                st.warning("Please enter a conversation name.")

                        if st.button(
                            "Cancel",
                            key=f"cancel_rename_{conversation_id}",
                            use_container_width=True
                        ):
                            st.session_state.rename_chat_id = None
                            st.rerun()

                    else:
                        if st.button(
                            "✏️ Rename",
                            key=f"rename_{conversation_id}",
                            use_container_width=True
                        ):
                            st.session_state.rename_chat_id = conversation_id
                            st.rerun()

                    if st.button(
                        "🗑️ Delete",
                        key=f"delete_{conversation_id}",
                        use_container_width=True
                    ):
                        # Save the active chat before deleting any chat.
                        save_current_conversation()

                        delete_conversation(conversation_id)
                        st.session_state.conversations = load_conversations()

                        # If the active chat was deleted, open the newest remaining one.
                        if conversation_id == st.session_state.current_conversation_id:

                            if st.session_state.conversations:
                                latest = st.session_state.conversations[0]
                                st.session_state.current_conversation_id = latest["id"]
                                st.session_state.messages = latest.get("messages", [])

                            else:
                                replacement = create_conversation()
                                st.session_state.conversations = load_conversations()
                                st.session_state.current_conversation_id = replacement["id"]
                                st.session_state.messages = []

                        st.session_state.pending_question = None
                        st.session_state.rename_chat_id = None
                        st.rerun()

    st.divider()

    # Explore
    st.markdown("### ✨ Explore")

    examples = [
        "Explain OOP concepts in Java",
        "Prepare me for a Java interview",
        "Explain Python list comprehensions",
        "Improve my resume summary"
    ]

    for index, question in enumerate(examples):
        if st.button(
            question,
            key=f"example_{index}",
            use_container_width=True
        ):
            st.session_state.pending_question = question

    st.divider()

    # Clear Conversation
    if st.button(
        "🗑️ Clear conversation",
        key="clear_conversation",
        use_container_width=True
    ):
        # Clear only the active conversation.
        st.session_state.messages = []
        save_current_conversation()
        st.session_state.pending_question = None
        st.session_state.rename_chat_id = None
        st.rerun()

    st.divider()

    # About
    st.markdown("### ⚙️ About")
    st.caption("⚡ Powered by Ollama")
    st.caption("🧠 Qwen 2.5 1.5B")
    st.caption("🔒 Runs locally on your computer")


# ==================================================
# 5. MINIMAL AI WORKSPACE HEADER
# ==================================================

st.markdown(
    textwrap.dedent(f"""
    <div class="workspace-header">
    <div class="workspace-top">
    <div class="workspace-brand">
    <img
    src="data:image/png;base64,{logo_base64}"
    style="width:55px; height:55px; object-fit:contain;"
     >
    <span>CareerAI</span>
    </div>
    <div class="workspace-status">
    ● Local AI · Qwen 2.5
    </div>
    </div>

    <h1 class="workspace-title">AI Career Assistant</h1>

    <p class="workspace-description">
    Your workspace for programming, technical interviews
    and career growth.
    </p>

    <div class="feature-grid">
    <div class="feature-card">
    <div class="feature-icon">⌘</div>
    <div class="feature-title">Programming Tutor</div>
    <div class="feature-description">
    Learn programming concepts, solve coding problems
    and understand code step by step.
    </div>
    </div>

    <div class="feature-card">
    <div class="feature-icon">💻</div>
    <div class="feature-title">Technical Interview</div>
    <div class="feature-description">
    Practice technical questions, coding challenges
    and prepare for developer interviews.
    </div>
    </div>

    <div class="feature-card">
    <div class="feature-icon">📄</div>
    <div class="feature-title">Resume Assistant</div>
    <div class="feature-description">
    Improve your resume summary, project descriptions
    and technical skills.
    </div>
    </div>

    <div class="feature-card">
    <div class="feature-icon">💬</div>
    <div class="feature-title">HR Interview</div>
    <div class="feature-description">
    Prepare self-introductions, HR questions
    and confident interview answers.
    </div>
    </div>
    </div>
    </div>
    """),
    unsafe_allow_html=True
)




# ==================================================
# 6. WELCOME SECTION
# ==================================================

if not st.session_state.messages:
    st.markdown("### 👋 What would you like to learn today?")

    st.caption(
        "Choose a topic from the sidebar or start "
        "a conversation below."
    )


# ==================================================
# 7. DISPLAY CHAT HISTORY
# ==================================================

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==================================================
# 8. CHAT INPUT
# ==================================================

user_input = st.chat_input(
    "Ask anything about programming, interviews or careers..."
)

# A selected Explore question is handled like a normal chat input.
if st.session_state.pending_question is not None:
    user_input = st.session_state.pending_question
    st.session_state.pending_question = None


# ==================================================
# 9. GENERATE AI RESPONSE
# ==================================================

if user_input:

    # Add and immediately save the user's message.
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    save_current_conversation()

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        response_placeholder.markdown("✨ Thinking...")

        try:
            answer = generate_response(st.session_state.messages)

            response_placeholder.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            # Save the completed assistant response.
            save_current_conversation()

        except Exception as error:
            response_placeholder.error(
                "Unable to generate a response. "
                "Please check whether Ollama is running "
                "and the Qwen model is available."
            )

            with st.expander("Technical details"):
                st.code(str(error))


# ==================================================
# 10. FOOTER
# ==================================================

st.markdown(
    textwrap.dedent("""
    <div class="footer">
    AI Career Assistant · Built with Python,
    Streamlit & Ollama
    </div>
    """),
    unsafe_allow_html=True
)
