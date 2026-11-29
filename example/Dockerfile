FROM ubuntu:24.04

# Install libs/deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    socat \
    && rm -rf /var/lib/apt/lists/*

#########
## Challenge Specific
#########




##########
## End Challenge Specific
##########
RUN useradd -m eval
COPY --chown=root:root --chmod=755 challenge/primaries /home/eval/vuln
COPY --chown=root:eval --chmod=440 challenge/flag.txt /home/eval/flag.txt

USER eval
WORKDIR /home/eval

CMD ["socat", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:/home/eval/vuln,stderr"]

