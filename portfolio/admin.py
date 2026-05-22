from django.contrib import admin
from .models import Profile, AboutMe, Skill, Experience, Project, Contact, Message

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'location']

@admin.register(AboutMe)
class AboutMeAdmin(admin.ModelAdmin):
    list_display = ['degree', 'institution', 'start_year', 'end_year']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display  = ['name', 'category', 'proficiency']
    list_filter   = ['category']

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display  = ['role', 'company', 'type', 'start_date', 'is_current']
    list_filter   = ['type', 'is_current']
    search_fields = ['role', 'company']
    # Tampilkan preview gambar di admin
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html('<img src="{}" style="max-height:200px;border-radius:8px;"/>', obj.image.url)
        return "Belum ada gambar"
    image_preview.short_description = "Preview"

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'is_featured']
    list_filter  = ['is_featured']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['email']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display  = ['name', 'email', 'subject', 'sent_at', 'is_read']
    list_filter   = ['is_read']
    readonly_fields = ['name', 'email', 'subject', 'message', 'sent_at']

# Register your models here.
