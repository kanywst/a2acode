# Deployment

Anyone who can reach the server can run a coding agent in your workspace. Keep it on loopback or [require a token](#require-a-token).

## Container

Each release publishes a `linux/amd64` and `linux/arm64` image with every extra installed. Mount your project at `/workspace`, and publish the port on loopback while you try it:

```bash
docker run --rm -p 127.0.0.1:9100:9100 \
  -v "$PWD:/workspace" \
  -e ANTHROPIC_API_KEY \
  ghcr.io/kanywst/a2acode:latest
```

On a wider network, mount a token file and require it:

```bash
docker run --rm -p 9100:9100 \
  -v "$PWD:/workspace" -v "$PWD/token:/run/token:ro" \
  -e ANTHROPIC_API_KEY \
  ghcr.io/kanywst/a2acode:latest \
  serve --host 0.0.0.0 --auth-token-file /run/token
```

- Arguments you pass replace the default command, so include `--host 0.0.0.0`.
- The container writes files as uid 1000. Pass `--user` if your project belongs to someone else.
- The `npx` presets download their adapter on first run. Without npm registry access, build an image with the adapter included.
- Rovo CLI is not in the image.
- Use `/.well-known/agent-card.json` for liveness and readiness probes. It needs no token.

## Require a token

```bash
uvx a2acode serve --auth-token-file caller-token.txt
```

Callers must send `Authorization: Bearer <token>`, or they get `401 Unauthorized`. The agent card stays public and advertises the requirement, so callers can discover it. TLS, OAuth, and rate limiting belong in a gateway in front.

## Sign the agent card

A signature lets callers check that the card came from you:

```bash
uvx a2acode serve --sign-key card-signing.pem --sign-kid my-key-1 --sign-alg ES256
```

`--sign-key` is a file holding a PEM private key (`ES256`, `RS256`) or a shared secret (`HS256`). `--sign-kid` is the key id a verifier uses to find the matching public key.

## Keep tasks across restarts

Tasks live in memory by default. Point `--task-db` at a database to keep them:

```bash
uvx --from 'a2acode[persistence]' a2acode serve --task-db "sqlite+aiosqlite:///a2acode.db"
```

Any SQLAlchemy async DSN works; drivers other than SQLite need installing separately. Task history, artifacts, and webhook registrations survive a restart. The live agent session does **not**, so a task paused on a permission cannot be answered afterwards.

## Tracing

Install the `telemetry` extra to get OpenTelemetry spans from the A2A SDK plus an `a2acode.execute` span per task. Trace context travels with the call, so client and server spans share one trace.

```bash
uv tool install 'a2acode[telemetry]'
```

Configure the exporter the standard way, with `OTEL_EXPORTER_OTLP_ENDPOINT` or by running under `opentelemetry-instrument`.
