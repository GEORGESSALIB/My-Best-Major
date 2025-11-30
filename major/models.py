from django.db import models
from django.contrib.auth.models import User


class SurveyResponse(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    favorite_subject = models.CharField(max_length=100)
    second_favorite_subject = models.CharField(max_length=100, null=True, blank=True)

    learning_style = models.CharField(max_length=50)
    future_goal = models.CharField(max_length=200)
    lifestyle_preference = models.CharField(max_length=50)
    preferred_work_type = models.CharField(max_length=50)
    study_location = models.CharField(max_length=50)
    money_priority = models.CharField(max_length=50)

    # ✅ Replace sliders with one combined field
    work_style_preference = models.CharField(max_length=200, null=True, blank=True)

    # ✅ Replace free text notes with multiple-choice tags
    personality_traits = models.JSONField(default=list, blank=True, null=True)

    def __str__(self):
        return f"Survey #{self.id} - {self.user.username}"



class MajorRecommendation(models.Model):
    survey = models.ForeignKey(SurveyResponse, on_delete=models.CASCADE, related_name="recommendations")
    major = models.CharField(max_length=100)
    confidence = models.IntegerField()
    reason = models.TextField()
    career_lifestyle = models.TextField()
    caution = models.TextField()

    def __str__(self):
        return f"{self.major} ({self.confidence}%)"
