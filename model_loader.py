import torch
from huggingface_hub import login
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from transformers import AutoTokenizer, AutoModelForCausalLM
from transformers import pipeline
from dotenv import load_dotenv
import os

os.environ["GOOGLE_API_KEY"]=""
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=os.environ["GOOGLE_API_KEY"])




def generate_response(prompt: str) -> str:
    """
    Generate response using Gemma instruction-tuned LLM
    """

    # Format prompt for instruction tuning
    formatted_prompt = f"""### Instruction:
{prompt}

### Response:
"""

    inputs = formatted_prompt

    outputs = llm.invoke(inputs)
    return (f"Response:{outputs.content}")