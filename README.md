# AI Chatbot with Memory

A conversational AI chatbot built with Python and Groq SDK.
Maintains full conversation history using a stateful memory loop
with FIFO sliding window pruning.

## Features
- Remembers previous messages during a session
- FIFO sliding window (max 20 messages)
- Input validation gate
- Powered by Llama 3.3 via Groq API

## Setup

1. Clone this repo
2. Install dependencies:
   pip install groq python-dotenv
3. Create a .env file:
   GROQ_API_KEY=your_key_here
4. Run:
   python chatbot.py

## Project
Built as Project 1 of the DecodeLabs Generative AI Internship.