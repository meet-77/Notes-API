from django.urls import path , include
from Task.api import views 
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register('note' , views.Noteviews , basename='note')

urlpatterns = [
    path('', include(router.urls))
]

