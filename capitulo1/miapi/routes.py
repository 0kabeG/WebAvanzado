from fastapi import APIRouter
from data import usuarios, armas

#http://ip.ip.ip.ip:port/api/data

router=APIRouter(
    prefix="/api/data",
    tags=["information"]
)

'''
Rutas:
    hhtp Methods:
        - GET -> Consultar
        - POST -> Insertar
        - PUT -> Actualizar
        - DELETE -> Eliminar
'''

#http://ip.ip.ip.ip:port/api/data/users

@router.get("/users", status_code=200)
def get_users():
    lista=[]
    for t in usuarios:
        lista.append({"user":t})
        
    return lista