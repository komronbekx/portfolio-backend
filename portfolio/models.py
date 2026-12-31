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
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="gallery",
    )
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


class Service(models.Model):
    title_uz = models.CharField(max_length=120)
    title_en = models.CharField(max_length=120)
    description_uz = models.TextField()
    description_en = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.title_uz


class Experience(models.Model):
    role_uz = models.CharField(max_length=150)
    role_en = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    period = models.CharField(max_length=80)  # Masalan: 2024 — Hozir
    location_uz = models.CharField(max_length=120, default="O'zbekiston")
    location_en = models.CharField(max_length=120, default="Uzbekistan")
    summary_uz = models.TextField()
    summary_en = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self) -> str:
        return f"{self.role_uz} — {self.company}"


class Education(models.Model):
    degree_uz = models.CharField(max_length=180)
    degree_en = models.CharField(max_length=180)
    institution_uz = models.CharField(max_length=180)
    institution_en = models.CharField(max_length=180)
    period = models.CharField(max_length=80)  # Masalan: 2023 — 2027
    focus_uz = models.TextField()
    focus_en = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self) -> str:
        return f"{self.degree_uz} — {self.institution_uz}"


class SiteContent(models.Model):
    """Hero'dagi 'Hozirda' bloki, 3 ta metrika va About matnlari (admin'da 1 ta
    yozuv)."""

    currently_label_uz = models.CharField(max_length=60, default="Hozirda")
    currently_label_en = models.CharField(max_length=60, default="Currently")
    location_uz = models.CharField(max_length=80, default="O'ZBEKISTON")
    location_en = models.CharField(max_length=80, default="UZBEKISTAN")
    currently_text_uz = models.TextField()
    currently_text_en = models.TextField()

    # 3 ta metrika (Tez / Toza / Qulay)
    metric_1_value_uz = models.CharField(max_length=30, default="Tez")
    metric_1_label_uz = models.CharField(max_length=60, default="Aniq va o'z vaqtida")
    metric_1_value_en = models.CharField(max_length=30, default="Fast")
    metric_1_label_en = models.CharField(max_length=60, default="Clear & on time")

    metric_2_value_uz = models.CharField(max_length=30, default="Toza")
    metric_2_label_uz = models.CharField(max_length=60, default="Tushunarli tuzilma")
    metric_2_value_en = models.CharField(max_length=30, default="Clean")
    metric_2_label_en = models.CharField(max_length=60, default="Readable structure")

    metric_3_value_uz = models.CharField(max_length=30, default="Qulay")
    metric_3_label_uz = models.CharField(max_length=60, default="Foydalanuvchiga mos")
    metric_3_value_en = models.CharField(max_length=30, default="Simple")
    metric_3_label_en = models.CharField(max_length=60, default="User-friendly")

    # About bo'limi
    about_title_uz = models.CharField(max_length=120, default="O'zim haqimda")
    about_title_en = models.CharField(max_length=120, default="About me")
    about_lead_uz = models.TextField()
    about_lead_en = models.TextField()
    about_body_uz = models.TextField(blank=True)
    about_body_en = models.TextField(blank=True)

    languages_uz = models.CharField(max_length=120, default="O'zbek, Ingliz")
    languages_en = models.CharField(max_length=120, default="Uzbek, English")
    focus_stack = models.CharField(
        max_length=180, default="Python, Django/DRF, React, TypeScript",
    )

    class Meta:
        verbose_name = "Site Content"
        verbose_name_plural = "Site Content"

    def __str__(self) -> str:
        return "Sayt matnlari (Hero & About)"
