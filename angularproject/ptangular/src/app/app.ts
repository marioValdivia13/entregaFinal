import { Component, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { UserForm } from "./components/user-form/user-form";
import { UserListComponent } from "./components/user-list/user-list.component/user-list.component";

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  title = 'Mi app';
}
