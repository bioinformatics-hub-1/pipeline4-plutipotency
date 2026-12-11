FROM alpine:3.21

LABEL org.opencontainers.image.title="pipeline4-plutipotency" \
      org.opencontainers.image.description="Synthetic demonstration container for pipeline4-plutipotency; not intended for clinical or production use."

WORKDIR /demo
COPY VERSION ./VERSION
COPY README.md ./README.md
