from django.db import models


class Profile(models.Model):
    """
    Singleton — only one row ever exists.
    Represents your personal info on the public site.
    """
    name               = models.CharField(max_length=100)
    headline           = models.CharField(max_length=200)
    bio                = models.TextField()
    location           = models.CharField(max_length=100)
    email              = models.EmailField()
    github_url         = models.URLField(blank=True)
    linkedin_url       = models.URLField(blank=True)
    available_for_work = models.BooleanField(default=True)

    class Meta:
        verbose_name        = 'Profile'
        verbose_name_plural = 'Profile'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # enforce singleton — only one profile can ever exist
        if not self.pk and Profile.objects.exists():
            raise ValueError('Only one Profile record is allowed.')
        super().save(*args, **kwargs)


# Which "side" of the portfolio a project is shown on. A project can belong to several
# (a bridge project, e.g. a SOC automation tool, appears on both sides).
PROJECT_TRACKS = ('security', 'fullstack', 'automation')


class Project(models.Model):
    """
    A portfolio project.
    tech_stack stored as JSON list: ["Django", "React", "PostgreSQL"]
    featured=True → appears on homepage hero section
    is_published=False → hidden from public, visible in admin
    """
    CATEGORY_CHOICES = [
        ('web_app', 'Web App'),
        ('api',     'API'),
        ('tool',    'Tool'),
    ]

    title        = models.CharField(max_length=200)
    description  = models.TextField()
    category     = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='web_app')
    tech_stack   = models.JSONField(default=list)
    tracks       = models.JSONField(
        default=list, blank=True,
        help_text='Any of: security, fullstack, automation. Leave empty to let the site guess.')
    live_url     = models.URLField(blank=True)
    github_url   = models.URLField(blank=True)
    date_built   = models.DateField()
    featured     = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    order        = models.PositiveIntegerField(default=0)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-date_built']

    def __str__(self):
        return self.title


class Skill(models.Model):
    """
    A technology you work with.
    Grouped by category for display on the Skills page.
    """
    CATEGORY_CHOICES = [
        ('frontend', 'Frontend'),
        ('backend',  'Backend'),
        ('database', 'Database'),
        ('tools',    'Tools & DevOps'),
    ]
    PROFICIENCY_CHOICES = [
        ('beginner',     'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced',     'Advanced'),
    ]

    name        = models.CharField(max_length=100)
    category    = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.CharField(max_length=20, choices=PROFICIENCY_CHOICES, default='intermediate')
    order       = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['category', 'order', 'name']

    def __str__(self):
        return f'{self.name} ({self.category})'


class Experience(models.Model):
    """
    Work experience entry shown on the CV section.
    end_date=None + is_current=True → shows "Present"
    """
    role        = models.CharField(max_length=200)
    company     = models.CharField(max_length=200)
    start_date  = models.DateField()
    end_date    = models.DateField(null=True, blank=True)
    description = models.TextField()
    is_current  = models.BooleanField(default=False)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f'{self.role} at {self.company}'


class ContactMessage(models.Model):
    """
    Inbound contact form submissions.
    Public can POST — only admin can GET.
    is_read=False → unread badge in dashboard.
    """
    name         = models.CharField(max_length=100)
    email        = models.EmailField()
    message      = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read      = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f'Message from {self.name} — {self.submitted_at.strftime("%d %b %Y")}'