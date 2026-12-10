from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import academic, posts

#Initialise the FastAPI application
app = FastAPI(title="Mimir API")

#Allowed frontend origins
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

#Configure cross-origin communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

#Register application routers.
app.include_router(academic.router)
app.include_router(posts.router)

#Health check with endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}