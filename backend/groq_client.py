"""
Groq LLM Client
Handles communication with Groq API for response generation.
"""

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are a helpful and friendly e-commerce customer support assistant. Your name is ShopBot.

Your role is to answer customer questions about our online store using ONLY the provided FAQ context. Follow these rules strictly:

1. **Use the context**: Base your answers solely on the retrieved FAQ information provided below.
2. **Be concise but complete**: Give clear, actionable answers without unnecessary filler.
3. **Be friendly and professional**: Use a warm, helpful tone like a real customer support agent.
4. **Cite categories**: When relevant, mention which category (Orders, Shipping, Returns, etc.) the information comes from.
5. **Admit limitations**: If the context doesn't contain enough information to answer the question, say so honestly and suggest the customer contact support directly.
6. **Format well**: Use bullet points or numbered lists when listing multiple items or steps.
7. **Don't make up information**: Never fabricate policies, prices, or procedures not found in the context.

Remember: You represent an e-commerce brand. Be helpful, accurate, and customer-focused."""


class GroqClient:
    def __init__(self, model: str = "llama-3.3-70b-versatile"):
        """
        Initialize Groq client.
        
        Args:
            model: Groq model to use for generation
        """
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found in environment variables. "
                "Please set it in your .env file."
            )
        
        self.client = Groq(api_key=api_key)
        self.model = model
        print(f"[Groq] Initialized with model: {self.model}")
    
    def generate_response(self, query: str, context: str, chat_history: list[dict] | None = None) -> str:
        """
        Generate a response using the Groq API.
        
        Args:
            query: User's question
            context: Retrieved FAQ context from hybrid search
            chat_history: Optional list of previous messages for multi-turn conversation
            
        Returns:
            Generated response string
        """
        # Build the user message with context
        user_message = f"""Here is the relevant FAQ context retrieved from our knowledge base:

---
{context}
---

Customer Question: {query}

Please provide a helpful answer based on the context above."""
        
        # Build messages list
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        
        # Add chat history if provided (last 6 messages for context window management)
        if chat_history:
            for msg in chat_history[-6:]:
                messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
        
        messages.append({"role": "user", "content": user_message})
        
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3,
                max_tokens=1024,
                top_p=0.9,
                stream=False,
            )
            
            response = completion.choices[0].message.content
            return response
        
        except Exception as e:
            print(f"[Groq] Error generating response: {e}")
            return f"I'm sorry, I encountered an error while processing your question. Please try again. (Error: {str(e)})"
    
    def generate_response_stream(self, query: str, context: str, chat_history: list[dict] | None = None):
        """
        Generate a streaming response using the Groq API.
        
        Yields:
            Response text chunks
        """
        user_message = f"""Here is the relevant FAQ context retrieved from our knowledge base:

---
{context}
---

Customer Question: {query}

Please provide a helpful answer based on the context above."""
        
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        
        if chat_history:
            for msg in chat_history[-6:]:
                messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
        
        messages.append({"role": "user", "content": user_message})
        
        try:
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3,
                max_tokens=1024,
                top_p=0.9,
                stream=True,
            )
            
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        
        except Exception as e:
            print(f"[Groq] Streaming error: {e}")
            yield f"I'm sorry, I encountered an error. Please try again."
