from django.core.management.base import BaseCommand
from portfolio.models import Profile, Project, Skill


class Command(BaseCommand):
    help = "Seed demo profile, skills, and Edu CRM case study for portfolio."

    def handle(self, *args, **options):
        profile, created = Profile.objects.get_or_create(
            email="komronbek@example.com",
            defaults={
                "full_name": "Komronbek",
                "role_uz": "Full-Stack Developer (Python / Django & React)",
                "role_en": "Full-Stack Developer (Python / Django & React)",
                "bio_uz": (
                    "Kengaytiriladigan REST API'lar va zamonaviy React interfeyslar "
                    "yarataman. Asosiy e'tibor — toza arxitektura, statik tiplash va "
                    "real biznes jarayonlarini avtomatlashtirish."
                ),
                "bio_en": (
                    "Building scalable REST APIs and modern React interfaces with a "
                    "focus on clean architecture, static typing, and practical business "
                    "automation."
                ),
                "github_url": "https://github.com/your-username",
                "telegram_url": "https://t.me/komronbek_life",
                "linkedin_url": "https://linkedin.com/in/your-username",
                "is_open_to_work": True,
            },
        )
        self.stdout.write(
            self.style.SUCCESS(f"Profile {'created' if created else 'exists'}: {profile.full_name}")
        )

        skills_data = [
            ("Python", "backend", 1),
            ("Django", "backend", 2),
            ("Django REST Framework", "backend", 3),
            ("mypy", "backend", 4),
            ("React", "frontend", 5),
            ("TypeScript", "frontend", 6),
            ("Vite", "frontend", 7),
            ("Tailwind CSS", "frontend", 8),
            ("PostgreSQL", "database", 9),
            ("SQLite", "database", 10),
            ("Git", "tools", 11),
            ("uv", "tools", 12),
        ]

        skill_objs = []
        for name, category, order in skills_data:
            skill, _ = Skill.objects.get_or_create(
                name=name,
                defaults={"category": category, "order": order},
            )
            skill_objs.append(skill)

        edu_crm, created = Project.objects.get_or_create(
            slug="edu-crm",
            defaults={
                "title_uz": "Edu CRM — Ta'lim markazlari uchun boshqaruv tizimi",
                "title_en": "Edu CRM — Education Center Management Platform",
                "summary_uz": (
                    "O'quvchilar, guruhlar, davomat, to'lovlar va rollarga asoslangan "
                    "kirishni birlashtirgan full-stack CRM tizimi."
                ),
                "summary_en": (
                    "Full-stack CRM platform unifying students, cohorts, attendance, "
                    "billing, and role-based access control."
                ),
                "problem_uz": (
                    "Ko'plab o'quv markazlari jadval, to'lov va davomatni alohida "
                    "jadvallarda yuritadi — bu qarzdorlikni kuzatishni qiyinlashtiradi "
                    "va hisobotlarda xatolarga olib keladi."
                ),
                "problem_en": (
                    "Many training centers track schedules, tuition, and attendance in "
                    "disconnected spreadsheets, obscuring overdue balances and creating "
                    "reporting drift."
                ),
                "solution_uz": (
                    "Administrator, o'qituvchi va menejer rollari uchun yagona tizim "
                    "qurildi: guruh boshqaruvi, davomat qaydnomasi, to'lov holatlari "
                    "va tezkor filtrlash bitta ish oqimiga jamlandi."
                ),
                "solution_en": (
                    "Built a unified workflow for admins, teachers, and managers with "
                    "cohort management, attendance logs, payment tracking, and fast "
                    "filtering."
                ),
                "architecture_uz": (
                    "Backend: Python, Django, DRF, mypy bilan tiplangan servis/repo "
                    "qatlamlari. Frontend: komponentlarga ajratilgan TypeScript interfeys. "
                    "Ma'lumotlar yaxlitligi va API kontraktlari aniq ajratilgan."
                ),
                "architecture_en": (
                    "Backend: Python, Django, and DRF with mypy-checked service/repository "
                    "boundaries. Frontend: modular TypeScript UI with explicit API "
                    "contracts."
                ),
                "repo_url": "https://github.com/your-username/crm-system-backend",
                "is_featured": True,
                "order": 1,
            },
        )
        edu_crm.tech_stack.set(skill_objs)
        self.stdout.write(
            self.style.SUCCESS(f"Project {'created' if created else 'exists'}: {edu_crm.slug}")
        )
