FROM alpine:3.20
RUN apk add --no-cache openssl
RUN openssl genrsa -out /tmp/ephemeral.key 512 && rm /tmp/ephemeral.key
