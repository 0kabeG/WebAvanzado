import { Component, output, signal, WritableSignal } from '@angular/core';
import { GunCreate } from '../../domain/entities';
import { FormsModule } from '@angular/forms';

@Component({
  imports: [FormsModule],
  selector: 'app-gunform',
  styleUrl: './gunform.css',
  templateUrl: './gunform.html',
})
export class Gunform {
  gun:WritableSignal<GunCreate>= signal({
    name:"",
    model:"",
    caliber:""
  });

  gunNew = output<GunCreate>();
  error: WritableSignal<boolean> = signal (false);
  message:WritableSignal<string> = signal ("");

  

  // Referencia: cursoAvanzado/frontend/src/app/presentation/userform/userform.ts
  // Valida los tres campos del formulario antes de enviar el registro al padre.
  emitGun(): void {
    const gun = this.gun();
    const name = gun.name.trim();
    const model = gun.model.trim();
    const caliber = gun.caliber.trim();

    if (!name || !model || !caliber) {
      this.error.set(true);
      this.message.set('Completa el nombre, modelo y calibre.');
      return;
    }

    // Los límites corresponden a las columnas de guns en backend/infra/init.sql.
    if (name.length > 50 || model.length > 50 || caliber.length > 100) {
      this.error.set(true);
      this.message.set('Nombre y modelo admiten hasta 50 caracteres y calibre hasta 100.');
      return;
    }

    this.error.set(false);
    this.message.set('');
    this.gunNew.emit({ name, model, caliber });
    this.gun().name="";
    this.gun().model="";
    this.gun().caliber="";
  
  }





}