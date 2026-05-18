# Use Modern Python Slim
FROM python:3.14-slim

# Prevent Buffering STDOUT
ENV PYTHONUNBUFFERED=1

# Set Working Directory
WORKDIR /opt/app

# Install Poetry
RUN pip install poetry

# Copy Dependency Files
COPY pyproject.toml poetry.lock ./

# Disable Poetry Virtual Environment Creation
RUN poetry config virtualenvs.create false

# Install Dependencies
RUN poetry install --no-interaction --no-root

# Copy Project Files
COPY . .

# Define Environment Variables
ENV APP_HOST="0.0.0.0" \
    APP_PORT=40106

# Expose Application Port
EXPOSE 40106

# Start Application
CMD ["python", "main.py"]
