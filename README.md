# OpenClaw Hybrid Router 🦞

A cost-optimized AI routing system that uses a **Hybrid Architecture** to balance performance and expense.

## Architecture

This system acts as an intelligent gatekeeper:

1.  **Gatekeeper (Local Node):** Uses a local, lightweight LLM (Meta Llama 3 8B via Ollama) running on consumer hardware (e.g., NVIDIA RTX 5060) to classify user intent.
2.  **Expert Brain (Cloud API):** Uses Google's state-of-the-art **Gemini 2.5 Pro** model only for complex tasks that require deep reasoning, coding, or analysis.

### Logic Flow

- **User Input** -> **Local Router (Llama 3)**
    - *Is this a simple greeting/chat?* -> **Respond Locally (Cost: $0)**
    - *Is this a complex task?* -> **Route to Google Gemini 2.5 Pro (Cost: $)**

## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) running locally (or on a network node)
- A Google Cloud API Key with access to Gemini models

## Installation

1.  Clone this repository:
    ```bash
    git clone https://github.com/F-Rosales1/openclaw-hybrid-router.git
    cd openclaw-hybrid-router
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Configure Environment:
    Copy `.env.example` to `.env` and fill in your details:
    ```bash
    cp .env.example .env
    ```
    *   `GOOGLE_API_KEY`: Your Gemini API key.
    *   `OLLAMA_HOST`: IP address of your Ollama instance (use `127.0.0.1` if running on the same machine).

## Usage

Run the interactive chat:
```bash
python main.py
```

Or send a single prompt:
```bash
python main.py "Write a Python script to calculate Fibonacci sequence"
```

## Stack

- **Router:** Llama 3 (via Ollama)
- **Brain:** Gemini 2.5 Pro (via Google Generative AI SDK)
- **Language:** Python
