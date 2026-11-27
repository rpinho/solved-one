FROM python:3.12-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends \
    autoconf automake cmake gfortran libtool pkg-config libcurl4-openssl-dev \
    libbz2-dev liblzma-dev zlib1g-dev
COPY software-requirements.txt /tmp/software-requirements.txt
RUN python -m pip install --no-cache-dir -r /tmp/software-requirements.txt
