from django import forms
from .models import SurveyResponse

SUBJECT_CHOICES = [
    ("math", "Math"), ("physics", "Physics"), ("chemistry", "Chemistry"),
    ("biology", "Biology"), ("geography", "Geography"), ("law", "Law"),
    ("philosophy", "Philosophy"), ("economics", "Economics"),
    ("sociology", "Sociology"), ("technology", "Technology"),
    ("history", "History"), ("languages", "Languages"),
    ("art", "Art & Design"), ("music", "Music"),
    ("sports", "Sports"), ("other", "Other"),
]

TRAIT_CHOICES = [
    ("big_picture", "I think in big visions more than small details"),
    ("detail_oriented", "I notice details others miss"),
    ("risk_taker", "I’m comfortable taking risks and trying new paths"),
    ("stability_seeker", "I prefer clear expectations and stability"),
    ("fast_paced", "I like fast-moving environments and multitasking"),
    ("deep_focus", "I prefer working deeply on one thing at a time"),
    ("empathetic", "I easily understand people's feelings"),
    ("logic_first", "I make decisions based on logic more than emotion"),
    ("curiosity_driven", "I follow my curiosity, even off the main path"),
    ("efficiency_lover", "I always try to find faster/easier ways to do things"),
    ("innovation_minded", "I like improving or reinventing things"),
    ("structure_preference", "I like clear rules and instructions"),
]

WORK_STYLE_CHOICES = [
    ("creative_problem_solving", "Creative & problem solving"),
    ("technical_building", "Technical & hands-on work"),
    ("social_helping", "Working with people / helping others"),
    ("structured_routine", "Structured tasks & stability"),
    ("research_thinking", "Research, thinking, analyzing"),
]

class SurveyForm(forms.ModelForm):
    personality_traits = forms.MultipleChoiceField(
        choices=TRAIT_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Choose the traits that feel most true to how you naturally think and make decisions.",
    )

    class Meta:
        model = SurveyResponse
        fields = [
            "favorite_subject", "second_favorite_subject",
            "learning_style", "future_goal", "lifestyle_preference",
            "preferred_work_type", "study_location", "money_priority",
            "work_style_preference", "personality_traits"
        ]

        widgets = {
            "favorite_subject": forms.Select(choices=SUBJECT_CHOICES),
            "second_favorite_subject": forms.Select(choices=SUBJECT_CHOICES),
            "learning_style": forms.Select(choices=[
                ("videos", "Watching videos"),
                ("hands_on", "Doing it myself"),
                ("reading", "Reading about it"),
                ("talking", "Talking to people")
            ]),
            "future_goal": forms.Select(choices=[
                ("make_discoveries", "Discover new things"),
                ("help_people", "Help others"),
                ("build_things", "Build/design things"),
                ("earn_money", "Earn strong income"),
                ("creative_expression", "Create art/media"),
                ("lead_teams", "Lead teams"),
                ("solve_problems", "Solve problems"),
                ("explore_world", "Travel & explore"),
                ("safe_stable", "Stable, safe job"),
                ("nature_animals", "Work with nature/animals"),
            ]),
            "lifestyle_preference": forms.Select(choices=[
                ("indoor", "Mostly indoors/office"),
                ("outdoor", "Mostly outdoors/field"),
                ("mixed", "Mix of both")
            ]),
            "preferred_work_type": forms.Select(choices=[
                ("people", "Working with people"),
                ("computers", "Computers & tech"),
                ("art", "Art & creativity"),
                ("nature", "Nature / environment"),
                ("ideas", "Thinking and planning")
            ]),
            "study_location": forms.Select(choices=[
                ("lebanon", "Lebanon"),
                ("abroad", "International"),
                ("both", "Both")
            ]),
            "money_priority": forms.Select(choices=[
                ("high", "Money matters a lot"),
                ("medium", "Money matters but not everything"),
                ("low", "Not a big priority")
            ]),
            "work_style_preference": forms.Select(choices=WORK_STYLE_CHOICES),
        }
