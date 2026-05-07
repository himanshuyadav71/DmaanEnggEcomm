import sqlite3,os,json
from django.shortcuts import render
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import ServiceSerializer
from .models import Service



@csrf_exempt
def update_service(request, service_id):
    if request.method == 'PUT':
        try:
            service = Service.objects.get(id=service_id)
        except Service.DoesNotExist:
            return JsonResponse({'error': 'Service not found.'}, status=404)

        try:
            data = json.loads(request.body)

            # Update fields if present in data
            service.name = data.get('name', service.name)
            service.tag_line = data.get('tag_line', service.tag_line)
            service.description = data.get('description', service.description)
            service.link = data.get('link', service.link)
            service.is_active = data.get('is_active', service.is_active)

            service.save()

            return JsonResponse({'message': 'Service updated successfully.'})

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON.'}, status=400)

    return JsonResponse({'error': 'PUT method required.'}, status=405)



from django.http import JsonResponse
from .models import Service

@csrf_exempt
def delete_service(request, service_id):
    if request.method == 'DELETE':
        try:
            service = Service.objects.get(id=service_id)
            service.delete()
            return JsonResponse({'message': 'Service deleted successfully.'})
        except Service.DoesNotExist:
            return JsonResponse({'error': 'Service not found.'}, status=404)
    return JsonResponse({'error': 'DELETE method required.'}, status=405)

def get_all_services(request):
    if request.method == 'GET':
        services = Service.objects.all().order_by('-created_at')

        service_list = []
        for service in services:
            service_list.append({
                'id': service.id,
                'name': service.name,
                'tag_line': service.tag_line,
                'description': service.description,
                'link': service.link,
                'is_active': service.is_active,
                'created_at': service.created_at,
                'updated_at': service.updated_at,
            })

        return JsonResponse({'services': service_list}, status=200)

    return JsonResponse({'error': 'Only GET method is allowed'}, status=405)

@api_view(['POST'])
def create_service(request):
    serializer = ServiceSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def service_list(request):
    # Set database path
    db_path = os.path.join(settings.BASE_DIR, 'service_tb', 'service_db.db')

    conn = None  # Initialize to avoid UnboundLocalError

    try:
        # Connect to database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Fetch data
        cursor.execute("SELECT * FROM services")
        services = cursor.fetchall()

    except sqlite3.Error as e:
        print("Database error:", e)
        services = []

    finally:
        if conn:  # Only close if connection was successfully opened
            conn.close()

    # Prepare data for template
    service_data = []
    for service in services:
        service_data.append({
            'id': service[0],
            'name': service[1],
            'tag_line': service[2],
            'description': service[3],
            'link': service[4],
            'is_active': service[5],
            'created_at': service[6],
            'updated_at': service[7],
        })

    return render(request, 'service_tb/service_list.html', {'services': service_data})


@csrf_exempt
def create_table_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            table_name = data.get('table_name')
            columns = data.get('columns')  # expect list of dicts: [{'name': 'col1', 'type': 'TEXT'}, ...]

            if not table_name or not columns:
                return JsonResponse({'error': 'Table name and columns are required.'}, status=400)

            # Construct SQL column definitions string
            column_defs = []
            for col in columns:
                col_name = col.get('name')
                col_type = col.get('type').upper()
                # Basic validation of column type - extend as needed
                if col_type not in ['INTEGER', 'TEXT', 'REAL', 'BLOB', 'BOOLEAN']:
                    return JsonResponse({'error': f'Invalid column type: {col_type}'}, status=400)
                column_defs.append(f"{col_name} {col_type}")

            columns_sql = ", ".join(column_defs)

            # SQL to create table
            sql = f"CREATE TABLE IF NOT EXISTS {table_name} (id INTEGER PRIMARY KEY AUTOINCREMENT, {columns_sql});"

            # Connect to your sqlite DB
            db_path = os.path.join(settings.BASE_DIR, 'service_tb', 'service_db.db')
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute(sql)
            conn.commit()
            conn.close()

            return JsonResponse({'message': f'Table {table_name} created successfully.'})

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON.'}, status=400)
        except sqlite3.Error as e:
            return JsonResponse({'error': f'Database error: {str(e)}'}, status=500)

    return JsonResponse({'error': 'POST method required.'}, status=405)
