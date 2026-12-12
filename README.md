# SupportPilot

A customer-support agent that answers from company policy, uses tools,
and hands off to a human when it is unsure. Work in progress.

## Current status
- Keyword FAQ bot with escalation (faq_bot.py)
- Policies in JSON, matching logic in support.py, tests with pytest
- Ticket and Order models (models.py)
- Gemini API wrapper with retry (llm.py)
- Chat with memory (chat_cli.py)

## Run it
1. conda activate supportpilot
2. pip install -r requirements.txt
3. Copy .env.example to .env and add your own key
4. python chat_cli.py

## Run the tests
pytest
