import openai
import os

class ReasoningAgent:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    def reason(self, topic, level='intermediate'):
        prompt = f"""
        You are a reasoning agent. Break down the concept '{topic}' into logical, step-by-step explanations suitable for a {level} learner.
        Maintain internal chain-of-thought but output only clean, learner-friendly reasoning.
        Output in JSON format: {{"steps": ["step1", "step2", ...]}}
        """
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5
        )
        return response.choices[0].message.content.strip()