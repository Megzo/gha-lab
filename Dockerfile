FROM python:3.13-slim
WORKDIR /srv
COPY app/ app/
ENV PYTHONUNBUFFERED=1 PORT=8080
# The pipeline passes the Git commit SHA here. It changes on every commit, so
# it comes last: the layers above stay cached.
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
USER nobody
EXPOSE 8080
CMD ["python", "-m", "app.nope"]
