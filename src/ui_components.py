import json
import os
import streamlit as st


def _load_tokens():
    base = os.path.dirname(os.path.dirname(__file__))
    path = os.path.join(base, "design", "tokens.json")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # fallback minimal tokens
        return {
            "colors": {"primary": "#0f766e", "surface": "#ffffff", "text": "#0f172a", "muted": "#64748b"},
            "spacing": {"md": 16},
            "radii": {"md": 10},
        }


TOKENS = _load_tokens()


def render_header(title: str, subtitle: str | None = None):
    colors = TOKENS["colors"]
    spacing = TOKENS["spacing"]
    css = f"""
    <style>
    .nk-header {{
      background: {colors['primary']};
      color: white;
      padding: {spacing.get('md',16)}px;
      border-radius: 8px;
      margin-bottom: 16px;
    }}
    .nk-title {{
      font-size: 22px;
      font-weight: 700;
      margin: 0;
    }}
    .nk-sub {{
      margin: 0; font-size: 13px; opacity: 0.9;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
    st.markdown(f"<div class='nk-header'><p class='nk-title'>{title}</p>" + (f"<p class='nk-sub'>{subtitle}</p>" if subtitle else "") + "</div>", unsafe_allow_html=True)


def note_card(note: dict):
    colors = TOKENS["colors"]
    spacing = TOKENS["spacing"]
    radii = TOKENS["radii"]

    # Inline CSS for card
    css = f"""
    <style>
    .nk-card {{
      background: {colors['surface']};
      padding: {spacing.get('md',16)}px;
      border-radius: {radii.get('md',10)}px;
      box-shadow: 0 1px 4px rgba(12,15,20,0.04);
      margin-bottom: 12px;
    }}
    .nk-card-title {{ font-size: 18px; margin: 0 0 6px 0; color: {colors['text']}; }}
    .nk-card-content {{ color: {colors['muted']}; margin: 0 0 8px 0; white-space: pre-wrap; }}
    .nk-card-meta {{ font-size: 12px; color: {colors['muted']}; }}
    </style>
    """

    st.markdown(css, unsafe_allow_html=True)
    container = st.container()
    with container:
        cols = st.columns([9, 1])
        with cols[0]:
            st.markdown(f"<div class='nk-card'><p class='nk-card-title'>{note['title']}</p>" +
                        f"<p class='nk-card-content'>{note['content']}</p>" +
                        f"<p class='nk-card-meta'>Created: {note.get('created_at','unknown')} • Updated: {note.get('updated_at','unknown')}</p></div>", unsafe_allow_html=True)
        with cols[1]:
            if st.button("✏️", key=f"ui_edit_{note['id']}"):
                st.session_state.edit_note_id = note["id"]
                st.session_state.edit_title = note["title"]
                st.session_state.edit_content = note["content"]
            if st.button("🗑️", key=f"ui_delete_{note['id']}"):
                # trigger deletion in calling code; set a flag
                st.session_state._delete_note = note["id"]
