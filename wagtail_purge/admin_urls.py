from django.urls import path

from .views import purge


urlpatterns = [path("", purge, name="purge")]
