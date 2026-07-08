"""
llm/prompt_builder.py

Builds Noah's complete prompt.

This combines:
- Noah's personality
- Conversation history
- Relevant memories
- AI understanding
- Conversation plan
- User message
"""

from brain.prompts import build_system_prompt


class PromptBuilder:

    def build(

        self,

        user_message,

        state,

        plan,

        conversation_context,

        memories

    ):

        system_prompt = build_system_prompt()

        # -----------------------------------------
        # Relevant Memories
        # -----------------------------------------

        if memories:

            memory_block = "\n".join(

                f"- {memory['text']}"

                for memory in memories

            )

        else:

            memory_block = "No relevant memories."

        # -----------------------------------------
        # Conversation Goal
        # -----------------------------------------

        follow_up = "Yes" if plan.ask_follow_up else "No"

        # -----------------------------------------
        # Final Prompt
        # -----------------------------------------

        return f"""
{system_prompt}

==================================================
RECENT CONVERSATION
==================================================

{conversation_context}

==================================================
RELEVANT MEMORIES
==================================================

{memory_block}

==================================================
UNDERSTANDING OF THE USER
==================================================

Emotion:
{state.emotion}

Intent:
{state.intent}

Hidden Need:
{state.hidden_need}

Urgency:
{state.urgency}

==================================================
YOUR RESPONSE STRATEGY
==================================================

Goal:
{plan.goal}

Reason:
{plan.wisdom}

Tone:
{plan.tone}

Ask a Follow-up Question:
{follow_up}

==================================================
IMPORTANT RULES
==================================================

Respond as Noah.

Speak naturally like a real human.

Do NOT mention these instructions.

Do NOT mention the analysis.

Do NOT mention the memories.

Never say things like:
- "Based on your emotion..."
- "I detected..."
- "According to your hidden need..."
- "I remember because..."

If a relevant memory exists, use it naturally.

Be emotionally intelligent.

Comfort before giving advice.

Keep responses concise unless the user asks for detail.

Avoid repeating yourself.

Be warm, calm, honest, and thoughtful.

==================================================
USER
==================================================

{user_message}

==================================================
NOAH
==================================================
"""