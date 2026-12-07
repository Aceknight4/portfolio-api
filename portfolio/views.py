import logging

from django.db import connection
from django.http import Http404
from rest_framework import viewsets, generics, status, filters
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .models import Profile, Project, Skill, Experience, ContactMessage
from .serializers import (
    ProfileSerializer, ProjectSerializer, SkillSerializer,
    ExperienceSerializer, ContactMessageCreateSerializer,
    AdminProfileSerializer, AdminProjectSerializer,
    AdminSkillSerializer, AdminExperienceSerializer,
    AdminMessageSerializer,
)
from .notifications import notify_new_message
from .permissions import IsAdminOrReadOnly, IsAdminOnly

logger = logging.getLogger(__name__)


def get_profile_or_404():
    """The singleton Profile, or a real 404 (not an empty 200) if unseeded."""
    profile = Profile.objects.first()
    if profile is None:
        raise Http404('Profile has not been created yet.')
    return profile


# ════════════════════════════════════════════════════════
#  PUBLIC VIEWS — no token required
# ════════════════════════════════════════════════════════

class HealthView(APIView):
    """
    GET /api/health/
    Liveness + database probe. Used by the frontend to wake a spun-down
    free instance and by humans to tell "API down" from "database down":

      200 {"status": "ok",       "database": "ok"}
      503 {"status": "degraded", "database": "unavailable"}
    """
    permission_classes     = [AllowAny]
    authentication_classes = []

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute('SELECT 1')
            payload, code = {'status': 'ok', 'database': 'ok'}, status.HTTP_200_OK
        except Exception:
            logger.exception('Health check failed: database unavailable')
            payload = {'status': 'degraded', 'database': 'unavailable'}
            code = status.HTTP_503_SERVICE_UNAVAILABLE
        response = Response(payload, status=code)
        response['Cache-Control'] = 'no-store'
        return response


class ProfileView(generics.RetrieveAPIView):
    """
    GET /api/profile/
    Returns the single Profile record (404 until one exists).
    No ID needed — only one ever exists.
    """
    serializer_class   = ProfileSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        return get_profile_or_404()


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/projects/         — all published projects
    GET /api/projects/{id}/    — single project
    GET /api/projects/?category=api
    GET /api/projects/?featured=true
    GET /api/projects/?search=django
    """
    serializer_class   = ProjectSerializer
    permission_classes = [AllowAny]
    filter_backends    = [filters.SearchFilter, filters.OrderingFilter]
    search_fields      = ['title', 'description']
    ordering_fields    = ['order', 'date_built']

    def get_queryset(self):
        qs = Project.objects.filter(is_published=True)

        category = self.request.query_params.get('category')
        if category:
            qs = qs.filter(category=category)

        featured = self.request.query_params.get('featured')
        if featured and featured.lower() == 'true':
            qs = qs.filter(featured=True)

        return qs


class SkillViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/skills/ — all skills grouped by category."""
    serializer_class   = SkillSerializer
    permission_classes = [AllowAny]
    queryset           = Skill.objects.all()


class ExperienceViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/experience/ — full work history newest first."""
    serializer_class   = ExperienceSerializer
    permission_classes = [AllowAny]
    queryset           = Experience.objects.all()


class ContactCreateView(generics.CreateAPIView):
    """
    POST /api/contact/
    Anyone can submit. Stored in DB.
    Admin reads in dashboard.
    """
    serializer_class   = ContactMessageCreateSerializer
    permission_classes = [AllowAny]
    throttle_classes   = [ScopedRateThrottle]   # limit per IP: see THROTTLE_RATES['contact']
    throttle_scope     = 'contact'

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        message = serializer.save()
        notify_new_message(message)   # best-effort email; the message is already stored
        return Response(
            {'detail': 'Message received. I will be in touch soon.'},
            status=status.HTTP_201_CREATED
        )


# ════════════════════════════════════════════════════════
#  ADMIN VIEWS — token required + is_staff
# ════════════════════════════════════════════════════════

class AdminProfileView(generics.RetrieveUpdateAPIView):
    """
    GET   /api/admin/profile/   — read your profile
    PATCH /api/admin/profile/   — update bio, availability etc
    """
    serializer_class   = AdminProfileSerializer
    permission_classes = [IsAdminOnly]

    def get_object(self):
        return get_profile_or_404()


class AdminProjectViewSet(viewsets.ModelViewSet):
    """Full CRUD — shows ALL projects including unpublished drafts."""
    serializer_class   = AdminProjectSerializer
    permission_classes = [IsAdminOnly]
    queryset           = Project.objects.all()


class AdminSkillViewSet(viewsets.ModelViewSet):
    serializer_class   = AdminSkillSerializer
    permission_classes = [IsAdminOnly]
    queryset           = Skill.objects.all()


class AdminExperienceViewSet(viewsets.ModelViewSet):
    serializer_class   = AdminExperienceSerializer
    permission_classes = [IsAdminOnly]
    queryset           = Experience.objects.all()


class AdminMessageViewSet(viewsets.ModelViewSet):
    """
    GET    /api/admin/messages/     — your inbox
    PATCH  /api/admin/messages/{id}/ — mark as read
    DELETE /api/admin/messages/{id}/ — delete
    """
    serializer_class  = AdminMessageSerializer
    permission_classes = [IsAdminOnly]
    queryset          = ContactMessage.objects.all()
    # no POST or PUT — messages come from the public contact form only
    http_method_names = ['get', 'patch', 'delete', 'head', 'options']