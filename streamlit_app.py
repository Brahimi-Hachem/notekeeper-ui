import json
import os
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

import streamlit as st
from src.ui_components import render_auth_card, render_header, note_card, TOKENS

DEFAULT_API_URL = st.secrets.get("API_URL") or os.environ.get("API_URL") or "http://127.0.0.1:8000"
PAGES = ["Register", "Login", "Dashboard", "Notes", "Tags"]


def api_request(path, method="GET", payload=None, token=None, base_url=DEFAULT_API_URL):
    url = urllib.parse.urljoin(base_url, path)
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request) as response:
            raw = response.read().decode("utf-8")
            if raw:
                return response.status, json.loads(raw)
            return response.status, None
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8")
        try:
            message = json.loads(body)
        except ValueError:
            message = body
        return error.code, message
    except urllib.error.URLError as error:
        return None, str(error.reason)


def show_error(message):
    st.error(message)


def show_success(message):
    st.success(message)


def clear_edit_state():
    for key in ["edit_note_id", "edit_title", "edit_content"]:
        if key in st.session_state:
            del st.session_state[key]


def inject_global_styles():
    st.markdown(
        """
        <style>
        .nk-header { padding: 32px 24px; background: #ffffff; border-radius: 20px; box-shadow: 0 18px 60px rgba(15, 23, 42, 0.08); margin-bottom: 24px; }
        .nk-page-title { margin: 0; font-size: 2.35rem; font-weight: 800; color: #0f172a; letter-spacing: -0.04em; }
        .nk-subtitle { margin: 10px 0 0 0; color: #475569; font-size: 1rem; line-height: 1.75; }
        .nk-panel { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 18px; padding: 28px; box-shadow: 0 16px 40px rgba(15, 23, 42, 0.05); margin-bottom: 24px; }
        .nk-card { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 18px; padding: 22px; box-shadow: 0 10px 30px rgba(15, 23, 42, 0.05); margin-bottom: 18px; }
        .nk-card-header { display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-bottom: 12px; }
        .nk-card-title { font-size: 1.15rem; font-weight: 700; margin: 0; color: #0f172a; }
        .nk-card-copy { color: #475569; margin: 0 0 14px 0; line-height: 1.75; }
        .nk-card-meta { font-size: 0.9rem; color: #64748b; }
        .nk-card-tags { display: flex; flex-wrap: wrap; gap: 0.5rem; }
        .nk-tag { display: inline-flex; align-items: center; justify-content: center; padding: 0.45rem 0.85rem; background: #f1f5f9; color: #334155; border-radius: 999px; font-size: 0.85rem; }
        .nk-pill { display: inline-flex; align-items: center; justify-content: center; gap: 0.4rem; border-radius: 999px; border: 1px solid #e2e8f0; background: #ffffff; color: #0f172a; padding: 0.65rem 0.95rem; margin-right: 0.75rem; margin-bottom: 0.75rem; }
        .stTextInput>div>div>input, .stTextArea>div>div>textarea { border-radius: 14px !important; border: 1px solid #cbd5e1 !important; padding: 0.9rem !important; }
        .stButton>button { border-radius: 999px !important; padding: 0.85rem 1.4rem !important; font-weight: 600 !important; }
        .stButton>button:hover { opacity: 0.95 !important; }
        .stButton>button[kind='primary'] { background-color: #0f766e !important; color: white !important; border-color: #0f766e !important; }
        .css-1d391kg { background-color: transparent !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def fetch_notes() -> list:
    status, payload = api_request(
        "/notes/",
        method="GET",
        token=st.session_state.token,
        base_url=st.session_state.api_url,
    )
    return payload if status == 200 and isinstance(payload, list) else []


def fetch_tags() -> list:
    status, payload = api_request(
        "/tags/",
        method="GET",
        token=st.session_state.token,
        base_url=st.session_state.api_url,
    )

    if status == 200 and isinstance(payload, list):
        return payload

    notes = fetch_notes()
    tag_set = set()
    for note in notes:
        if isinstance(note.get("tags"), list):
            tag_set.update(note["tags"])
    return sorted(tag_set)


def register_page():
    st.subheader("Create an account")
    st.markdown("Build your private note collection and access it anywhere.")
    cols = st.columns([1, 2, 1])
    with cols[1]:
        render_auth_card(
            "Secure note storage",
            "Create an account to keep your ideas, projects, and reference notes in one polished workspace.",
        )
        with st.form("register_form"):
            email = st.text_input("Email", key="register_email")
            password = st.text_input("Password", type="password", key="register_password")
            submit = st.form_submit_button("Create account")

        if submit:
            if not email or not password:
                show_error("Email and password are required.")
                return

            status, payload = api_request(
                "/auth/register",
                method="POST",
                payload={"email": email, "password": password},
                base_url=st.session_state.api_url,
            )

            if status == 201:
                show_success("Registration succeeded. You can now log in.")
                st.session_state.page = "Login"
                st.experimental_rerun()
            else:
                show_error(f"Registration failed: {payload}")


def login_page():
    st.subheader("Welcome back")
    st.markdown("Sign in to manage your notes and stay organized.")
    cols = st.columns([1, 2, 1])
    with cols[1]:
        render_auth_card(
            "Return to your notes",
            "Log in to continue editing notes, tracking tags, and reviewing your latest work.",
        )
        with st.form("login_form"):
            email = st.text_input("Email", key="login_email")
            password = st.text_input("Password", type="password", key="login_password")
            submit = st.form_submit_button("Sign in")

        if submit:
            if not email or not password:
                show_error("Email and password are required.")
                return

            status, payload = api_request(
                "/auth/login",
                method="POST",
                payload={"email": email, "password": password},
                base_url=st.session_state.api_url,
            )

            if status == 200:
                st.session_state.token = payload["access_token"]
                st.session_state.user_email = email
                st.session_state.page = "Dashboard"
                show_success("Logged in successfully.")
                st.experimental_rerun()
            else:
                show_error(f"Login failed: {payload}")


def create_note_form():
    with st.expander("Create a new note", expanded=False):
        title = st.text_input("Title", key="new_title")
        content = st.text_area("Content", key="new_content", height=160)
        if st.button("Create note"):
            if not title or not content:
                show_error("Title and content are required.")
                return

            status, payload = api_request(
                "/notes/",
                method="POST",
                payload={"title": title, "content": content},
                token=st.session_state.token,
                base_url=st.session_state.api_url,
            )

            if status == 201:
                show_success("Note created successfully.")
                st.session_state.new_title = ""
                st.session_state.new_content = ""
                st.experimental_rerun()
            else:
                show_error(f"Create note failed: {payload}")


def update_note_form():
    note_id = st.session_state.get("edit_note_id")
    if not note_id:
        return

    st.subheader("Edit note")
    with st.form("edit_note_form"):
        title = st.text_input("Title", value=st.session_state.get("edit_title", ""), key="edit_title")
        content = st.text_area("Content", value=st.session_state.get("edit_content", ""), key="edit_content", height=180)
        submit = st.form_submit_button("Save changes")

    if submit:
        if not title or not content:
            show_error("Title and content are required.")
            return

        status, payload = api_request(
            f"/notes/{note_id}",
            method="PUT",
            payload={"title": title, "content": content},
            token=st.session_state.token,
            base_url=st.session_state.api_url,
        )

        if status == 200:
            show_success("Note updated successfully.")
            clear_edit_state()
            st.experimental_rerun()
        else:
            show_error(f"Update failed: {payload}")

    if st.button("Cancel edit"):
        clear_edit_state()
        st.experimental_rerun()


def format_timestamp(value: str | None) -> str:
    if not value:
        return "unknown"

    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return value

    return parsed.strftime("%Y-%m-%d %H:%M")


def render_note_card(note: dict):
    note_copy = note.copy()
    note_copy["created_at"] = format_timestamp(note.get("created_at"))
    note_copy["updated_at"] = format_timestamp(note.get("updated_at"))

    card_col, action_col = st.columns([16, 3], gap="large")
    with card_col:
        note_card(note_copy)
    with action_col:
        if st.button("Edit", key=f"edit_{note['id']}"):
            st.session_state.edit_note_id = note["id"]
            st.session_state.edit_title = note.get("title", "")
            st.session_state.edit_content = note.get("content", "")
            st.experimental_rerun()
        if st.button("Delete", key=f"delete_{note['id']}"):
            st.session_state._delete_note = note["id"]
            st.experimental_rerun()


def list_notes(filter_text: str = ""):
    notes = fetch_notes()
    if filter_text:
        ft = filter_text.lower()
        notes = [
            note
            for note in notes
            if ft in note.get("title", "").lower() or ft in note.get("content", "").lower()
        ]

    if not notes:
        st.info("No notes found. Create one to get started.")
        return

    for note in notes:
        st.divider()
        render_note_card(note)


def dashboard_page():
    user = st.session_state.get("user_email") or "there"
    st.subheader(f"Good morning, {user}")
    st.markdown("Track your note activity and quickly jump back into recent work.")

    notes = fetch_notes()
    total_notes = len(notes)
    tag_set = set()
    for note in notes:
        if isinstance(note.get("tags"), list):
            tag_set.update(note["tags"])

    total_tags = len(tag_set)
    recent_text = "—"
    if notes:
        dates = [note.get("updated_at") or note.get("created_at") for note in notes if note.get("updated_at") or note.get("created_at")]
        if dates:
            recent_text = format_timestamp(max(dates))

    cols = st.columns([1, 1, 2])
    cols[0].metric("Total notes", total_notes)
    cols[1].metric("Total tags", total_tags)
    cols[2].metric("Recently updated", recent_text)

    if tag_set:
        tag_html = "".join(f"<span class='nk-pill'>{tag}</span>" for tag in sorted(tag_set))
        st.markdown(f"<div class='nk-card-copy'>{tag_html}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("Recent notes")
    if not notes:
        st.info("No notes yet. Create your first note to begin.")
        return

    recent_notes = sorted(notes, key=lambda n: n.get("updated_at") or n.get("created_at") or "", reverse=True)[:6]
    for note in recent_notes:
        render_note_card(note)


def tags_page():
    st.subheader("Tags")
    tags = fetch_tags()
    if not tags:
        st.info("No tags found. Add tags to notes or check your backend.")
        return

    selected_tag = st.session_state.get("selected_tag", "All")
    tag_columns = st.columns(3)
    for index, tag in enumerate(tags):
        column = tag_columns[index % len(tag_columns)]
        if column.button(tag, key=f"tag_{tag}"):
            st.session_state.selected_tag = tag
            st.experimental_rerun()

    if st.button("Show all tags", key="clear_selected_tag"):
        st.session_state.selected_tag = "All"
        st.experimental_rerun()

    if selected_tag != "All":
        st.info(f"Showing notes tagged: {selected_tag}")

    notes = fetch_notes()
    if selected_tag != "All":
        notes = [note for note in notes if selected_tag in note.get("tags", [])]

    if not notes:
        st.info("No notes match this tag.")
        return

    for note in notes:
        st.divider()
        render_note_card(note)


def delete_note(note_id):
    status, payload = api_request(
        f"/notes/{note_id}",
        method="DELETE",
        token=st.session_state.token,
        base_url=st.session_state.api_url,
    )
    if status == 200:
        show_success("Note deleted successfully.")
        clear_edit_state()
        st.experimental_rerun()
    else:
        show_error(f"Delete failed: {payload}")


def notes_page():
    if not st.session_state.token:
        st.warning("Please log in first to access notes.")
        return

    st.subheader("Your notes")
    top_cols = st.columns([3, 1])
    with top_cols[1]:
        if st.button("Logout"):
            st.session_state.token = None
            st.session_state.user_email = None
            st.session_state.selected_tag = "All"
            clear_edit_state()
            st.session_state.page = "Login"
            st.experimental_rerun()

    search = st.text_input("Search notes", key="search_notes")

    if st.session_state.get("edit_note_id"):
        update_note_form()

    create_note_form()
    list_notes(filter_text=search)

    if st.session_state.get("_delete_note"):
        nid = st.session_state.get("_delete_note")
        st.warning("Are you sure you want to delete this note? This action cannot be undone.")
        c1, c2 = st.columns([1, 1])
        if c1.button("Confirm delete"):
            del st.session_state["_delete_note"]
            delete_note(nid)
        if c2.button("Cancel"):
            del st.session_state["_delete_note"]


def app():
    st.set_page_config(page_title="NoteKeeper UI", page_icon="📝", layout="wide")
    inject_global_styles()
    render_header("NoteKeeper", "A simple, focused note-taking app")

    if "api_url" not in st.session_state:
        st.session_state.api_url = DEFAULT_API_URL
    if "token" not in st.session_state:
        st.session_state.token = None
    if "user_email" not in st.session_state:
        st.session_state.user_email = None
    if "page" not in st.session_state:
        st.session_state.page = "Login"
    if "edit_note_id" not in st.session_state:
        st.session_state.edit_note_id = None
    if "edit_title" not in st.session_state:
        st.session_state.edit_title = ""
    if "edit_content" not in st.session_state:
        st.session_state.edit_content = ""
    if "selected_tag" not in st.session_state:
        st.session_state.selected_tag = "All"

    st.sidebar.title("Notekeeper")
    st.sidebar.caption("Your personal knowledge workspace")

    if st.session_state.token:
        nav = ["Dashboard", "Notes", "Tags"]
    else:
        nav = ["Login", "Register"]

    default_index = nav.index(st.session_state.page) if st.session_state.page in nav else 0
    st.session_state.page = st.sidebar.radio("Menu", nav, index=default_index)

    st.sidebar.divider()
    st.sidebar.markdown("**Backend API URL**")
    st.sidebar.markdown(f"<small>{st.session_state.api_url}</small>", unsafe_allow_html=True)
    st.sidebar.divider()

    if st.session_state.token:
        st.sidebar.markdown("---")
        st.sidebar.caption(f"Signed in as {st.session_state.user_email}")
        if st.sidebar.button("Logout"):
            st.session_state.token = None
            st.session_state.user_email = None
            st.session_state.selected_tag = "All"
            clear_edit_state()
            st.session_state.page = "Login"
            st.experimental_rerun()
    else:
        st.sidebar.info("Not logged in")

    if st.session_state.page == "Register":
        register_page()
    elif st.session_state.page == "Login":
        login_page()
    elif st.session_state.page == "Dashboard":
        dashboard_page()
    elif st.session_state.page == "Tags":
        tags_page()
    else:
        notes_page()


if __name__ == "__main__":
    app()
