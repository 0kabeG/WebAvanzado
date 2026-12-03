import { provideHttpClient } from '@angular/common/http';
import { provideHttpClientTesting } from '@angular/common/http/testing';
import { TestBed } from '@angular/core/testing';
import { Gunservice } from './gunservice';

describe('Gunservice', () => {
  let service: Gunservice;

  beforeEach(() => {
    TestBed.configureTestingModule({ providers: [provideHttpClient(), provideHttpClientTesting()] });
    // Referencia: cursoAvanzado/frontend/src/app/application/userservice.spec.ts
    // Esta prueba verifica que Angular pueda crear el servicio.
    service = TestBed.inject(Gunservice);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
