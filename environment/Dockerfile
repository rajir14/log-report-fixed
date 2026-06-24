FROM public.ecr.aws/docker/library/python:3.13-slim-bookworm@sha256:01f42367a0a94ad4bc17111776fd66e3500c1d87c15bbd6055b7371d39c124fb

# Test dependencies baked (pinned) into the single image — test.sh installs nothing.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Seed input only. No solution/answer files are copied into the agent image.
COPY access.log /app/access.log

# Pre-create the parent dir of the output path so artifact upload never fails.
RUN mkdir -p /app
