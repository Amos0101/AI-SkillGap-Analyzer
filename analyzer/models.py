from django.db import models
from django.conf import settings

class SkillEntry(models.Model):
    SKILL_CATEGORIES = [
        ('data_science', 'Data Science'),
        ('web_dev', 'Web Development'),
        ('networking', 'Networking'),
        ('cyber_security', 'Cyber Security'),
        ('software_dev', 'Software Development'),
        ('ai_ml', 'AI / Machine Learning'),
        ('other', 'Other'),
    ]

    EXPERIENCE_LEVELS = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    skill_category = models.CharField(max_length=100, choices=SKILL_CATEGORIES)
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVELS)
    additional_info = models.TextField(blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.skill_category}"
