from django.urls import path
from .views import show, general_api, general_create, general_update, general_delete

urlpatterns = [
    path('', show, name='show'),
    path('api/', general_api, name='general_api'),               # GET all
    path('create/', general_create, name='general_create'),      # POST create
    path('update/<int:pk>/', general_update, name='general_update'),  # PUT update
    path('delete/<int:pk>/', general_delete, name='general_delete'),  # DELETE delete
]

