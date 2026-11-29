import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from opensearchpy import OpenSearch


opensearch = OpenSearch(
    hosts=[os.getenv("OPENSEARCH_URL", "http://localhost:9200")],
    use_ssl=False,
    verify_certs=False,
    timeout=5,
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield
    opensearch.close()


app = FastAPI(title="Sprette", lifespan=lifespan)
templates = Jinja2Templates(directory=Path(__file__).resolve().parent / "templates")
templates.env.auto_reload = True


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"site_name": "Sprette"},
    )


@app.get("/api/health")
def health() -> JSONResponse:
    try:
        cluster = opensearch.cluster.health()
    except Exception:
        return JSONResponse(
            status_code=503,
            content={"status": "degraded", "opensearch": "unavailable"},
        )

    return JSONResponse(
        content={
            "status": "ok",
            "opensearch": cluster.get("status", "unknown"),
        }
    )
