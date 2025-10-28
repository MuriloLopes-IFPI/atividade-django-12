from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^produto/(?P<nome>[a-z-]+)/$', views.produto, name='produto'),
]
