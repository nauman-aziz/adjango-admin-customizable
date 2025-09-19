from django.urls import path
from . import views
from .views import AgentListView

urlpatterns = [
    path('', views.home, name='agents-home'),
    path('', AgentListView.as_view(), name='agents-list'),
]
