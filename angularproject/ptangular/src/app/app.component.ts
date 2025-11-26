import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { UserListComponent } from './components/user-list/user-list.component/user-list.component';
import { UserForm } from './components/user-form/user-form';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, UserListComponent, UserForm],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {
  title = 'Mi Aplicación Fullstack - Angular + Django';
}
