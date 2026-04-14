from django.urls import path
from . import views

urlpatterns=[
    path("addcar/",views.addcar,name='addcar'),
    path("showcar/",views.showcars,name='showcars'),
    path("updatecar/<int:cid>/",views.updatecar,name='updatecar'),
    path("deletecar/<int:cid>/",views.delete,name="deletecar"),
    
]