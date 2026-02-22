from django.urls import path
from . import views

urlpatterns = [
    path('', views.heatblast, name='home'),
    path('diamond/', views.diamond, name='diamond'),
    path('xlr8/', views.xlr8, name='xlr8'),
    path('fourarms/', views.fourarms, name='fourarms'),
    path('upgrade/', views.upgrade, name='upgrade'),
    path('ghostfreak/', views.ghostfreak, name='ghostfreak'),
    path('humungousaur/', views.humungousaur, name='humungousaur'),
]