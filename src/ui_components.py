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
        return {
            "colors": {"primary": "#0f766e", "surface": "#ffffff", "text": "#0f172a", "muted": "#64748b"},
            "spacing": {"md": 16},
            "radii": {"md": 10},
        }


TOKENS = _load_tokens()


def render_header(title: str, subtitle: str | None = None):
    subtitle_html = f"<p class='nk-subtitle'>{subtitle}</p>" if subtitle else ""
    st.markdown(
        f"<div class='nk-header'><div><h1 class='nk-page-title'>{title}</h1>{subtitle_html}</div></div>",
        unsafe_allow_html=True,
    )


def render_auth_card(title: str, description: str):
    st.markdown(
        f"<div class='nk-panel nk-auth-panel'><h2>{title}</h2><p>{description}</p></div>",
        unsafe_allow_html=True,
    )


def note_card(note: dict):
    tags = note.get("tags") or []
    tags_html = "".join(f"<span class='nk-tag'>{t}</span>" for t in tags)
    preview = note.get("content", "").strip().replace("\n", " ")
    if len(preview) > 160:
        preview = preview[:160].rstrip() + "…"

    st.markdown(
        f"<div class='nk-card'>"
        f"<div class='nk-card-header'>"
        f"<h3 class='nk-card-title'>{note.get('title', 'Untitled')}</h3>"
        f"<div class='nk-card-meta'>{note.get('updated_at', note.get('created_at', ''))}</div>"
        f"</div>"
        f"<p class='nk-card-copy'>{preview}</p>"
        f"<div class='nk-card-tags'>{tags_html}</div>"
        f"</div>",
        unsafe_allow_html=True,
    )
