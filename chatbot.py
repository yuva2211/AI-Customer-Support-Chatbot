
import pickle
from database import get_order_status

# Load trained NLP model
with open("model/chatbot_model.pkl", "rb") as file:
    model = pickle.load(file)


# Generate chatbot response
def get_response(user_message):

    message = user_message.strip()
    lower_message = message.lower()

    # Empty message
    if lower_message == "":
        return "Please enter your message."

    # Order tracking
    if lower_message.startswith("ord"):
        return get_order_status(message)

    # Return policy
    if "return" in lower_message or "refund" in lower_message:
        return "You can return eligible products within 7 days of delivery."

    # Payment information
    if "payment" in lower_message or "pay" in lower_message:
        return "We accept UPI, debit cards, credit cards and net banking."

    # Human support
    if any(word in lower_message for word in ["human", "agent", "support", "contact"]):
        return "You can contact our customer support team at support@example.com."

    # Greeting
    if lower_message in ["hi", "hello", "hey"]:
        return "Hello! Welcome to our Customer Support. How can I help you?"

    # Goodbye
    if lower_message in ["bye", "goodbye"]:
        return "Thank you for contacting us. Have a great day!"

    # Predict user intent
    probabilities = model.predict_proba([message])[0]

    confidence = max(probabilities)

    # Unknown question detection
    if confidence < 0.40:
        return "Sorry, I could not understand your question. Please contact our support team."

    tag = model.predict([message])[0]

    # Response dictionary
    responses = {
        "greeting": "Hello! Welcome to our Customer Support. How can I help you?",
        "order_status": "Please share your order ID. Example: ORD101",
        "return_policy": "You can return eligible products within 7 days of delivery.",
        "payment": "We accept UPI, debit cards, credit cards and net banking.",
        "goodbye": "Thank you for contacting us. Have a great day!"
    }

    return responses.get(
        tag,
        "Sorry, I could not understand your question."
    )
