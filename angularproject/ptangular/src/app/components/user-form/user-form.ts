import { Component, EventEmitter, output, Output } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validator, Validators } from '@angular/forms';
import { DataService } from '../../services/data.service';
import { CreateUserDto, ProcessedUser } from '../../interfaces/user.interface';
import { UserListComponent } from '../user-list/user-list.component/user-list.component';
import { error } from 'console';

@Component({
  selector: 'app-user-form',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './user-form.html',
  styleUrl: './user-form.css',
})
export class UserForm {
  @Output() userCreated = new EventEmitter<ProcessedUser>();

  userForm: FormGroup;
  submitted = false;
  successMessage: string | null = null;
  formError: string | null = null;
  resultData: ProcessedUser | null = null;

  constructor (
    private fb: FormBuilder,
    public dataService: DataService
  ){
    this.userForm = this.createForm();
  }

  private createForm(): FormGroup{
    return this.fb.group({
      name:['', [
        Validators.required,
        Validators.minLength(2),
        Validators.maxLength(100),
        Validators.pattern(/^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$/)
      ]],
      email: ['', [
        Validators.required,
        Validators.email
      ]],
      birth_date: ['']
    })
  }

  get f(){return this.userForm.controls;}

  onSubmit(): void {
    this.submitted = true;
    this.successMessage = null;
    this.formError = null;
    this.resultData = null;

    if (this.userForm.invalid){
      this.markFormGroupTouched();
      return;
    }
    const formData: CreateUserDto = {
      name: this.userForm.value.name.trim(),
      email: this.userForm.value.email.trim(),
      birth_date: this.userForm.value.birth_date || undefined
    };

    this.dataService.createUser(formData).subscribe({
      next: (response) => {
        this.successMessage = 'Usuario ingresado correctamente';
        this.resultData = response.data;
        this.userCreated.emit(response.data);
        this.resetForm();
    },
    error: (error) => {
      this.formError = error.message || 'Error al procesar usuario';
      console.error('error en el formulario:', error)
    }
  });

  }

  private markFormGroupTouched(): void {
    Object.keys(this.userForm.controls).forEach(key => {
      this.userForm.get(key)?.markAsTouched();
    });
  }

  resetForm(): void {
    this.submitted = false;
    this.userForm.reset();
    this.formError = null;
  }

  hasError(controlName: string, errorName: string): boolean {
    const control = this.userForm.get(controlName);
    return control ? control.hasError(errorName) && (control.touched || this.submitted): false;
  }

  clearMessages(): void {
    this.successMessage = null;
    this.formError = null;
  }
}
