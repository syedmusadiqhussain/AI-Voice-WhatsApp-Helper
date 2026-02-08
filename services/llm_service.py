"""
LLM Service
==========
This module handles all interactions with Google's Gemini LLM.
It provides:
1. Message processing with context awareness.
2. Integration with web search tools (Serper).
3. Automatic function calling handling (manual implementation for control).
4. Response formatting for WhatsApp limits.
"""

import google.generativeai as genai
from google.generativeai.types import FunctionDeclaration, Tool
from config.settings import settings
from services.search_service import web_search
from utils.logger import get_logger

logger = get_logger(__name__)

# Configure Gemini
genai.configure(api_key=settings.GOOGLE_API_KEY)

# Define tools
search_tool = FunctionDeclaration(
    name="web_search",
    description="Search the web for current events, prices, comparisons, or when the user asks 'what should I' or 'latest info'.",
    parameters={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query"
            }
        },
        "required": ["query"]
    }
)

tools_obj = Tool(function_declarations=[search_tool])

# Initialize model
model = genai.GenerativeModel(
    model_name='gemini-flash-latest',
    tools=[tools_obj],
    system_instruction="""
    You are a helpful WhatsApp assistant.
    Help users decide. Use web_search for: current events, prices, comparisons, "what should I".
    Format: overview -> pros/cons -> recommendation.
    Max 1600 chars (WhatsApp limit).
    Minimal emojis.
    Be concise and direct.
    """
)

async def process_message(text: str) -> str:
    """
    Process a user message using Google Gemini with robust function calling support.

    This function:
    1. Sends the user text to Gemini.
    2. Checks if Gemini wants to call a tool (e.g., web_search).
    3. Executes the tool if requested.
    4. Feeds the tool output back to Gemini to generate the final response.

    Args:
        text (str): The user's input message.

    Returns:
        str: The final response text, truncated to 1600 chars.
    """
    try:
        logger.info(f"Processing message: {text}")
        
        # First pass
        response = await model.generate_content_async(text)
        
        candidate = response.candidates[0]
        # Check if the model wants to call a function
        for part in candidate.content.parts:
            if part.function_call:
                if part.function_call.name == "web_search":
                    query = part.function_call.args["query"]
                    logger.info(f"Function call detected: web_search('{query}')")
                    
                    # Perform search (Sync call in async function - technically blocking but fast)
                    search_result = web_search(query)
                    
                    # Feed back to model
                    final_prompt = [
                        text,
                        f"\n\nSystem: Here are the search results for your query '{query}':\n{search_result}\n\nUse these results to answer the user."
                    ]
                    
                    response = await model.generate_content_async(final_prompt)
                    return response.text[:1600]
        
        return response.text[:1600]

    except Exception as e:
        logger.error(f"Error in process_message: {e}")
        return "Sorry, something went wrong while processing your request."

