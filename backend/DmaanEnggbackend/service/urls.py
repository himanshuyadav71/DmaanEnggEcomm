from django.urls import path
from .views import service_list, create_service,update_service,delete_service,get_all_services

urlpatterns = [
    path('services/', service_list, name='service_list'),
    path('api/services/create/', create_service, name='create_service'),#post
    path('api/services/', get_all_services, name='get_all_services'),  # GET
    path('api/services/update/<int:service_id>/', update_service, name='update_service'),
    path('api/services/delete/<int:service_id>/', delete_service, name='delete_service'),

]
