FROM python:3.12-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends cmake g++ make \
    && rm -rf /var/lib/apt/lists/*
RUN python -m pip wheel --wheel-dir /wheels setuptools==80.9.0 wheel==0.45.1 \
    && python -m pip install --no-index --find-links=/wheels setuptools wheel
ENV PIP_FIND_LINKS=/wheels PIP_NO_INDEX=1
