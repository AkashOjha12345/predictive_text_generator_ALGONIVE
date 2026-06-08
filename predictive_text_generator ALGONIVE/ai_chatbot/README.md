# AI Chatbot — Algonive Task 2

An AI-powered customer support chatbot built with Python and Flask.  
It uses Natural Language Processing (NLP) pattern matching to understand user queries and provide intelligent, context-aware responses.

---

## Features

- **NLP Pattern Matching** — Regex-based intent detection to understand user queries
- **Predefined FAQ Responses** — Handles common questions about orders, payments, refunds, accounts, and more
- **AI-Generated Variety** — Multiple response variants per intent for a natural conversation feel
- **Quick Reply Buttons** — One-click shortcuts for common queries
- **Typing Indicator** — Animated dots while the bot "thinks"
- **Real-time Chat UI** — Clean, responsive chat interface
- **Industry Coverage** — E-commerce, banking, and healthcare query support

---

## Project Structure

```
ai_chatbot/
├── app.py              # Flask web server & API routes
├── chatbot.py          # NLP logic, FAQ knowledge base, response engine
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── templates/
│   └── index.html      # Chat UI (HTML + JavaScript)
└── static/
    └── style.css       # Styling
```

---

## Setup & Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the app

```bash
python app.py
```

### 3. Open in browser

```
http://127.0.0.1:5000
```

---

## How It Works

1. User types a message in the chat UI
2. The message is sent via a `POST /chat` API call (JSON)
3. `chatbot.py` matches the message against regex patterns in the FAQ knowledge base
4. A random response from the matched intent is returned
5. If no pattern matches, a fallback response is given
6. The response is displayed in the chat window with a typing animation

---

## Supported Query Categories

| Category        | Example Queries                              |
|-----------------|----------------------------------------------|
| Greetings       | "Hi", "Hello", "Hey"                         |
| Orders          | "Track my order", "Where is my shipment?"    |
| Refunds         | "I want a refund", "How to return an item?"  |
| Payments        | "Payment failed", "What payment methods?"    |
| Account         | "Forgot password", "Can't login"             |
| Products        | "Is this item in stock?", "What's the price?"|
| Contact/Agent   | "Talk to a human", "Contact support"         |
| Healthcare      | "Book appointment", "Doctor availability"    |
| Banking         | "Check balance", "Apply for loan"            |
| E-commerce      | "Apply coupon", "Any discounts?"             |

---

## Tech Stack

- **Backend:** Python, Flask
- **NLP:** Regex pattern matching (built-in `re` module)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)
- **No external ML libraries required**

---

*Built for Algonive — Task 2: AI Chatbot*
