import openai
import os

class ReflectionAgent:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    def reflect(self, feedback, score, level):
        prompt = f"""
        You are a reflection agent. Analyze feedback: '{feedback}', score: {score}, current level: {level}.
        Revise teaching strategy: simplify or deepen.
        Output in JSON format: {{"new_level": "advanced", "strategy": "deepen explanation"}}
        """
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4
        )
        return response.choices[0].message.content.strip()