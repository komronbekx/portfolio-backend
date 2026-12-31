from django.urls import path
from .views import (
    ContactCreateView,
    ProfileView,
    ProjectDetailView,
    ProjectListView,
    SkillListView,
    ServiceListView,
    ExperienceListView,
    EducationListView,
    SiteContentView,
)

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("skills/", SkillListView.as_view(), name="skills"),
    path("projects/", ProjectListView.as_view(), name="project-list"),
    path("projects/<slug:slug>/", ProjectDetailView.as_view(), name="project-detail"),
    path("contact/", ContactCreateView.as_view(), name="contact-create"),
    path("services/", ServiceListView.as_view(), name="services-list"),
    path("experiences/", ExperienceListView.as_view(), name="experiences-list"),
    path("education/", EducationListView.as_view(), name="education-list"),
    path("content/", SiteContentView.as_view(), name="site-content"),
]
