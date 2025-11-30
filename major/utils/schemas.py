from pydantic import BaseModel, Field
from typing import List

class MajorRecommendationSchema(BaseModel):
    major: str = Field(description="Recommended university major")
    confidence: int = Field(description="Confidence score 0-100")
    explanation: str = Field(description="Why this major fits the student")
    suggested_careers: str = Field(description="Possible careers related to this major")
    lifestyle_alignment: str = Field(description="Why the student's lifestyle matches this field")
    caution_notes: str = Field(description="Warnings or considerations for this major")


class MajorRecommendationsResponse(BaseModel):
    recommendations: List[MajorRecommendationSchema] = Field(
        description="List of 3 recommended majors"
    )
