
import json


faqs = {
    "business hours": "Our business is open Monday to Saturday, 9 AM to 6 PM.",
    "location": "Our office is located in Dera Ismail Khan, Pakistan.",
    "contact": "You can contact us at 0312-3456789.",
    "payment": "We accept Cash, Debit Card, and Online Payments.",
    "delivery": "Delivery usually takes 3 to 5 working days.",
    "return": "You can return a product within 7 days of purchase.",
    "products": "We offer mobiles, laptops, accessories, and other products.",
    "price": "Product prices depend on the model and specifications.",
    "discount": "We offer discounts on selected products.",
    "warranty": "Our products come with a one-year warranty."
}


greetings = ["hello", "hi", "hey", "salam", "assalam u alaikum", "AOA"]


exit_commands = ["bye", "exit", "quit", "goodbye"]


def get_response(user_message):

    message = user_message.lower().strip()

    
    if any(word in message for word in greetings):
        return "Hello! Welcome to our Customer Support Chatbot. How can I help you?"

    
    if message in exit_commands:
        return "Thank you for chatting with us. Goodbye!"

    
    if "time" in message or "open" in message or "close" in message or "hours" in message:
        return faqs["business hours"]

    
    for keyword, answer in faqs.items():
        if keyword in message:
            return answer

    
    return "Sorry, I don't understand your question. Please ask something else."



def chatbot():

    print("=" * 50)
    print("       WELCOME TO CUSTOMER SUPPORT CHATBOT")
    print("=" * 50)

    print("You can ask questions about:")
    print("- Business Hours")
    print("- Location")
    print("- Contact")
    print("- Payment")
    print("- Delivery")
    print("- Products")
    print("- Price")
    print("- Discounts")
    print("- Warranty")

    print("\nType 'bye' or 'exit' to stop the chatbot.")

    while True:

        user_input = input("\nYou: ")

        response = get_response(user_input)

        print("Chatbot:", response)

        
        if user_input.lower().strip() in exit_commands:
            break



chatbot()
