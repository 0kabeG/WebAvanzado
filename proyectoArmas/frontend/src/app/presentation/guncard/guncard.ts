import { Component, input, output } from '@angular/core';
import { Gun } from '../../domain/entities';

@Component({
  imports: [],
  selector: 'app-guncard',
  styleUrl: './guncard.css',
  templateUrl: './guncard.html',
})
export class Guncard {
  // Referencia: cursoAvanzado/frontend/src/app/presentation/usercard/usercard.ts
  // La ficha recibe un registro y emite su identificador al pulsar Eliminar.
  gunInput = input.required<Gun>();

  idGun = output<number>();

  emitGunId(): void {
    this.idGun.emit(this.gunInput().id);
    
  }
}
