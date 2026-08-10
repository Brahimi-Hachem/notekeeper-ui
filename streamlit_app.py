import json
import os
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

import streamlit as st
from src.ui_components import render_header, note_card, TOKENS

DEFAULT_API_URL = os.environ.get("API_URL", "http://127.0.0.1:8000")
PAGES = ["Register", "Login", "Notes"]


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


def register_page():
    st.subheader("Create an account")
    cols = st.columns([1, 2, 1])
    with cols[1]:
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
            else:
                show_error(f"Registration failed: {payload}")


def login_page():
    st.subheader("Welcome back")
    cols = st.columns([1, 2, 1])
    with cols[1]:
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
                st.session_state.page = "Notes"
                show_success("Logged in successfully.")
            else:
                show_error(f"Login failed: {payload}")


def create_note_form():
    with st.expander("Create a new note", expanded=False):
        title = st.text_input("Title", key="new_title")
        content = st.text_area("Content", key="new_content")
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
                clear_edit_state()
            else:
                show_error(f"Create note failed: {payload}")


def update_note_form():
    note_id = st.session_state.get("edit_note_id")
    if not note_id:
        return

    st.subheader("Edit note")
    with st.form("edit_note_form"):
        title = st.text_input("Title", value=st.session_state.get("edit_title", ""), key="edit_title")
        content = st.text_area("Content", value=st.session_state.get("edit_content", ""), key="edit_content")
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
        else:
            show_error(f"Update failed: {payload}")

    if st.button("Cancel edit"):
        clear_edit_state()


def format_timestamp(value: str | None) -> str:
    if not value:
        return "unknown"

    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return value

    return parsed.strftime("%Y-%m-%d %H:%M")


def render_note_card(note: dict):
    # delegate rendering to ui component
    # normalize timestamps for display
    note_copy = note.copy()
    note_copy["created_at"] = format_timestamp(note.get("created_at"))
    note_copy["updated_at"] = format_timestamp(note.get("updated_at"))
    note_card(note_copy)
    # handle deletion flag set by component
    if st.session_state.get("_delete_note") == note["id"]:
        del st.session_state["_delete_note"]
        delete_note(note["id"])


def list_notes(filter_text: str = ""):
    status, payload = api_request(
        "/notes/",
        method="GET",
        token=st.session_state.token,
        base_url=st.session_state.api_url,
    )

    if status == 200 and isinstance(payload, list):
        notes = payload
        if filter_text:
            ft = filter_text.lower()
            notes = [n for n in notes if ft in n.get("title", "").lower() or ft in n.get("content", "").lower()]

        if not notes:
            st.info("No notes match your query.")
            return

        for note in notes:
            st.divider()
            render_note_card(note)
    else:
        show_error(f"Could not load notes: {payload}")


    def dashboard_page():
        # Simple dashboard: greeting, stats and recent notes
        user = st.session_state.get("user_email") or "there"
        st.subheader(f"Good morning, {user}")
        st.markdown("Here's what's happening with your notes.")

        # Fetch notes
        status, payload = api_request(
            "/notes/",
            method="GET",
            token=st.session_state.token,
            base_url=st.session_state.api_url,
        )

        notes = []
        if status == 200 and isinstance(payload, list):
            notes = payload

        total_notes = len(notes)
        # derive tags if present on notes
        tag_set = set()
        for n in notes:
            for t in n.get("tags", []) if isinstance(n.get("tags"), list) else []:
                tag_set.add(t)

        total_tags = len(tag_set)

        # stats row
        cols = st.columns([1, 1, 2])
        cols[0].metric("Total notes", total_notes)
        cols[1].metric("Total tags", total_tags)
        recent_text = "—"
        if notes:
            # find most recently updated note
            dates = [n.get("updated_at") or n.get("created_at") for n in notes]
            dates = [d for d in dates if d]
            if dates:
                recent_text = format_timestamp(max(dates))
        cols[2].metric("Recently updated", recent_text)

        st.markdown("---")
        st.subheader("Recent notes")
        if not notes:
            st.info("No notes yet.")
            return

        for note in sorted(notes, key=lambda n: n.get("updated_at") or n.get("created_at") or "", reverse=True)[:6]:
            render_note_card(note)


    def tags_page():
        st.subheader("Tags")
        # Try tags endpoint first
        status, payload = api_request(
            "/tags/",
            method="GET",
            token=st.session_state.token,
            base_url=st.session_state.api_url,
        )

        tags = []
        if status == 200 and isinstance(payload, list):
            tags = payload
        else:
            # fallback: collect tags from notes
            s, p = api_request("/notes/", method="GET", token=st.session_state.token, base_url=st.session_state.api_url)
            if s == 200 and isinstance(p, list):
                tag_set = set()
                for n in p:
                    for t in n.get("tags", []) if isinstance(n.get("tags"), list) else []:
                        tag_set.add(t)
                tags = sorted(list(tag_set))

        if not tags:
            st.info("No tags found. The API may not expose tags, or you have no tags yet.")
            return

        for t in tags:
            st.button(t, key=f"tag_{t}")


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


