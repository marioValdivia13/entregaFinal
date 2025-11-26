from rest_framework import serializers
from .models import User
from .utils import BusinessRules
from datetime import datetime
from django.utils import timezone

class DataItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'is_active', 'created_at']

class ProcessDataSerializer(serializers.Serializer):
    name = serializers.CharField(
        max_length=100, 
        required=True, 
        trim_whitespace=True,
        error_messages={
            'required': 'El nombre es obligatorio',
             'max_length': 'El nombre no puede exceder los 100 caracteres'
        }
    )
    email = serializers.EmailField(
        required=True,
        error_messages={
            'required': 'El email es obligatorio',
            'invalid': 'Ingrese email valido (ejemplito.com, gmail.com, hotmail.com)'
        })
    
    birth_date = serializers.DateField(
        required = False,
        allow_null = True,
        error_messages = {
            'invalid': 'Formato de fecha invalido, use YYYY-MM-DD'
        }
    )

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("El nombre debe tener 2 caracteres al menos")
        
        if not value.replace(' ', '').isalpha():
            raise serializers.ValidationError("El nombre solo puede tener letras y espacios")
        
        return value.strip()
    
    def validate_email(self, value):
        value = value.strip().lower()

        if ' ' in value:
            raise serializers.ValidationError("El email no puede tener espacios")
        return value
    
    def validate_birth_date(self, value):
        if value:
            if isinstance(value,str):
                from datetime import datetime
                value = datetime.strftime(value, '%Y-%m-%d').date()

            current_date = timezone.now().date()
            print(f"Debug - Comparando: {value} > {current_date} = {value > current_date}")

            if value > current_date:
                raise serializers.ValidationError(
                    f"La fecha de nacimiento ({value}) no puede ser futura. Fecha actual: {current_date}"
                )
        return value

    def validate(self, data):
        name = data.get('name')
        email = data.get('email')

        if name and email:
            name_lower = name.lower()
            email_local = email.lower().split('@')[0]
            name_first_part = name_lower.split()[0] if ' ' in name_lower else name_lower
            if email_local == name_first_part:
                raise serializers.ValidationError({"Por seguridad, el email debe incluir mas que solo su nombre"})
        return data