import asyncio
import json
import os
from typing import Annotated

from dotenv import load_dotenv
from fastmcp import FastMCP
from groq import Groq
from mcp import ErrorData, McpError
from mcp.types import INTERNAL_ERROR
from pydantic import BaseModel, Field


# --- Load environment variables ---
load_dotenv()

MY_NUMBER = os.environ.get("MY_NUMBER")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

if not MY_NUMBER:
    raise ValueError("Please set MY_NUMBER in your .env file")
if not GROQ_API_KEY:
    raise ValueError("Please set GROQ_API_KEY in your .env file")

# --- Rich Tool Description model ---
class RichToolDescription(BaseModel):
    description: str
    use_when: str
    side_effects: str | None = None

# --- MCP Server Setup ---
mcp = FastMCP(
    "WealthForge AI MCP Server",
)

# --- Tool: validate (required by Puch) ---
@mcp.tool
async def validate() -> str:
    if MY_NUMBER is None:
        raise McpError(ErrorData(code=INTERNAL_ERROR, message="MY_NUMBER is not set in the environment."))
    return MY_NUMBER

# --- Tool: financial_advisor ---
FinancialAdvisorDescription = RichToolDescription(
    description="Provides financial advice based on the user's financial problem.",
    use_when="Use this to get financial advice.",
    side_effects="Returns a string with financial advice.",
)

@mcp.tool(description=FinancialAdvisorDescription.model_dump_json())
async def financial_advisor(
    user_problem: Annotated[str, Field(description="The user's financial problem (can be a description, intent, or freeform query)")],
) -> str:
    """
    Handles the user's financial problem and returns advice from the AI.
    """
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        # For now, we are using a sample financial profile.
        # In a real application, this would be fetched from the MCP.
        financial_profile = {
            "name": "John Doe",
            "age": 30,
            "income": {
                "salary": 100000,
                "bonus": 20000
            },
            "expenses": {
                "rent": 30000,
                "utilities": 5000,
                "groceries": 10000,
                "transportation": 5000,
                "other": 10000
            },
            "assets": {
                "cash": 50000,
                "investments": {
                    "stocks": 100000,
                    "bonds": 50000,
                    "real_estate": 200000
                }
            },
            "liabilities": {
                "student_loan": 50000,
                "car_loan": 20000
            },
            "financial_goals": {
                "retirement_age": 60,
                "retirement_corpus": 10000000
            }
        }

        prompt = f"""
        You are a financial co-pilot called "WealthForge AI".
        You will be given a personalized digital twin of a user's finances.
        Your task is to provide actionable advice and suggestions based on the user's financial problem.

        Here is the user's financial profile:
        {json.dumps(financial_profile, indent=2)}

        Here is the user's financial problem:
        "{user_problem}"

        Please provide a detailed financial suggestion based on this problem.
        Focus on what the user should or should not do.
        """

        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama3-8b-8192",
        )

        content = chat_completion.choices[0].message.content
        if content is None:
            raise McpError(ErrorData(code=INTERNAL_ERROR, message="The AI did not return any content."))
        return content

    except Exception as e:
        raise McpError(ErrorData(code=INTERNAL_ERROR, message=str(e)))

# --- Run MCP Server ---
async def main():
    print("🚀 Starting WealthForge AI MCP server on http://0.0.0.0:8086")
    await mcp.run_async("streamable-http", host="0.0.0.0", port=8086)

if __name__ == "__main__":
    asyncio.run(main())