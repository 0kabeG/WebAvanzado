import { HttpClient } from '@angular/common/http';
import { inject, Service } from '@angular/core';
import { Observable, timeout } from 'rxjs';
import { Gun, GunCreate } from '../domain/entities';

@Service()
export class Gunservice {
    private _http=inject(HttpClient);
    // Referencia: cursoAvanzado/frontend/src/app/application/userservice.ts
    // La ruta debe coincidir con el prefijo que exponga el backend.
    private _apiURI="http://localhost:8000/api/guns"

    getGuns():Observable<Gun[]>{
        return this._http.get<Gun[]>(this._apiURI).pipe(timeout(3000))    
    }

    
    insertGun(gun:GunCreate):Observable<Gun>{
        return this._http.post<Gun>(this._apiURI,gun).pipe(timeout(3000));
    }


    deleteGun(id:number):Observable<void>{
        return this._http.delete<void>(`${this._apiURI}/${id}`).pipe(timeout(3000));
    }
}
