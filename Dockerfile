FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY pyproject.toml ./

RUN python -m pip install --upgrade pip && \
    pip install --no-cache-dir .

COPY . .

EXPOSE 8501

# Use the runtime $PORT provided by Render (falls back to 8501 if not set)
CMD ["sh", "-c", "streamlit run streamlit_app.py --server.port ${PORT:-8501} --server.headless true --server.enableCORS false"]
