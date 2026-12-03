from fastapi import APIRouter, HTTPException, Response
from application.use_cases_gun import UseCaseGun, GunResponse
from domain.database import get_connection
from domain.entities import GunCreate
from psycopg.errors import UniqueViolation

router=APIRouter(
    # Consulta cursoAvanzado/backend/apiRestful/src/infraestructure/api.py.
    # Revisa el prefijo del router, los modelos de respuesta y el manejo de errores.
    # Haz coincidir la ruta de la colección con el servicio de Angular.
    prefix="/api/guns",
    tags=["Guns"]
)


@router.post("", response_model=GunResponse, status_code=201)
def create_gun(gun:GunCreate):
    with get_connection() as conn:
        use_case=UseCaseGun(conn)
        return use_case.insert(gun)
        



@router.get("", response_model=list[GunResponse], status_code=200)
def get_guns():
    with get_connection() as conn:
        use_case=UseCaseGun(conn)
        return use_case.get_guns()
    
    
    
@router.delete("/{id}", status_code=204)
def delete_gun(id:int):
    with get_connection() as conn:
        use_case=UseCaseGun(conn)
        if use_case.delete_gun(id)==0:
            raise HTTPException (
                status_code=404,
                detail="El arma no esta registrada"
            )
            
        return Response(status_code=204)
            
            
            