def chatbot():
    print("Welcome to Customer Support Chatbot!")
    print("Type 'exit' to end chat.\n")

    while True:
        user = input("You: ").lower()

        if user == "exit":
            print("Bot: Thank you! Visit again.")
            break

        elif "hello" in user or "hi" in user:
            print("Bot: Hello! How can I help you?")

        elif "price" in user:
            print("Bot: Our product prices start from ₹500.")

        elif "product" in user:
            print("Bot: We offer electronics, clothes, and accessories.")

        elif "order" in user:
            print("Bot: You can order online through our website.")

        elif "delivery" in user:
            print("Bot: Delivery takes 3-5 working days.")

        elif "refund" in user:
            print("Bot: Refund is available within 7 days of purchase.")

        elif "contact" in user:
            print("Bot: Contact us at support@example.com")

        else:
            print("Bot: Sorry, I didn't understand. Please try again.")

# Run chatbot
chatbot()




#========
OUTPUT:
Welcome to Customer Support Chatbot!
Type 'exit' to end chat.

You: hello
Bot: Hello! How can I help you?

You: what is price
Bot: Our product prices start from ₹500.

You: delivery time
Bot: Delivery takes 3-5 working days.

You: refund policy
Bot: Refund is available within 7 days of purchase.

You: exit
Bot: Thank you! Visit again.