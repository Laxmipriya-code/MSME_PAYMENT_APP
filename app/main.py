from fastapi import FastAPI
from app.api.routes import auth, customers, invoices, payments, reconciliation, dashboard

app= FastAPI(title='MSME Reconciliation System')
