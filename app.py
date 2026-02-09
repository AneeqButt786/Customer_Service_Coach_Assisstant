"""AI Escalation Coach - Chainlit App. Run with: chainlit run app.py"""

import uuid
import chainlit as cl
from agents import Runner, set_default_openai_key, trace

from config import get_config
from agent_defs import agent
from services.tools import REFUND_POLICY
from utils.logging import get_logger

logger = get_logger(__name__)

def _ensure_config():
    cfg = get_config()
    set_default_openai_key(cfg["openai_api_key"])
    return cfg

async def run_agent_turn(agent_obj, user_content, chat_history):
    if chat_history is None:
        return await Runner.run(agent_obj, user_content)
    new_input = chat_history.to_input_list() + [{"role": "user", "content": user_content}]
    return await Runner.run(agent_obj, new_input)

@cl.on_chat_start
async def on_chat_start():
    try:
        _ensure_config()
        cl.user_session.set("chat_history", None)
        policy_snippet = "Refund policy (short): " + REFUND_POLICY.strip().replace("\n", " ")
        await cl.Message(content="**Escalation Coach** - I help you write calm, empathetic, policy-aligned replies. Describe a customer situation or paste a draft response.\n\n" + policy_snippet, author="Escalation Coach").send()
    except ValueError as e:
        await cl.Message(content="Configuration Error: " + str(e), author="System").send()
        raise

@cl.on_message
async def on_message(message: cl.Message):
    chat_history = cl.user_session.get("chat_history")
    try:
        with trace(workflow_name="EscalationCoaching", group_id=str(uuid.uuid4())):
            result = await run_agent_turn(agent, message.content, chat_history)
        cl.user_session.set("chat_history", result)
        await cl.Message(content=result.final_output, author="Escalation Coach").send()
    except Exception:
        logger.exception("Agent run failed")
        await cl.Message(content="Something went wrong. Please try again.", author="Escalation Coach").send()
