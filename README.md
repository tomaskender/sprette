# Sprette

## Start

```bash
docker compose up --build
```

Open:

- Application: <http://localhost:8000>
- Health check: <http://localhost:8000/api/health>
- OpenSearch: <http://localhost:9200>
- OpenSearch Dashboards: <http://localhost:5601>

The project directory is bind-mounted at `/app`. Editing Python files reloads the application without rebuilding or recreating containers. Jinja2 templates also reload automatically when edited.

The crawler is a separate top-level Python package in `crawler/`. Its Compose service uses the `manual` profile, so `docker compose up` does not start it.

Run the crawler manually:

```bash
docker compose --profile manual run --rm --build crawler
```

Once the image is built, omit `--build` for code-only changes. The one-off container is removed when the crawler exits, while OpenSearch data remains persistent.

## Interactive development

```bash
# Follow application logs
docker compose logs -f app

# Open a shell in the application container
docker compose exec app bash

# Run a Python command
docker compose exec app python

# Stop the containers while preserving the OpenSearch data
docker compose down
```

Rebuild only after changing `Dockerfile` or `pyproject.toml`:

```bash
docker compose up --build app
```

To delete the indexed OpenSearch data as well, run `docker compose down -v`.

