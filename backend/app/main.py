from fastapi import FastAPI

#Initialise the FastAPI application
app = FastAPI(title="Mimir API")

#Health check with endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}