from django.urls import path
from .views import *
urlpatterns = [
    path('appilication/list/', application_list),
    path('application/create/', application_create),
    path('appliation/update/<int:pk>/', application_update),
    path("application/delete/<int:pk>/", application_delete),
    path('application/detail/<int:pk>/', application_detail),
]


