from django.utils import timezone
import uuid

class DataService:
    @staticmethod
    def get_sample_data():
        ##DATOS DE EJEMPLO PARA EL ENDPOINT GET
        return [
            {
            'id':1,
            'name':'Alejandra Garcia',
            'email':'alejandra.garcia@ejemplito.com',
            'is_active': True,
            'create_at': '2024-01-16T10:30:00Z'
            },
            {
            'id':2,
            'name':'Martin Lorca',
            'email':'martin.lorca@ejemplito.com',
            'is_active': True,
            'create_at': '2024-01-16T14:20:00Z'
            },
            {
            'id':3,
            'name':'Laura Pozo',
            'email':'laura.pozo@ejemplito.com',
            'is_active': True,
            'create_at': '2024-01-17T11:20:00Z'
            },
            {
            'id':4,
            'name':'Francisca Diaz',
            'email':'francisca.diaz@ejemplito.com',
            'is_active': True,
            'create_at': '2024-01-21T10:30:00Z'
            }
        ]
    
    @staticmethod
    def get_current_timestamp():
        return timezone.now().isoformat()
    
    @staticmethod
    def process_data(data):
        ##Procesa datos segun reglas del negocio
        name = data['name'].strip().title()
        email = data['email'].strip().lower()

        process_id = str(uuid.uuid4())[:8]

        status = "approved" if len(name) > 3 else "pending review"
        score = min(len(name)*10,100)

        return {
            'process_id': process_id,
            'process_name': name,
            'process_email': email,
            'status': status,
            'score': score,
            'timestamp': timezone.now().isoformat()
        }
