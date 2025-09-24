from fastapi import APIRouter

router = APIRouter()

@router.get("/graph")
def get_dependency_graph():
    return {
        "nodes": [
            {"id": "auth", "debt": 12, "bc": 0.42},
            {"id": "payment", "debt": 8, "bc": 0.25}
        ],
        "links": [
            {"source": "auth", "target": "payment", "calls": 120}
        ]
    }