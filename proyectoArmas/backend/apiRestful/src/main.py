from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from infraestructure.api import router

app = FastAPI(
    title="Users API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"]
)

# Consulta cursoAvanzado/backend/apiRestful/src/main.py.
# Revisa dónde se incorpora el router y configura el origen local del frontend.
app.include_router(router)