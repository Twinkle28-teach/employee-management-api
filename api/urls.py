from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees',views.EmployeeViewset,basename='employee')

urlpatterns = [  
   #path('employees/',views.EmployeeView.as_view(),name='employee'),
   #path('employees/<int:pk>/',views.EmployeeDetailView.as_view(),name='employee_detail'),
   path('',include(router.urls))
]