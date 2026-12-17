from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from web.routes.incident_routes import router as incident_router


app = FastAPI(
    title="Cybersecurity Incident Investigation API",
    description="Multi-agent cybersecurity incident analysis using LangGraph.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(incident_router)


@app.get("/")
def root():
    return {
        "message": "Cybersecurity Incident Investigation API is running"
    }