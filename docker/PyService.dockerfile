FROM alt:p10

WORKDIR /workspace
EXPOSE 80

RUN apt-get update -y && \
    apt-get install -y git python3 pip && \
    pip install uv && \
    git clone https://github.com/AlfaIV/SimplePyStore.git && \
    cd SimplePyStore && \
    git switch develop && \
    uv build
