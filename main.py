from support_bot import CustomerSupportBot


def main():

    print("=" * 60)
    print(" CUSTOMER SUPPORT BOT WITH MEMORY")
    print("=" * 60)

    print("Type 'exit' or 'quit' to stop.")


    bot = CustomerSupportBot()


    customer_id = input(
        "\nEnter Customer ID: "
    ).strip()

    print(
        f"\nCustomer {customer_id} connected."
    )

    while True:


        user_message = input(
            "\nCustomer: "
        ).strip()


        if user_message.lower() in [
            "exit",
            "quit"
        ]:
            print("\nGoodbye!")
            break


        if not user_message:
            print(
                "Please enter a message."
            )
            continue

        try:

            # Generate AI response
            answer = bot.generate_response(
                customer_id,
                user_message
            )

            print(
                f"\nBot: {answer}"
            )

        except Exception as error:

            print(
                f"\nError: {error}"
            )


if __name__ == "__main__":
    main()