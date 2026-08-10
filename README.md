# NoteKeeper UI

A standalone Streamlit frontend for the NoteKeeper API.

## Requirements

- Python 3.12
- Streamlit

## Install

```bash
python -m pip install --upgrade pip
python -m pip install .
```

## Run locally

```bash
API_URL=http://127.0.0.1:8000 streamlit run streamlit_app.py
```

## Usage

- `API_URL` should point to the deployed or local NoteKeeper API.
- Register, login, create notes, edit notes, delete notes.
