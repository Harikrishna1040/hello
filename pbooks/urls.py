from django.urls import path
from . import views
urlpatterns = [
    path('',views.display),
    path('login/',views.login),
    path('main/',views.main,name='mainurl'),
    path('insert/',views.insert,name='inserturl'),
    path('delete/',views.delete),
    path('collections/',views.collections,name='collectionurl'),
    path('drop/<int:bno>/',views.drop,name='dropurl')
]