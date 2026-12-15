from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Dict
from app.algorithms import dijkstra, bellman_ford

app = FastAPI(title="GraphPath - ESFM IPN")

class GraphRequest(BaseModel):
    graph: Dict[str, Dict[str, float]]
    start: str
    end: str

@app.post("/api/solve")
def solve_route(data: GraphRequest):
    dijkstra_res = dijkstra(data.graph, data.start, data.end)
    bellman_res = bellman_ford(data.graph, data.start, data.end)
    return {
        "dijkstra": dijkstra_res,
        "bellman_ford": bellman_res
    }

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def read_index():
    return FileResponse("app/static/index.html")
