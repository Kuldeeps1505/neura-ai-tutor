import json
from .reasoning_agent import ReasoningAgent
from .teaching_agent import TeachingAgent
from .feedback_agent import FeedbackAgent
from .reflection_agent import ReflectionAgent

class OrchestratorAgent:
    def __init__(self):
        self.reasoning = ReasoningAgent()
        self.teaching = TeachingAgent()
        self.feedback = FeedbackAgent()
        self.reflection = ReflectionAgent()
        self.level = 'intermediate'
        self.session = {}

    def start_session(self):
        self.session = {'level': self.level, 'progress': []}
        return {"message": "Session started", "level": self.level}

    def teach_concept(self, topic):
        reasoning = self.reasoning.reason(topic, self.level)
        reasoning_data = json.loads(reasoning)
        explanation = self.teaching.teach(reasoning_data['steps'], self.level)
        explanation_data = json.loads(explanation)
        question = f"What is the key insight from {topic}?"
        expected_answer = "Mock expected answer"
        self.session['current'] = {
            "explanation": explanation_data['explanation'],
            "question": question,
            "expected_answer": expected_answer
        }
        return {
            "explanation": explanation_data['explanation'],
            "question": question,
            "expected_answer": expected_answer,
            "feedback": "",
            "score": 0,
            "next_action": "evaluate"
        }

    def evaluate_answer(self, answer):
        current = self.session.get('current', {})
        feedback_data = json.loads(self.feedback.evaluate(answer, current.get('expected_answer', '')))
        reflection_data = json.loads(self.reflection.reflect(feedback_data['feedback'], feedback_data['score'], self.level))
        self.level = reflection_data['new_level']
        next_action = "next" if feedback_data['score'] > 80 else "retry"
        return {
            "feedback": feedback_data['feedback'],
            "score": feedback_data['score'],
            "next_action": next_action
        }