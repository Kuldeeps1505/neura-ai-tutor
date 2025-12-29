import openai
import os

class TeachingAgent:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    def teach(self, reasoning_steps, level='intermediate'):
        prompt = f"""
        You are a teaching agent. Present the following reasoning steps in a human-like teaching style for a {level} learner.
        Use analogies and examples when appropriate.
        Reasoning steps: {reasoning_steps}
        Output in JSON format: {{"explanation": "full explanation"}}
        """
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content.strip()