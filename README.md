# Plural CD Demo Application

This is a simple demo microservice that can be managed by Plural. It builds a
single Docker image published to `ghcr.io/pluralsh/plrl-cd-test`, exposes a
small FastAPI API, and exports Prometheus metrics.

It can be deployed in a Plural Flow or by another mechanism used for testing.

## Endpoints

- `GET /ping` returns `200 OK` with `{"pong": true}`. It is a deterministic
  availability endpoint and does not depend on wall-clock time.

## Alerting and AI-driven fixes

The application is intentionally small so that alerting, log aggregation, and
PR indexing can be used to demonstrate tracing an incident to its root cause.
