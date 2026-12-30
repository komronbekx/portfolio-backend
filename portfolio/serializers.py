from rest_framework import serializers
from .models import ContactMessage, Profile, Project, ProjectGallery, Skill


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
