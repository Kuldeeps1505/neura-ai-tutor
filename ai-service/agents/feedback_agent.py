import openai
import os

class FeedbackAgent:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    def evaluate(self, answer, expected_answer):
        prompt = f"""
        You are a feedback agent. Evaluate the learner's answer: '{answer}' against expected: '{expected_answer}'.
        Detect misconceptions, score understanding 0-100.
        Output in JSON format: {{"feedback": "detailed feedback", "score": 85, "misconceptions": ["list"]}}
        """
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content.strip()