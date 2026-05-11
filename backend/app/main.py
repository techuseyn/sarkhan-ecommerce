from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.database import engine
from app.models import Base
from app.middleware.logger import ActivityLogger
from app.routes import customers, products, purchases, monitor

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sarkhan Market API",
    description="Cloud-based e-commerce REST API - MAX 5 Project",
    version="1.0.0"
)

app.add_middleware(ActivityLogger)

app.include_router(customers.router)
app.include_router(products.router)
app.include_router(purchases.router)
app.include_router(monitor.router)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"error": str(exc)})


@app.get("/")
def root():
    return {"message": "Sarkhan Market API is running"}
