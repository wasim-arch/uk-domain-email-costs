FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --disable-pip-version-check --no-cache-dir -r requirements.txt
COPY compare.py server.py ./
ENV PYTHONDONTWRITEBYTECODE=1
USER 65534:65534
CMD ["python", "server.py"]
