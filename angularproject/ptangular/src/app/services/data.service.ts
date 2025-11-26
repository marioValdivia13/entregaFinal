import { Injectable } from '@angular/core';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { BehaviorSubject, Observable, throwError } from 'rxjs';
import { catchError, tap, finalize } from 'rxjs/operators'
import { User, ApiResponse, CreateUserDto, ProcessedUser } from '../interfaces/user.interface';

@Injectable({
  providedIn: 'root',
})
export class DataService {
  private apiUrl = 'http://localhost:8000/api';//Ajustar en base la url de django 
  private loadingSubject = new BehaviorSubject<boolean>(false);
  private errorSubject = new BehaviorSubject<String | null>(null);

  public loading$ = this.loadingSubject.asObservable();
  public error$ = this.errorSubject.asObservable();

  constructor(private http: HttpClient){}

  //Get, obtener datos desde django
  getUsers(): Observable<ApiResponse<User[]>>{
    this.setLoading(true);
    this.clearError();

    return this.http.get<ApiResponse<User[]>>(`${this.apiUrl}/data/`).pipe(
      tap((response)=> {
        console.log('Service: Respuesta recibida:', response)}),
      catchError((error: HttpErrorResponse)=> {
        console.log('Service: Error en GET:', error);
        console.log('Service: Error en status:', error.status);
        console.log('Service: Error message:', error.message);
        console.log('Service: Error en url:', error.url);
        return this.handleError(error);
      }),
      finalize(()=> {
        this.setLoading(false);
      })
    );
  }
  
  //POST, enviar datos a django
  createUser(userData: CreateUserDto): Observable<ApiResponse<ProcessedUser>>{
    this.setLoading(true);
    this.clearError();

    return this.http.post<ApiResponse<ProcessedUser>>(`${this.apiUrl}/process/`, userData).pipe(
      tap(()=> console.log('Usuario creado de manera exitosa')),
      catchError((error: HttpErrorResponse)=> this.handleError(error)),
      finalize(()=> this.setLoading(false))
    );
  }

  //Manejo de errores
  private handleError(error: HttpErrorResponse): Observable<never>{
    let errorMessage = 'Ha ocurrido un error inesperado';

    if (error.error instanceof ErrorEvent){
      //Error del cliente
      errorMessage = `Error: ${error.error.message}`;
    }else{
      //Error del servidor
      switch(error.status){
        case 0:
          errorMessage = 'Error de conexion - Servidor no disponible';
          break;
        case 404:
          errorMessage = 'Recurso no encontrado';
          break;
        case 500:
          errorMessage = 'Error interno del servidor';
          break;
        default:
          errorMessage = `Error ${error.status}: ${error.message}`;
      }
    }
    this.setError(errorMessage);
    return throwError(()=> new Error(errorMessage));
  }

  //Metodo para manejar estados
  private setLoading(loading: boolean): void{
    this.loadingSubject.next(loading);
  }

  private setError(error: string | null): void{
    this.errorSubject.next(null);
  }

  private clearError(): void{
    this.errorSubject.next(null);
  }

  //Metodo publico para limpiar errores
  public clearErrors(): void{
    this.clearError();
  }
  
}
