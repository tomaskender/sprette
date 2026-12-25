from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sprette.opensearch import close_opensearch_client, get_opensearch_client


opensearch = get_opensearch_client()


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield
    close_opensearch_client()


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

@app.get("/search", response_class=JSONResponse)
def search(q: str) -> JSONResponse:
    return JSONResponse(
        content= {
            "results": opensearch.search(index="wikipedia_index", q=q)
        }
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
