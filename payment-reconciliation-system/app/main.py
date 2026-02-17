from fastapi import FastAPI
from app.routers import reconcile

app = FastAPI(title="Payment Reconciliation System")

app.include_router(reconcile.router)
