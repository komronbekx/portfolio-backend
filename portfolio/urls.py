from django.urls import path
from .views import (
    ContactCreateView,
    ProfileView,
    ProjectDetailView,
    ProjectListView,
    SkillListView,
)

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("skills/", SkillListView.as_view(), name="skills"),
    path("projects/", ProjectListView.as_view(), name="project-list"),
    path("projects/<slug:slug>/", ProjectDetailView.as_view(), name="project-detail"),
    path("contact/", ContactCreateView.as_view(), name="contact-create"),
]
