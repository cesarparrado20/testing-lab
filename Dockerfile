FROM python:3.13-slim
WORKDIR /lab
ENV PYTHONDONTWRITEBYTECODE=1
COPY pyproject.toml .
COPY src src
RUN python -m pip install --no-cache-dir . && python -m pip check
COPY tests tests
CMD ["pytest", "-v"]
