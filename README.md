# Sprette

## Start

```bash
docker compose up --build
```

Open:

- Application: <http://localhost:8000>
- Health check: <http://localhost:8000/api/health>
- OpenSearch: <http://localhost:9200>

The project directory is bind-mounted at `/app`. Editing Python files reloads the application without rebuilding or recreating containers. Jinja2 templates also reload automatically when edited.

HTML templates live in `app/templates/`, alongside the application package rather than in the repository root. Shared layouts can later go in `app/templates/layouts/`, with reusable components in `app/templates/partials/`.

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

Rebuild only after changing `Dockerfile` or `requirements.txt`:

```bash
docker compose up --build app
```

To delete the indexed OpenSearch data as well, run `docker compose down -v`.

