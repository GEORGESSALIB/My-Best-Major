from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

from .schemas import MajorRecommendationsResponse


# LLM model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# JSON output parser based on your Pydantic schema
parser = JsonOutputParser(pydantic_object=MajorRecommendationsResponse)
format_instructions = parser.get_format_instructions()
print("format is:", format_instructions)
# Prompt with ChatPromptTemplate
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        (
            "You are a professional university guidance counselor and education strategist. "
            "Your job is to help students discover the university majors that best fit their "
            "skills, interests, and personality. Be practical, specific, and realistic. "
            "Tailor your response like you are talking directly to the student, and not about him."
            "Avoid clichés or overenthusiasm — respond like an expert career advisor."
            "Return your answer **strictly as a JSON object**, with no text before or after it. "
            "Follow this format carefully:\n\n"
            "{format_instructions}"

        ),
    ),
    (
        "human",
        (
            "Hello, I need your help recommending university majors for a student based on their profile."
        ),
    ),
    (
        "ai",
        "Of course! Please share the student’s details.",
    ),
    (
        "human",
        (
            "Student profile:\n"
            "- Favorite subject: {favorite_subject}\n"
            "- Second favorite subject: {second_favorite_subject}\n"
            "- Learning style: {learning_style}\n"
            "- Future goal: {future_goal}\n"
            "- Lifestyle preference: {lifestyle_preference}\n"
            "- Preferred work type: {preferred_work_type}\n"
            "- Study location: {study_location}\n"
            "- Money priority: {money_priority}\n"
            "- Work style preference: {work_style_preference}\n"
            "- Personality traits: {personality_traits}\n\n"
            "Please suggest **exactly 3 university majors** that match this student. "
            "For each, include:\n"
            "1. The major name\n"
            "2. Confidence score (0–100)\n"
            "3. Explanation of why it fits\n"
            "4. Potential career paths\n"
            "5. Lifestyle compatibility\n"
            "6. Any caution or consideration."
            "Return only JSON following the format above."
        ),
    ),
])


# Chain
chain = prompt | llm | parser


def generate_major_recommendations(survey_data: dict):
    survey_data_with_format = survey_data.copy()
    survey_data_with_format["format_instructions"] = format_instructions

    try:
        result_dict = chain.invoke(survey_data_with_format)
        # Convert dict to Pydantic model
        result = MajorRecommendationsResponse(**result_dict)
        return result
    except Exception as e:
        print("LLM parsing failed:", e)
        raise ValueError("The LLM returned invalid output")

