from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import public, merchant, durian, packing, hardware, order, system

app = FastAPI(
    title="榴莲分拣系统API",
    description="榴莲分拣管理系统后端接口",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(public.router)
app.include_router(merchant.router)
app.include_router(durian.router)
app.include_router(packing.router)
app.include_router(hardware.router)
app.include_router(order.router)
app.include_router(system.router)

@app.get("/")
def read_root():
    return {
        "message": "榴莲分拣系统API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
