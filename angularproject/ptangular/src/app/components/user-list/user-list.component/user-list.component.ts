import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { DataService } from '../../../services/data.service';
import { User } from '../../../interfaces/user.interface';

@Component({
  selector: 'app-user-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './user-list.component.html',
  styleUrls: ['./user-list.component.css'],
  host: { 
    'ngSkipHydration': 'true'
  }
})
export class UserListComponent implements OnInit {
  loading: boolean = false;
  error: string | null = null;
  data: User[] = [];

  constructor(public dataService: DataService) {}

  ngOnInit(): void {
    this.loadData();
  }

  loadData(): void {
  this.loading = true;
  this.error = null;
  this.data = [];

  this.dataService.getUsers().subscribe({
    next: (response) => {
      this.data = Array.isArray(response.data) ? response.data : [];
      this.loading = false;
    },
    error: (error) => {
      this.error = error.message || 'Error al cargar datos';
      this.loading = false;
      this.data = [];
    }
  });
}

  reloadData(): void {
    this.loadData();
  }

  clearError(): void {
    this.error = null;
  }

  trackByFn(index: number, item: User): number {
    return item.id;
  }
}