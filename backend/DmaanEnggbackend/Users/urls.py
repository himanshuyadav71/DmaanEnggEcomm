from django.urls import path
from .views import UserListCreateView, UserDetailView,GetUserByEmail

urlpatterns = [
    #  path('', views.show, name='show'),
    path('', UserListCreateView.as_view(), name='user-list-create'),
    path('<int:id>/', UserDetailView.as_view(), name='user-detail'),
    path('<str:email>/', GetUserByEmail.as_view(), name='get-user-by-email'),
]


