FROM python:3.11.3-alpine3.18

WORKDIR /code/

COPY . /code

RUN apk update && apk add --no-cache \
    build-base postgresql-dev perl bash nano \
    htop freetype-dev apk-cron openrc \
    busybox-openrc swig busybox-suid tzdata \
    gcc musl-dev python3-dev libffi-dev openssl openssl-dev cargo

ENV TZ=America/Recife

RUN pip3 install --upgrade pip
RUN pip3 install -r requirements-docker.txt --no-cache-dir

CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "quiz.asgi:application"]