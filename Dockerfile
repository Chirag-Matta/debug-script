FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
      bash coreutils tar findutils tmux asciinema \
      python3 python3-pip && \
    pip3 install pytest && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY scripts /app/scripts
COPY tests /app/tests
COPY . /app/

RUN chmod +x /app/scripts/*.sh 
RUN chmod +x /app/run-tests.sh

CMD ["/bin/bash"]