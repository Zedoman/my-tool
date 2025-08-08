# WealthForge AI

WealthForge AI is an agentic financial co-pilot that helps you simulate your financial future. It uses the power of AI to provide you with insights into your financial decisions and helps you visualize the trade-offs of your choices.

## Core Innovation

The core innovation of WealthForge AI is **"Time Machine Financial Simulations"**. It uses your financial data to build a personalized digital twin of your finances and then runs multi-scenario simulations to show you the potential impact of your decisions.

For example, you can ask WealthForge AI:

> "Show me my net worth at 45 if I: (a) Increase SIPs by 20% (b) Buy that ₹50L home (c) Switch jobs with 30% salary hike"

WealthForge AI will then provide you with a detailed simulation and visualize the trade-offs as interactive timelines, such as:

> "Buying this home delays retirement by 3 years"

## How It Works

WealthForge AI is built on the Model Context Protocol (MCP) and can be connected to Puch AI. It exposes a `financial_advisor` tool that takes your financial problem as input and returns an AI-powered suggestion.

## Quick Setup Guide

### Step 1: Install Dependencies

First, make sure you have Python 3.11 or higher installed. Then:

```bash
# Create virtual environment
uv venv

# Install all required packages
uv sync

# Activate the environment
source .venv/bin/activate
```

### Step 2: Set Up Environment Variables

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

Then edit `.env` and add your details:

```env
MY_NUMBER=919876543210
GROQ_API_KEY="your_groq_api_key_here"
```

**Important Notes:**

- `MY_NUMBER`: Your WhatsApp number in the format `{country_code}{number}` (e.g., `919876543210` for +91-9876543210).
- `GROQ_API_KEY`: Your API key from [Groq](https://console.groq.com/keys).

### Step 3: Run the Server

```bash
python wealthforge/wealthforge_ai.py
```

You'll see: `🚀 Starting WealthForge AI MCP server on http://0.0.0.0:8086`

### Step 4: Make It Public (Required by Puch)

Since Puch needs to access your server over HTTPS, you need to expose your local server. You can use a service like [ngrok](https://ngrok.com/) to do this.

1.  **Install ngrok:**
    Download from https://ngrok.com/download

2.  **Start the tunnel:**
    ```bash
    ngrok http 8086
    ```

### Step 5: Connect with Puch AI

1.  **[Open Puch AI](https://wa.me/+919998881729)** in your browser.
2.  **Start a new conversation.**
3.  **Use the connect command:**
    ```
    /mcp connect https://your-domain.ngrok.app/mcp
    ```

## How to Use

Once connected, you can use the `financial_advisor` tool by simply asking a financial question. For example:

> "I want to buy a new car, but I'm not sure if I can afford it."

WealthForge AI will then provide you with a detailed analysis and suggestions.