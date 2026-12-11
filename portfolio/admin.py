from django.contrib import admin
from .models import Profile, Project, Skill, Experience, ContactMessage


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'headline', 'location', 'available_for_work']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display   = ['title', 'category', 'tracks', 'date_built', 'featured', 'is_published', 'order']
    list_filter    = ['category', 'featured', 'is_published']
    search_fields  = ['title', 'description']
    list_editable  = ['featured', 'is_published', 'order']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display  = ['name', 'category', 'proficiency', 'order']
    list_filter   = ['category', 'proficiency']
    list_editable = ['order']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['role', 'company', 'start_date', 'end_date', 'is_current']
    list_filter  = ['is_current']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display     = ['name', 'email', 'submitted_at', 'is_read']
    list_filter      = ['is_read']
    readonly_fields  = ['name', 'email', 'message', 'submitted_at']
    list_editable    = ['is_read']

    def has_add_permission(self, request):
        return False