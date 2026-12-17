import json
import os


MEMORY_FILE = "memory/memory_store.json"


class MemoryManager:

    def __init__(self):
        self.memory_file = MEMORY_FILE
        self.create_memory_file()

    def create_memory_file(self):
        """
        Create the memory file if it does not already exist.
        """

        os.makedirs("memory", exist_ok=True)

        if not os.path.exists(self.memory_file):
            with open(
                self.memory_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    {"customers": {}},
                    file,
                    indent=4
                )

    def load_memory(self):
        """
        Load all customer memory from JSON.
        """

        with open(
            self.memory_file,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def save_memory(self, data):
        """
        Save customer memory to JSON.
        """

        with open(
            self.memory_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

    def get_customer(self, customer_id):
        """
        Get a customer's memory.

        If the customer does not exist,
        create a new customer record.
        """

        data = self.load_memory()

        if customer_id not in data["customers"]:

            data["customers"][customer_id] = {
                "summary": "",
                "issues": [],
                "status": "open"
            }

            self.save_memory(data)

        return data["customers"][customer_id]

    def add_issue(
        self,
        customer_id,
        customer_message,
        bot_response
    ):
        """
        Store a customer issue and
        the bot's response.
        """

        data = self.load_memory()

        if customer_id not in data["customers"]:

            data["customers"][customer_id] = {
                "summary": "",
                "issues": [],
                "status": "open"
            }

        issue = {
            "customer_message": customer_message,
            "bot_response": bot_response
        }

        data["customers"][customer_id]["issues"].append(issue)

        self.save_memory(data)

    def update_status(
        self,
        customer_id,
        status
    ):
        """
        Update the customer's issue status.

        Allowed statuses:
        open
        in-progress
        resolved
        """

        allowed_statuses = [
            "open",
            "in-progress",
            "resolved"
        ]

        if status not in allowed_statuses:

            raise ValueError(
                "Invalid status. "
                "Use: open, in-progress, or resolved."
            )

        data = self.load_memory()

        if customer_id not in data["customers"]:

            self.get_customer(customer_id)
            data = self.load_memory()

        data["customers"][customer_id]["status"] = status

        self.save_memory(data)

    def update_summary(
        self,
        customer_id,
        summary
    ):
        """
        Store a summary of the customer's
        previous conversation.
        """

        data = self.load_memory()

        if customer_id not in data["customers"]:

            self.get_customer(customer_id)
            data = self.load_memory()

        data["customers"][customer_id]["summary"] = summary

        self.save_memory(data)

    def get_relevant_memory(
        self,
        customer_id
    ):
        """
        Return only the most relevant
        customer memory.

        We do not send the entire history
        to the AI model.
        """

        customer = self.get_customer(customer_id)

        recent_issues = customer["issues"][-3:]

        return {
            "summary": customer["summary"],
            "recent_issues": recent_issues,
            "status": customer["status"]
        }