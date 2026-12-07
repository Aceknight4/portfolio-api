from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# ─── public router ────────────────────────────────────
public_router = DefaultRouter()
public_router.register('projects',   views.ProjectViewSet,    basename='project')
public_router.register('skills',     views.SkillViewSet,      basename='skill')
public_router.register('experience', views.ExperienceViewSet, basename='experience')

# ─── admin router ─────────────────────────────────────
admin_router = DefaultRouter()
admin_router.register('projects',   views.AdminProjectViewSet,    basename='admin-project')
admin_router.register('skills',     views.AdminSkillViewSet,      basename='admin-skill')
admin_router.register('experience', views.AdminExperienceViewSet, basename='admin-experience')
admin_router.register('messages',   views.AdminMessageViewSet,    basename='admin-message')

urlpatterns = [
    # public endpoints
    path('health/',    views.HealthView.as_view(), name='health'),
    path('profile/',   views.ProfileView.as_view(), name='profile'),
    path('contact/',   views.ContactCreateView.as_view(), name='contact'),
    path('',           include(public_router.urls)),

    # admin CMS endpoints
    path('admin/profile/', views.AdminProfileView.as_view(), name='admin-profile'),
    path('admin/',         include(admin_router.urls)),
]