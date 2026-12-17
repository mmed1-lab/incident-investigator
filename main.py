from fastapi import FastAPI

from web.routes.incident_routes import router as incident_router


app = FastAPI(
    title="Cybersecurity Incident Investigation API",
    description="Multi-agent cybersecurity incident analysis using LangGraph.",
    version="1.0.0"
)

app.include_router(incident_router)


@app.get("/")
def root():
    return {
        "message": "Cybersecurity Incident Investigation API is running"
    }