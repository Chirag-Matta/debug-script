FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
      bash coreutils tar findutils tmux asciinema \
      python3 python3-pip && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Only copy scripts directory, not tests or solution files
COPY scripts /app/scripts

RUN chmod +x /app/scripts/*.sh 

CMD ["/bin/bash"]