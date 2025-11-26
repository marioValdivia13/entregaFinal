from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .serializers import DataItemSerializer, ProcessDataSerializer
from .services import DataService
from .utils import BusinessRules
from django.core.exceptions import ValidationError
from .models import User
import uuid
import logging

logger = logging.getLogger(__name__)

# Create your views here.

class DataListView(APIView):
    #ENDPOINT GET: /api/data
    def get(self, request):
        try:
            logger.info("Obteniendo datos de la bd")
            users = User.objects.all().order_by('-created_at')
            serializer = DataItemSerializer(users, many=True)
            logger.info(f"DataListView: {users.count()} usuarios encontrados")

            return Response({
                'code': status.HTTP_200_OK,
                'message': 'Datos obtenidos exitosamente',
                'data': serializer.data
            },status.HTTP_200_OK)
        
        except Exception as e:
            logger.error(f"Error en Get /api/data/: {str(e)}")
            return Response({
                'code': status.HTTP_500_INTERNAL_SERVER_ERROR,
                'message': f'Error al obtener datos: {str(e)}',
                'data':[]
            },status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ProcessDataView(APIView):
    ##ENDPOINT POST: /api/process
    def post(self, request):
        serializer = ProcessDataSerializer(data=request.data)

        if not serializer.is_valid():
            return Response({
                'code': status.HTTP_400_BAD_REQUEST,
                'message': 'Datos no validos',
                'data': None,
                'errors': serializer.errors
            },status=status.HTTP_400_BAD_REQUEST)
        
        try:
            validated_data = serializer.validated_data

            logger.info(f"Datos validados: {validated_data}")

            birth_date = validated_data.get('birth_date')
            if birth_date:
                BusinessRules.validate_min_age(birth_date, min_age=18)

            email = validated_data['email'].strip().lower()
            if User.objects.filter(email=email).exists():
                return Response({
                    'code': status.HTTP_400_BAD_REQUEST,
                    'message': 'el email ya esta registrado en el sistema',
                    'data': None,
                }, status=status.HTTP_400_BAD_REQUEST)
            
            user = User.objects.create(
                name = validated_data['name'],
                email = validated_data['email'],
                is_active = True
            )

            logger.info(f"ProcessDataView: Usuario guardado en BD - ID: {user.id}")

            processed_info = BusinessRules.process_user_data(
                user.name,
                user.email
            )

            response_data = {
                'process_id': str(uuid.uuid4())[:8],
                'original_name': validated_data['name'],
                'original_email': validated_data['email'],
                'saved_user':{
                    'id': user.id,
                    'name': user.name,
                    'email': user.email,
                    'is_active': user.is_active,
                    'created_at': user.created_at.isoformat()
                },
                **processed_info,
                'timestap': DataService.get_current_timestamp()
            }

            logger.info(f"ProcessDataView: Procesamiento completado - process id: {response_data['process_id']}")

            return Response({
                'code': status.HTTP_200_OK,
                'message': 'Datos procesados de manera exitosa',
                'data': response_data
            },status=status.HTTP_200_OK)
        
        except ValidationError as e:
            logger.warning(f"Reglas del negocio no respetadas: {str(e)}")
            return Response({
                'code': status.HTTP_422_UNPROCESSABLE_ENTITY,
                'message': str(e),
                'data': None
            }, status=status.HTTP_422_UNPROCESSABLE_ENTITY)

        except Exception as e:
            logger.error(f"Error inesperado en POST /api/proccess/: {str(e)}")
            return Response({
                'code': status.HTTP_500_INTERNAL_SERVER_ERROR,
                'message': str(e),
                'data': None
            },status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        