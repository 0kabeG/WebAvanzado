import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Guncard } from './guncard';

describe('Guncard', () => {
  let component: Guncard;
  let fixture: ComponentFixture<Guncard>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Guncard],
    }).compileComponents();

    fixture = TestBed.createComponent(Guncard);
    component = fixture.componentInstance;
    fixture.componentRef.setInput('gunInput', { id: 1, name: 'Ejemplo', model: 'Modelo de prueba', caliber: 'Calibre de prueba' });
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
