import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Gunform } from './gunform';

describe('Gunform', () => {
  let component: Gunform;
  let fixture: ComponentFixture<Gunform>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Gunform],
    }).compileComponents();

    fixture = TestBed.createComponent(Gunform);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
