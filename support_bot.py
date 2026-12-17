import logging
import os
import time

from openai import OpenAI

from config import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT
)

from memory_manager import MemoryManager


os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/support_bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class CustomerSupportBot:

    def __init__(self):

        base_url = (
            AZURE_OPENAI_ENDPOINT.rstrip("/")
            + "/openai/v1/"
        )

        self.client = OpenAI(
            api_key=AZURE_OPENAI_API_KEY,
            base_url=base_url
        )

        self.model = AZURE_OPENAI_DEPLOYMENT

        self.memory = MemoryManager()

        logger.info(
            "Customer Support Bot initialized successfully."
        )

    def generate_response(
        self,
        customer_id,
        user_message
    ):

        logger.info(
            f"Customer request received - Customer ID: {customer_id}"
        )

        try:

            customer_memory = (
                self.memory.get_relevant_memory(
                    customer_id
                )
            )

            memory_text = f"""
Customer Summary:
{customer_memory["summary"]}

Recent Issues:
{customer_memory["recent_issues"]}

Current Issue Status:
{customer_memory["status"]}
"""

            system_prompt = f"""
You are an enterprise customer support assistant.

Your responsibilities:

1. Understand the customer's current problem.
2. Use relevant previous customer information.
3. Do not invent customer history.
4. Give clear and helpful answers.
5. Remember unresolved issues.
6. Be professional and concise.

Relevant customer memory:

{memory_text}
"""

            start_time = time.time()

            response = self.client.chat.completions.create(

                model=self.model,

                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ]
            )

            elapsed_time = time.time() - start_time

            logger.info(
                f"Azure OpenAI response received in "
                f"{elapsed_time:.2f} seconds"
            )

            answer = response.choices[0].message.content

            self.memory.add_issue(
                customer_id,
                user_message,
                answer
            )

            logger.info(
                f"Conversation saved to memory - "
                f"Customer ID: {customer_id}"
            )

            return answer

        except Exception as error:

            logger.error(
                f"Error processing request for "
                f"Customer ID {customer_id}: {error}"
            )

            raise