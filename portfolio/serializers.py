from rest_framework import serializers
from .models import (
    ContactMessage,
    Profile,
    Project,
    ProjectGallery,
    Skill, Service, Experience, Education, SiteContent,
)


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ("id", "name", "category", "order")


class ProjectGallerySerializer(serializers.ModelSerializer):
    caption = serializers.SerializerMethodField()

    class Meta:
        model = ProjectGallery
        fields = ("id", "image", "caption", "order")

    def get_caption(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.caption_en if lang == "en" else obj.caption_uz


class ProjectListSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    summary = serializers.SerializerMethodField()
    tech_stack = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = (
            "id",
            "slug",
            "title",
            "summary",
            "tech_stack",
            "cover_image",
            "repo_url",
            "live_url",
            "is_featured",
        )

    def get_title(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.title_en if lang == "en" else obj.title_uz

    def get_summary(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.summary_en if lang == "en" else obj.summary_uz


class ProjectDetailSerializer(ProjectListSerializer):
    problem = serializers.SerializerMethodField()
    solution = serializers.SerializerMethodField()
    architecture = serializers.SerializerMethodField()
    gallery = ProjectGallerySerializer(many=True, read_only=True)

    class Meta(ProjectListSerializer.Meta):
        fields = ProjectListSerializer.Meta.fields + (
            "problem",
            "solution",
            "architecture",
            "gallery",
        )

    def get_problem(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.problem_en if lang == "en" else obj.problem_uz

    def get_solution(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.solution_en if lang == "en" else obj.solution_uz

    def get_architecture(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.architecture_en if lang == "en" else obj.architecture_uz


class ProfileSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()
    bio = serializers.SerializerMethodField()

    class Meta:
        model = Profile
        fields = (
            "full_name",
            "role",
            "bio",
            "avatar",
            "resume_url",
            "telegram_url",
            "github_url",
            "linkedin_url",
            "email",
            "is_open_to_work",
        )

    def get_role(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.role_en if lang == "en" else obj.role_uz

    def get_bio(self, obj):
        lang = self.context.get("lang", "uz")
        return obj.bio_en if lang == "en" else obj.bio_uz


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ("id", "name", "email", "subject", "message", "created_at")
        read_only_fields = ("id", "created_at")


class LocalizedMixin:
    def _lang(self) -> str:
        request = self.context.get("request")
        if not request:
            return "uz"
        return "en" if request.query_params.get("lang") == "en" else "uz"


class ServiceSerializer(LocalizedMixin, serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = ("id", "title", "description")

    def get_title(self, obj: Service) -> str:
        return obj.title_en if self._lang() == "en" else obj.title_uz

    def get_description(self, obj: Service) -> str:
        return obj.description_en if self._lang() == "en" else obj.description_uz


class ExperienceSerializer(LocalizedMixin, serializers.ModelSerializer):
    role = serializers.SerializerMethodField()
    location = serializers.SerializerMethodField()
    summary = serializers.SerializerMethodField()

    class Meta:
        model = Experience
        fields = ("id", "role", "company", "period", "location", "summary")

    def get_role(self, obj: Experience) -> str:
        return obj.role_en if self._lang() == "en" else obj.role_uz

    def get_location(self, obj: Experience) -> str:
        return obj.location_en if self._lang() == "en" else obj.location_uz

    def get_summary(self, obj: Experience) -> str:
        return obj.summary_en if self._lang() == "en" else obj.summary_uz


class EducationSerializer(LocalizedMixin, serializers.ModelSerializer):
    degree = serializers.SerializerMethodField()
    institution = serializers.SerializerMethodField()
    focus = serializers.SerializerMethodField()

    class Meta:
        model = Education
        fields = ("id", "degree", "institution", "period", "focus")

    def get_degree(self, obj: Education) -> str:
        return obj.degree_en if self._lang() == "en" else obj.degree_uz

    def get_institution(self, obj: Education) -> str:
        return obj.institution_en if self._lang() == "en" else obj.institution_uz

    def get_focus(self, obj: Education) -> str:
        return obj.focus_en if self._lang() == "en" else obj.focus_uz


class SiteContentSerializer(LocalizedMixin, serializers.ModelSerializer):
    currently_label = serializers.SerializerMethodField()
    location = serializers.SerializerMethodField()
    currently_text = serializers.SerializerMethodField()
    metrics = serializers.SerializerMethodField()
    about_title = serializers.SerializerMethodField()
    about_lead = serializers.SerializerMethodField()
    about_body = serializers.SerializerMethodField()
    languages = serializers.SerializerMethodField()

    class Meta:
        model = SiteContent
        fields = (
            "currently_label",
            "location",
            "currently_text",
            "metrics",
            "about_title",
            "about_lead",
            "about_body",
            "languages",
            "focus_stack",
        )

    def get_currently_label(self, obj: SiteContent) -> str:
        return obj.currently_label_en if self._lang() == "en" else (
            obj.currently_label_uz)

    def get_location(self, obj: SiteContent) -> str:
        return obj.location_en if self._lang() == "en" else obj.location_uz

    def get_currently_text(self, obj: SiteContent) -> str:
        return obj.currently_text_en if self._lang() == "en" else obj.currently_text_uz

    def get_metrics(self, obj: SiteContent) -> list[dict[str, str]]:
        if self._lang() == "en":
            return [
                {"value": obj.metric_1_value_en, "label": obj.metric_1_label_en},
                {"value": obj.metric_2_value_en, "label": obj.metric_2_label_en},
                {"value": obj.metric_3_value_en, "label": obj.metric_3_label_en},
            ]
        return [
            {"value": obj.metric_1_value_uz, "label": obj.metric_1_label_uz},
            {"value": obj.metric_2_value_uz, "label": obj.metric_2_label_uz},
            {"value": obj.metric_3_value_uz, "label": obj.metric_3_label_uz},
        ]

    def get_about_title(self, obj: SiteContent) -> str:
        return obj.about_title_en if self._lang() == "en" else obj.about_title_uz

    def get_about_lead(self, obj: SiteContent) -> str:
        return obj.about_lead_en if self._lang() == "en" else obj.about_lead_uz

    def get_about_body(self, obj: SiteContent) -> str:
        return obj.about_body_en if self._lang() == "en" else obj.about_body_uz

    def get_languages(self, obj: SiteContent) -> str:
        return obj.languages_en if self._lang() == "en" else obj.languages_uz
