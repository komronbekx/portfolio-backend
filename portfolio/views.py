from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import ContactMessage, Profile, Project, Skill
from .serializers import (
    ContactMessageSerializer,
    ProfileSerializer,
    ProjectDetailSerializer,
    ProjectListSerializer,
    SkillSerializer,
)
from .utils import get_lang


class ProfileView(APIView):
    def get(self, request):
        profile = Profile.objects.first()
        if not profile:
            return Response({"detail": "Profile not configured."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProfileSerializer(profile, context={"request": request, "lang": get_lang(request)})
        return Response(serializer.data)


class SkillListView(generics.ListAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer


class ProjectListView(generics.ListAPIView):
    serializer_class = ProjectListSerializer

    def get_queryset(self):
        qs = Project.objects.prefetch_related("tech_stack")
        featured = self.request.query_params.get("featured")
        if featured in ("true", "1"):
            qs = qs.filter(is_featured=True)
        return qs

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["lang"] = get_lang(self.request)
        return ctx


class ProjectDetailView(generics.RetrieveAPIView):
    serializer_class = ProjectDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return Project.objects.prefetch_related("tech_stack", "gallery")

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["lang"] = get_lang(self.request)
        return ctx


from .notifications import send_contact_telegram_notification


class ContactCreateView(generics.CreateAPIView):
    throttle_scope = "contact"
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def perform_create(self, serializer):
        contact = serializer.save()
        send_contact_telegram_notification(contact)
