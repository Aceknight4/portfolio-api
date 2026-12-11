from rest_framework import serializers
from .models import PROJECT_TRACKS, Profile, Project, Skill, Experience, ContactMessage


# ════════════════════════════════════════════════════════
#  PUBLIC SERIALIZERS — read only, light
# ════════════════════════════════════════════════════════

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Profile
        fields = [
            'id', 'name', 'headline', 'bio',
            'location', 'email', 'github_url',
            'linkedin_url', 'available_for_work',
        ]


class ProjectSerializer(serializers.ModelSerializer):
    # human-readable version of the category choice
    category_display = serializers.CharField(
        source='get_category_display',
        read_only=True
    )

    class Meta:
        model  = Project
        fields = [
            'id', 'title', 'description', 'category',
            'category_display', 'tech_stack', 'tracks', 'live_url',
            'github_url', 'date_built', 'featured', 'order',
        ]


class SkillSerializer(serializers.ModelSerializer):
    category_display    = serializers.CharField(
        source='get_category_display',    read_only=True)
    proficiency_display = serializers.CharField(
        source='get_proficiency_display', read_only=True)

    class Meta:
        model  = Skill
        fields = [
            'id', 'name', 'category', 'category_display',
            'proficiency', 'proficiency_display', 'order',
        ]


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Experience
        fields = [
            'id', 'role', 'company', 'start_date',
            'end_date', 'description', 'is_current',
        ]


class ContactMessageCreateSerializer(serializers.ModelSerializer):
    """Write-only — public submits messages, never reads them."""
    class Meta:
        model  = ContactMessage
        fields = ['name', 'email', 'message']

    def validate_message(self, value):
        if len(value.strip()) < 10:
            raise serializers.ValidationError(
                'Message must be at least 10 characters.')
        return value


# ════════════════════════════════════════════════════════
#  ADMIN SERIALIZERS — full fields, writable
# ════════════════════════════════════════════════════════

class AdminProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Profile
        fields = '__all__'


class AdminProjectSerializer(serializers.ModelSerializer):
    """Includes is_published so admin can toggle drafts."""
    class Meta:
        model  = Project
        fields = [
            'id', 'title', 'description', 'category',
            'tech_stack', 'tracks', 'live_url', 'github_url',
            'date_built', 'featured', 'is_published',
            'order', 'created_at',
        ]

    def validate_tracks(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError('Tracks must be a list.')
        unknown = [t for t in value if t not in PROJECT_TRACKS]
        if unknown:
            raise serializers.ValidationError(
                f"Unknown track(s): {', '.join(map(str, unknown))}. "
                f"Use any of: {', '.join(PROJECT_TRACKS)}.")
        return list(dict.fromkeys(value))  # drop duplicates, keep order


class AdminSkillSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Skill
        fields = ['id', 'name', 'category', 'proficiency', 'order']


class AdminExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Experience
        fields = [
            'id', 'role', 'company', 'start_date',
            'end_date', 'description', 'is_current',
        ]


class AdminMessageSerializer(serializers.ModelSerializer):
    """Admin reads messages and marks them read. Cannot edit content."""
    class Meta:
        model        = ContactMessage
        fields       = ['id', 'name', 'email', 'message', 'submitted_at', 'is_read']
        read_only_fields = ['name', 'email', 'message', 'submitted_at']