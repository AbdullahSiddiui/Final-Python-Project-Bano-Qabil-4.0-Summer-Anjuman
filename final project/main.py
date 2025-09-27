from fastapi import FastAPI
from routers import tasks, expenses

app = FastAPI(title="To-Do & Expense Tracker API")

# Register the routers
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(expenses.router, prefix="/expenses", tags=["Expenses"])

@app.get("/")
def root():
    return {"message": "Welcome to the To-Do & Expense Tracker API"}
