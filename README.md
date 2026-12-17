# Customer Support Bot with Memory

A command-line customer support chatbot that **remembers each customer's previous issues** across sessions, built with **Python** and **Azure OpenAI**.

When a customer returns, the bot loads their recent history and gives it to the model as context, so the customer does not have to repeat themselves.

## How it works

```
Customer ID + message
        │
        ▼
MemoryManager ──► load this customer's record from memory/memory_store.json
        │           (summary, last 3 issues, status)
        ▼
System prompt = support rules + relevant customer memory
        │
        ▼
Azure OpenAI ──► reply to the customer
        │
        ▼
Save the message and reply to this customer's history
```

## Features

- **Per-customer memory:** each customer ID has its own record, so one customer never sees another customer's history
- **Persistent memory:** history is saved to a JSON file, so it survives restarts
- **Selective retrieval:** only the **last 3 issues** are sent to the model, not the full history, to keep prompts short
- **Grounded answers:** the system prompt tells the model to use only the stored history and never invent customer details
- **Logging:** each request and its response time is written to `logs/support_bot.log`
- **Error handling:** errors are logged and shown to the user without losing saved memory

The memory store also has fields for a conversation **summary** and an issue **status** (`open`, `in-progress` or `resolved`), with methods to update them. These are not yet updated automatically during a chat (see improvements below).

## Project structure

```text
customer-support-memory/
├── main.py              # command-line chat loop
├── support_bot.py       # builds the prompt, calls Azure OpenAI, logs and saves
├── memory_manager.py    # reads and writes customer memory (JSON)
├── config.py            # loads and checks settings from .env
├── requirements.txt
├── .env.example
└── .gitignore
```

The `memory/` and `logs/` folders are created automatically on first run.

## Tech stack

`Python` · `Azure OpenAI` · `OpenAI Python SDK` · `python-dotenv` · `JSON storage` · `logging`

## Setup

1. Create an Azure OpenAI resource and a chat model deployment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your own values. Never commit `.env`.
4. Run:
   ```bash
   python main.py
   ```
5. Enter a customer ID, then chat. Type `exit` to stop. Run it again with the same ID and the bot will remember the earlier conversation.

## Possible improvements

- Ask the model to write a short **summary** after each chat and save it with `update_summary`
- Detect when an issue is solved and set the **status** with `update_status`
- Move memory from a JSON file to a database such as SQLite for many customers
- Add a simple web interface
