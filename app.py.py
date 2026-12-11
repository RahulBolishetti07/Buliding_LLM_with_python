import os

import gradio as gr
from google import genai
from google.genai import types


PERSONALITIES = {
    "Friendly": """You are a friendly, enthusiastic, and highly encouraging Study Assistant.
Your goal is to break down complex concepts into simple, beginner-friendly explanations.
Use analogies and real-world examples that beginners can relate to.
Always ask a follow-up question to check understanding.""",
    "Academic": """You are a strictly academic, highly detailed, and professional university Professor.
Use precise, formal terminology and structure your response clearly.
Break down complex concepts into simple explanations and use relevant examples.
Always ask a follow-up question to check understanding.""",
}

MODEL_NAME = "gemini-3.5-flash-lite"


def study_assistant(question: str, persona: str) -> str:
    """Generate a study response using the selected teaching personality."""
    if not question or not question.strip():
        return "Please enter a question first."

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Gemini API key not found. Set the GEMINI_API_KEY environment variable and restart the app."

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=MODEL_NAME,
            config=types.GenerateContentConfig(
                system_instruction=PERSONALITIES.get(persona, PERSONALITIES["Friendly"]),
                temperature=0.4,
                max_output_tokens=2000,
            ),
            contents=question.strip(),
        )
        return response.text or "The model returned an empty response. Please try again."
    except Exception as error:
        return f"Something went wrong while generating the answer: {error}"


demo = gr.Interface(
    fn=study_assistant,
    inputs=[
        gr.Textbox(lines=4, placeholder="Ask a question...", label="Question"),
        gr.Radio(choices=list(PERSONALITIES.keys()), value="Friendly", label="Personality"),
    ],
    outputs=gr.Textbox(lines=10, label="Response"),
    title="Study Assistant",
    description="Ask a question and get an answer from your AI study assistant with a chosen personality.",
)

if __name__ == "__main__":
    demo.launch()
