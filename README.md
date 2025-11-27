Una aplicación web completa que demuestra la integración entre Angular (frontend) y Django REST Framework (backend).

- Frontend: Angular con componentes standalone, formularios reactivos
- Backend: Django REST Framework con API, validaciones y reglas de negocio
- Base de datos: SQLite con modelos Django
- Comunicación: HTTP/REST con configuración CORS

- Prueba Tecnica/
├── angularproject/ ## Aplicacion Angular
│ ├── src/app/ ## Componentes y servicios
│ └── package.json ## Dependencias Node.js
├── projectdjango/ ## Django REST API
│ ├── api/ ## Endpoints y modelos
│ ├── ptdjango/ ## Configuración Django
│ └── requirements.txt ## Dependencias Python


Instalación Rápida

### Backend (Django)
```bash
cd projectdjango
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### FRONTEND (ANGULAR)

```
cd ptangular
npm install
ng serve
```

¿Que contiene?

GET /api/data (obtiene la lista de usuarios)
POST /api/process (Crea nuevo usuario con validaciones)

Funcionalidades:

Creación de usuarios con formularios reactivos
Listado de usuarios en tiempo real
Validaciones en frontend y backend
Manejo de estados (loading, error, success)
Reglas de negocio centralizadas
