export interface GunCreate{
    // Referencia: cursoAvanzado/frontend/src/app/domain/entities.ts
    // Estos tres campos corresponden a la captura de la tabla guns.
    name:string;
    model:string;
    caliber:string;
}

export interface Gun extends GunCreate{
    id:number;
    
}