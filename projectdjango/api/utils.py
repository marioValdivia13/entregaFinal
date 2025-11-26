from django.core.exceptions import ValidationError
from django.utils import timezone
import re

class BusinessRules:
    ##Reglas del negocio, evita redundancias en serializer y views
    @staticmethod
    def validate_min_age(birth_date, min_age=18):
        if not birth_date:
            return True
        
        today = timezone.now().date()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

        if age < min_age:
            raise ValidationError(f"La edad minima es {min_age} años")
        return True
    
    @staticmethod
    def validate_email_domain(email, allowed_domains=None):
        if allowed_domains is None:
            allowed_domains = ['ejemplito.com', 'gmail.com', 'hotmail.com']

        domain = email.split('@')[-1]
        if domain not in allowed_domains:
            raise ValidationError(f"Dominio de email no permitido: {domain}")
        return True
    
    @staticmethod
    def validate_name_format(name):
        name_parts = name.strip().split()
        if len(name_parts) < 2:
            raise ValidationError("El nombre debe incluir nombre y apellido")
        return True
    
    @staticmethod
    def process_user_data(name, email):
        BusinessRules.validate_name_format(name)
        BusinessRules.validate_email_domain(email)

        processed_name = name.strip().title()
        processed_email = email.strip().lower()

        user_score = BusinessRules.calculate_user_score(processed_name, processed_email)
        status = "approved" if user_score >= 70 else "pending_review"

        return {
            'processed_name': processed_name,
            'processed_email': processed_email,
            'user_score': user_score,
            'status': status
        }
    
    @staticmethod
    def calculate_user_score(name, email):
        score = 0
        if isinstance(name, str):
            score += min(len(name)*2, 30)
            name_words = len(name.split())
            score += name_words *10
        else:
            score += 20
        
        if isinstance(email, str):
            if 'ejemplito.com' in email:
                score += 20
            elif 'gmail.com' in email:
                score += 30
        else:
            score =+ 10

        return min(score, 100)
        