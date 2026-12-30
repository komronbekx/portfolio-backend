from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Profile(TimeStampedModel):
    full_name = models.CharField(max_length=120)
    role_uz = models.CharField(max_length=150)
    role_en = models.CharField(max_length=150)
    bio_uz = models.TextField()
    bio_en = models.TextField()
    avatar = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume_url = models.URLField(blank=True)
    telegram_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    email = models.EmailField()
    is_open_to_work = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Skill(models.Model):
    class Category(models.TextChoices):
        BACKEND = "backend", "Backend"
        FRONTEND = "frontend", "Frontend"
        DATABASE = "database", "Database"
        TOOLS = "tools", "Tools"

    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=Category.choices)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.name} ({self.category})"


class Project(TimeStampedModel):
    slug = models.SlugField(unique=True)
    title_uz = models.CharField(max_length=160)
    title_en = models.CharField(max_length=160)
    summary_uz = models.CharField(max_length=300)
    summary_en = models.CharField(max_length=300)

    problem_uz = models.TextField(blank=True)
    problem_en = models.TextField(blank=True)
    solution_uz = models.TextField(blank=True)
    solution_en = models.TextField(blank=True)
    architecture_uz = models.TextField(blank=True)
    architecture_en = models.TextField(blank=True)

    tech_stack = models.ManyToManyField(Skill, blank=True, related_name="projects")
    cover_image = models.ImageField(upload_to="projects/", blank=True, null=True)
    repo_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["-is_featured", "order", "-created_at"]

    def __str__(self):
        return self.title_en


class ProjectGallery(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="gallery")
    image = models.ImageField(upload_to="projects/gallery/")
    caption_uz = models.CharField(max_length=200, blank=True)
    caption_en = models.CharField(max_length=200, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]


class ContactMessage(TimeStampedModel):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.email}"
