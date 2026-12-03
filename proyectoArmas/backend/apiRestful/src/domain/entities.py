from pydantic import BaseModel, Field

'''
Este modelo se usa para recibir datos en el API
'''

# Consulta cursoAvanzado/backend/apiRestful/src/domain/entities.py.
# Define los modelos de entrada y respuesta usando las columnas de la tabla que te dieron.
# Haz coincidir los nombres de respuesta con el modelo de Angular.
class GunCreate(BaseModel):
    name: str = Field(min_length=0, max_length=100)
    model: str = Field(min_length=0, max_length=100)
    caliber: str = Field(min_length=0, max_length=100)
    
    
class GunResponse(GunCreate):
    id: int