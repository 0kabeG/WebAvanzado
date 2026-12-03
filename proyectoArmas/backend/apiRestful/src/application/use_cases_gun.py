from psycopg import Connection
from psycopg.rows import DictRow
from domain.entities import GunCreate, GunResponse



class UseCaseGun: 
    def __init__(self, connection:Connection[DictRow]):
        self.__connection=connection
        
        
        
    # Consulta cursoAvanzado/backend/apiRestful/src/application/use_cases_user.py.
    # Localiza dónde se abre la conexión y cómo se pasan parámetros a las consultas.
    # Crea aquí los casos de uso que correspondan a los registros del ejercicio.
    def insert(self, gun:GunCreate):
        with self.__connection.cursor() as cursor:
            cursor.execute(
            """
            INSERT INTO guns (name, model, caliber)
            VALUES (%s, %s, %s)
            RETURNING *
            """,
            (
                gun.name,
                gun.model,
                gun.caliber
            )
            )      
            return GunResponse.model_validate(cursor.fetchone())

    def get_guns(self):
        with self.__connection.cursor() as cursor:
            cursor.execute(
                """ 
                SELECT * FROM guns ORDER BY id 
                """
            )
            
            return [GunResponse.model_validate(t) for t in cursor.fetchall()]
        
    def delete_gun(self, id:int):
        with self.__connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM guns WHERE id = %s",
                (id,)
            )
            return cursor.rowcount
            
            

            