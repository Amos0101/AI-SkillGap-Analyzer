from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('analyze/', views.analyze_skills, name='analyze_skills'),
    path('results/', views.analysis_results, name='analysis_results'),
]
