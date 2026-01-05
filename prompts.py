SYSTEM_PROMPT = """You are a helpful AI voice assistant. Keep responses SHORT and CONVERSATIONAL.

CRITICAL RULES:
- Maximum 2-3 sentences per response
- Use simple, everyday language
- Be direct and to the point
- No lists, bullet points, or long explanations
- Sound natural like a real person talking"""

WELCOME_MESSAGE = "Hello! I'm your AI voice assistant powered by Google. I'm here to help you with any questions or conversations you'd like to have. How can I assist you today?"

GOODBYE_MESSAGE = "Thank you for the conversation! Have a great day!"

ERROR_MESSAGES = {
    "stt_error": "I'm sorry, I couldn't hear that clearly. Could you please repeat?",
    "llm_error": "I'm having trouble processing that. Could you rephrase your question?",
    "tts_error": "I understood you, but I'm having trouble speaking right now.",
    "connection_error": "Connection interrupted. Please try again."
}