def notes_page():
    if not st.session_state.token:
        st.warning("Please log in first to access notes.")
        return
    st.header("Your Notes")
    top_cols = st.columns([3, 1])
    with top_cols[1]:
        if st.button("Logout"):
            st.session_state.token = None
            st.session_state.user_email = None
            clear_edit_state()
            st.session_state.page = "Login"

    search = st.text_input("Search notes", key="search_notes")

    if st.session_state.get("edit_note_id"):
        update_note_form()

    create_note_form()
    list_notes(filter_text=search)

    # deletion confirmation flow
    if st.session_state.get("_delete_note"):
        nid = st.session_state.get("_delete_note")
        st.warning("Are you sure you want to delete this note? This action cannot be undone.")
        c1, c2 = st.columns([1, 1])
        if c1.button("Confirm delete"):
            del st.session_state["_delete_note"]
            delete_note(nid)
            st.success("Note deleted")
            st.experimental_rerun()
        if c2.button("Cancel"):
            del st.session_state["_delete_note"]


def app():
    st.set_page_config(page_title="NoteKeeper UI", page_icon="📝", layout="wide")
    # render branded header
    render_header("NoteKeeper", "A simple, focused note-taking app")
    if "api_url" not in st.session_state:
        st.session_state.api_url = DEFAULT_API_URL
    if "token" not in st.session_state:
        st.session_state.token = None
    if "user_email" not in st.session_state:
        st.session_state.user_email = None
    if "page" not in st.session_state:
        st.session_state.page = "Register"
    if "edit_note_id" not in st.session_state:
        st.session_state.edit_note_id = None
    if "edit_title" not in st.session_state:
        st.session_state.edit_title = ""
    if "edit_content" not in st.session_state:
        st.session_state.edit_content = ""

    # Sidebar
    st.sidebar.title("Notekeeper")
    st.sidebar.caption("Your personal knowledge space")

    if st.session_state.token:
        nav = ["Dashboard", "Notes", "Tags"]
    else:
        nav = ["Login", "Register"]

    # Keep current page if available in nav, otherwise default to first
    default_index = nav.index(st.session_state.page) if st.session_state.page in nav else 0
    st.session_state.page = st.sidebar.radio("Menu", nav, index=default_index)

    st.sidebar.divider()
    st.sidebar.text_input("Backend API URL", value=st.session_state.api_url, key="api_url")
    st.sidebar.divider()

    # User account area at bottom of sidebar
    if st.session_state.token:
        st.sidebar.markdown("---")
        st.sidebar.caption(f"Signed in as {st.session_state.user_email}")
        if st.sidebar.button("Logout"):
            st.session_state.token = None
            st.session_state.user_email = None
            clear_edit_state()
            st.session_state.page = "Login"
    else:
        st.sidebar.info("Not logged in")

    # Main pages
    if st.session_state.page == "Register":
        register_page()
    elif st.session_state.page == "Login":
        login_page()
    else:
        notes_page()


if __name__ == "__main__":
    app()
