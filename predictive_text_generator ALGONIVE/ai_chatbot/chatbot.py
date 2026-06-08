import re
import random

# ---------------------------------------------------------------------------
# Predefined FAQ knowledge base
# ---------------------------------------------------------------------------
FAQ = {
    # Greetings
    r"\b(hi|hello|hey|howdy|greetings)\b": [
        "Hello! How can I assist you today?",
        "Hi there! What can I help you with?",
        "Hey! I'm here to help. What's on your mind?",
    ],

    # Farewell
    r"\b(bye|goodbye|see you|take care|exit|quit)\b": [
        "Goodbye! Have a great day!",
        "See you later! Feel free to come back anytime.",
        "Take care! I'm always here if you need help.",
    ],

    # Thanks
    r"\b(thanks|thank you|thx|ty)\b": [
        "You're welcome!",
        "Happy to help!",
        "Anytime! Let me know if you need anything else.",
    ],

    # How are you
    r"\bhow are you\b": [
        "I'm doing great, thanks for asking! How can I help you?",
        "All systems running smoothly! What can I do for you?",
    ],

    # Name / identity
    r"\b(what is your name|who are you|your name)\b": [
        "I'm AlgoBot, your AI assistant powered by Algonive!",
        "My name is AlgoBot. I'm here to assist you with your queries.",
    ],

    # Help
    r"\b(help|support|assist|assistance)\b": [
        "Sure! I can help with orders, account issues, product info, and more. What do you need?",
        "I'm here to help! Please describe your issue and I'll do my best.",
    ],

    # Order status
    r"\b(order|track|tracking|shipment|delivery|shipped)\b": [
        "To track your order, please provide your order ID and I'll look it up for you.",
        "You can track your order by visiting the 'My Orders' section in your account.",
        "Your order is usually delivered within 3-5 business days. Need help tracking a specific order?",
    ],

    # Refund / return
    r"\b(refund|return|money back|cancel order)\b": [
        "Refunds are processed within 5-7 business days after we receive the returned item.",
        "To initiate a return, go to 'My Orders', select the item, and click 'Return'.",
        "Our return policy allows returns within 30 days of purchase. Can I help you start one?",
    ],

    # Payment
    r"\b(payment|pay|billing|invoice|charge|credit card|debit)\b": [
        "We accept Visa, MasterCard, UPI, net banking, and wallets like Paytm and PhonePe.",
        "If you're facing a payment issue, please check your bank statement or contact your bank.",
        "Your payment details are encrypted and secure. Is there a specific payment issue I can help with?",
    ],

    # Account
    r"\b(account|login|sign in|password|forgot password|reset)\b": [
        "To reset your password, click 'Forgot Password' on the login page.",
        "If you're having trouble logging in, try clearing your browser cache or resetting your password.",
        "Your account security is our priority. Need help with account access?",
    ],

    # Product info
    r"\b(product|item|price|cost|available|stock|buy|purchase)\b": [
        "You can browse our full product catalog on the homepage. Need help finding something specific?",
        "Product availability and pricing are updated in real time on our website.",
        "I can help you find the right product! What are you looking for?",
    ],

    # Contact / human agent
    r"\b(human|agent|representative|speak to someone|contact us|phone|email)\b": [
        "You can reach our support team at support@algonive.com or call 1800-XXX-XXXX.",
        "I'll connect you to a human agent. Please hold on...",
        "Our support team is available Mon-Sat, 9 AM to 6 PM. Email: support@algonive.com",
    ],

    # Working hours
    r"\b(hours|timing|open|available|when)\b": [
        "Our support is available Monday to Saturday, 9 AM - 6 PM IST.",
        "We're open Mon-Sat from 9 AM to 6 PM. Outside these hours, I'm still here to help!",
    ],

    # Healthcare
    r"\b(appointment|doctor|hospital|prescription|medicine|health)\b": [
        "To book an appointment, please visit our healthcare portal or call the helpline.",
        "For medical queries, please consult a certified healthcare professional.",
        "I can help you navigate our healthcare services. What do you need?",
    ],

    # Banking
    r"\b(bank|loan|interest|emi|account balance|transaction|transfer)\b": [
        "For balance inquiries, please log in to your net banking portal.",
        "Loan applications can be submitted online. Would you like the link?",
        "For transaction disputes, please contact your branch or call our banking helpline.",
    ],

    # E-commerce
    r"\b(cart|checkout|coupon|discount|offer|promo|voucher)\b": [
        "Apply your coupon code at checkout to avail the discount.",
        "Check our Offers page for the latest deals and promo codes!",
        "Discounts are automatically applied when you add eligible items to your cart.",
    ],
}

# ---------------------------------------------------------------------------
# Fallback responses when no pattern matches
# ---------------------------------------------------------------------------
FALLBACKS = [
    "I'm not sure I understand. Could you rephrase that?",
    "That's a great question! Let me connect you with a specialist for more details.",
    "I don't have an answer for that right now, but our support team can help. Email: support@algonive.com",
    "Hmm, I'm still learning! Could you provide more details so I can assist better?",
    "I didn't quite catch that. Can you try asking in a different way?",
]


def get_response(user_input: str) -> str:
    """
    Match user input against FAQ patterns and return an appropriate response.
    Falls back to a generic reply if no pattern matches.
    """
    text = user_input.lower().strip()

    if not text:
        return "Please type a message so I can help you!"

    for pattern, responses in FAQ.items():
        if re.search(pattern, text):
            return random.choice(responses)

    return random.choice(FALLBACKS)
