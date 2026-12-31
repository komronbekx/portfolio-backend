from django.contrib import admin
from .models import ContactMessage, Profile, Project, ProjectGallery, Skill


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "is_open_to_work", "updated_at")
    fieldsets = (
        ("Asosiy", {"fields": ("full_name", "email", "avatar", "is_open_to_work")}),
        ("O'zbekcha", {"fields": ("role_uz", "bio_uz")}),
        ("Inglizcha", {"fields": ("role_en", "bio_en")}),
        (
            "Havolalar",
            {"fields": ("resume_url", "telegram_url", "github_url", "linkedin_url")},
        ),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "order")
    list_filter = ("category",)
    list_editable = ("category", "order")
    search_fields = ("name",)


class ProjectGalleryInline(admin.TabularInline):
    model = ProjectGallery
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title_en", "slug", "is_featured", "order", "created_at")
    list_filter = ("is_featured", "tech_stack")
    list_editable = ("is_featured", "order")
    search_fields = ("title_uz", "title_en", "slug")
    prepopulated_fields = {"slug": ("title_en",)}
    filter_horizontal = ("tech_stack",)
    inlines = [ProjectGalleryInline]
    fieldsets = (
        (
            "Meta",
            {
                "fields": (
                    "slug",
                    "cover_image",
                    "tech_stack",
                    "repo_url",
                    "live_url",
                    "is_featured",
                    "order",
                ),
            },
        ),
        (
            "O'zbekcha (UZ)",
            {
                "fields": (
                    "title_uz",
                    "summary_uz",
                    "problem_uz",
                    "solution_uz",
                    "architecture_uz",
                ),
            },
        ),
        (
            "Inglizcha (EN)",
            {
                "fields": (
                    "title_en",
                    "summary_en",
                    "problem_en",
                    "solution_en",
                    "architecture_en",
                ),
            },
        ),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read",)
    list_editable = ("is_read",)
    readonly_fields = ("name", "email", "subject", "message", "created_at")


from django.contrib import admin
from .models import Education, Experience, Service, SiteContent


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title_uz", "order", "is_active")
    list_editable = ("order", "is_active")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role_uz", "company", "period", "order")
    list_editable = ("order",)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("degree_uz", "institution_uz", "period", "order")
    list_editable = ("order",)


@admin.register(SiteContent)
class SiteContentAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteContent.objects.exists()
