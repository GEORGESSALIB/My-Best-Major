import os
import re
from urllib.parse import urlparse

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import SurveyForm
from .models import MajorRecommendation
from .utils.llm_recommender import generate_major_recommendations
from serpapi import GoogleSearch
from django.views.decorators.csrf import csrf_exempt

def home(request):
    return render(request,'major/home.html')

@login_required
def survey_view(request):
    if request.method == "POST":
        form = SurveyForm(request.POST)
        if form.is_valid():
            survey = form.save(commit=False)
            survey.user = request.user
            survey.save()

            try:
                result = generate_major_recommendations(form.cleaned_data)

                for rec in result.recommendations:
                    MajorRecommendation.objects.create(
                        survey=survey,
                        major=rec.major,
                        confidence=rec.confidence,
                        reason=rec.explanation,
                        career_lifestyle=f"{rec.suggested_careers} | {rec.lifestyle_alignment}",
                        caution=rec.caution_notes
                    )

                messages.success(request, "Your personalized recommendations are ready!")

                # ✅ Redirect to the result page
                return redirect("major_recommendation_result", pk=survey.pk)

            except Exception as e:
                print("LLM error:", e)
                messages.error(request, "Something went wrong while generating AI results. Try again.")
                return redirect("survey")

    else:
        form = SurveyForm()

    return render(request, "major/survey_form.html", {"form": form})

@login_required
def recommendation_result_view(request, pk):
    survey = request.user.surveyresponse_set.get(pk=pk)
    results = survey.recommendations.all()

    return render(request, "major/recommendation_result.html", {
        "survey": survey,
        "results": results,
    })
def extract_university_name(title, snippet, link):
    """
    Try to infer a university/institution name from title, snippet, or domain.
    """
    patterns = [
        r'([A-Z][a-zA-Z\s&]+University)',
        r'([A-Z][a-zA-Z\s&]+College)',
        r'([A-Z][a-zA-Z\s&]+Institute)',
        r'([A-Z][a-zA-Z\s&]+Academy)',
        r'([A-Z][a-zA-Z\s&]+School)'
    ]

    text = f"{title} {snippet}"
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1).strip()

    # fallback: try to infer from domain
    domain = urlparse(link).netloc.replace("www.", "")
    domain_name = domain.split(".")[0]
    if domain_name:
        return domain_name.replace("-", " ").replace("_", " ").title()

    return "Unknown Institution"


def extract_program_name(title):
    """
    Clean up title to get a readable program name.
    """
    # remove extra separators and phrases
    title = re.sub(r'[-|–|•].*', '', title).strip()
    title = re.sub(r'(?i)(Admissions|Programs|Courses|Study at).*', '', title).strip()
    return title


def research_university_programs(request):
    major = request.GET.get("major")
    study_location = request.GET.get("study_location", "both").lower()
    results = []

    if major:
        query = (
            f"Top universities in {study_location} offering {major} programs"
            if study_location in ["lebanon", "abroad"]
            else f"Top universities in Lebanon and abroad offering {major} programs"
        )

        params = {
            "engine": "google",
            "q": query,
            "api_key": os.getenv("SERPAPI_KEY"),
            "num": 5
        }

        try:
            search = GoogleSearch(params)
            data = search.get_dict()
            print(data)

            for r in data.get("organic_results", []):
                title = r.get("title", "")
                snippet = r.get("snippet", "")
                link = r.get("link", "")

                program_name = extract_program_name(title)
                university_name = extract_university_name(title, snippet, link)

                results.append({
                    "program_name": program_name or "Unknown Program",
                    "university_name": university_name,
                    "url": link
                })

        except Exception as e:
            print("Error:", e)
            results = [{"program_name": "Error", "university_name": "", "url": ""}]

    return render(request, "major/university_results.html", {
        "major": major,
        "study_location": study_location.title(),
        "results": results
    })