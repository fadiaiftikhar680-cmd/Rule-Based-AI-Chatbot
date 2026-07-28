# 🤖 ByteBot — Rule-Based AI Chatbot

**DecodeLabs | Artificial Intelligence — Project 1**
**Batch: 2026**

A simple, rule-based chatbot built in Python that simulates basic human interaction through pure programmatic decision-making — no machine learning, just clean control flow and logic.

---

## 📌 Overview

This project is the foundation phase of the DecodeLabs AI Engineer track. Before building systems that "learn," this chatbot demonstrates how a machine can be taught to respond intelligently using explicit, deterministic rules.

It follows the **IPO Model** (Input → Process → Output):

| Phase | What Happens |
|-------|---------------|
| **Input** | User types a message; it's captured in a continuous loop |
| **Process** | Input is sanitized and matched against a dictionary of known intents |
| **Output** | A relevant response is returned, or a fallback message if unrecognized |

---

## ✨ Features

- 🔁 **Continuous loop** — the bot stays "alive" until an exit command is given
- 🧹 **Input sanitization** — handles mixed case and extra whitespace (`HeLLo ` → `hello`)
- 📖 **Dictionary-based knowledge base** — 10 intents mapped to responses using O(1) lookup instead of a slow if-elif ladder
- 🛟 **Fallback handling** — gracefully responds to anything it doesn't recognize
- 🚪 **Clean exit strategy** — multiple exit keywords (`exit`, `quit`, `bye`, `goodbye`)
- 🎭 **Light personality** — randomized responses per intent so replies don't feel robotic

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `random` (standard library only — no external dependencies)

---

## 🚀 How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone or download this repository
3. Run the chatbot:
   ```bash
   python chatbot.py
   ```
4. Start chatting! Type `help` to see what the bot understands, or `exit` to quit.

---

## 💬 Example Conversation

```
ByteBot: Hello! I'm your rule-based chatbot. Type 'exit' or 'bye' to quit.
You: hello
ByteBot: Hey! Good to see you.
You: what is your name
ByteBot: I'm ByteBot, your friendly rule-based assistant.
You: asdkjaskd
ByteBot: I do not understand that yet. Try 'help' to see what I know.
You: exit
ByteBot: Goodbye! 👋
```

---

## 🧠 Key Concepts Demonstrated

- **Control flow & decision-making logic**
- **Hash maps / dictionaries** for O(1) constant-time lookups vs. O(n) if-elif chains
- **Input normalization** for robust matching
- **Deterministic, "white-box" AI** — every output is fully traceable and explainable, with zero hallucination risk

---

## 🔮 What's Next

This project uses **exact-match** dictionary keys. The next milestone in the DecodeLabs track moves from discrete mapping to **continuous mapping** — replacing hardcoded keys with **semantic embeddings (vectors)**, enabling the bot to understand meaning and context rather than just exact words.

---

## 📬 Contact

**DecodeLabs**
📞 +91 89330 06408
✉️ decodelabs.tech@gmail.com
🌐 www.decodelabs.tech
📍 Greater Lucknow, India
