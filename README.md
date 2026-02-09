# AI Escalation Coach for Customer Service

## Overview

AI-powered coaching for customer service agents, ensuring responses are calm, empathetic, and compliant with company policies. It flags risky wording, checks policy adherence, and suggests improved drafts for escalated customer situations.

## Features

- Policy check (refund policy adherence)
- Tone analysis (empathetic, neutral, harsh)
- Suggested response generation
- Chainlit chat UI with conversation history

## Tech Stack

- Python 3.12+, OpenAI Agents SDK, Chainlit, python-dotenv

## Setup

1. cd Customer_Service_Coach_Assisstant
2. pip install -r requirements.txt
3. Copy .env.example to .env and set OPENAI_API_KEY

## Run Commands

chainlit run app.py

## Example Use Cases

1. Describe a customer refund complaint and get coaching
2. Paste a draft response for policy and tone review
3. Ask for a suggested response to an escalation

## Folder Structure

Customer_Service_Coach_Assisstant/
├── app.py
├── config.py
├── agent_defs/__init__.py
├── services/__init__.py, tools.py
├── utils/__init__.py, config.py, logging.py
├── .env.example, README.md, requirements.txt
