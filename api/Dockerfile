FROM python:3.14-slim
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*
RUN useradd --create-home --uid 10001 patchwork
COPY . /app
WORKDIR /app
RUN pip install --no-cache-dir -r requirements.txt
USER 10001
CMD ["python", "-m", "patchwork.app"]
