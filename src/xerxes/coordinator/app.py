from fastapi import FastAPI

app = FastAPI(
    title="Project Xerxes Coordinator",
    version="0.1.0-dev",
    description="Experimental control-plane API for a decentralized AI compute network.",
)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "xerxes-coordinator"}


@app.get("/v1", tags=["system"])
def api_version() -> dict[str, str]:
    return {"api": "v1", "status": "experimental"}
