import { Component, inject, OnInit, signal, WritableSignal } from '@angular/core';
import { Gunform } from '../gunform/gunform';
import { Gunservice } from '../../application/gunservice';
import { Gun, GunCreate } from '../../domain/entities';
import { Guncard } from '../guncard/guncard';

@Component({
  imports: [Gunform, Guncard],
  selector: 'app-body',
  styleUrl: './body.css',
  templateUrl: './body.html',
})
export class Body implements OnInit {
  private _service = inject(Gunservice);


  error:WritableSignal<boolean> = signal(false);
  insert:WritableSignal<boolean> = signal(false);
  message:WritableSignal<string> = signal("");

  guns: WritableSignal<Gun[]> = signal([]);



  // Referencia: cursoAvanzado/frontend/src/app/presentation/body/body.ts
  // Este componente carga el listado y recibe los eventos de las fichas y el formulario.
  ngOnInit(): void {
    this.getGuns();
  }


  getGuns(){
    this._service.getGuns().subscribe({
      next: values=>this.guns.set(values),
      error: e=> console.log(e)
    });
  }


  deleteGuns(id:number){

    this._service.deleteGun(id).subscribe({
      next: ()=> this.guns
                            .set(this.guns().filter(t=>t.id!=id)),
      error: e=>console.log(e)
      
      


    })

  }



  insertGun(gun:GunCreate){
    this._service.insertGun(gun).subscribe({
      next: data => {
        this.guns.update(actuales=>[...actuales,data]);
        this.insert.set(true);
        this.message.set("Registro guardado.");
        this.error.set(false);
      },
      error: e=>{
        this.error.set(true);
        this.message.set("No se pudo guardar el registro.");
        this.insert.set(false);

      }
    });
  }
}
