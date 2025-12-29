'use client';

import { useState } from 'react';

export default function Home() {
  const [topic, setTopic] = useState('');
  const [explanation, setExplanation] = useState('');
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  const [feedback, setFeedback] = useState('');
  const [score, setScore] = useState(0);
  const [nextAction, setNextAction] = useState('');

  const startSession = async () => {
    const res = await fetch('/api/start-session', { method: 'POST' });
    const data = await res.json();
    alert(data.message);
  };

  const teach = async () => {
    const res = await fetch('/api/teach', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic })
    });
    const data = await res.json();
    setExplanation(data.explanation);
    setQuestion(data.question);
    setFeedback('');
    setScore(0);
    setNextAction(data.next_action);
  };

  const submitAnswer = async () => {
    const res = await fetch('/api/submit-answer', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ answer })
    });
    const data = await res.json();
    setFeedback(data.feedback);
    setScore(data.score);
    setNextAction(data.next_action);
  };

  return (
    <div style={{ padding: '20px' }}>
      <h1>NEURA AI Tutor</h1>
      <button onClick={startSession}>Start Session</button>
      <br />
      <input
        type="text"
        placeholder="Enter topic"
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
      />
      <button onClick={teach}>Teach</button>
      <br />
      <div>
        <h2>Explanation</h2>
        <p>{explanation}</p>
      </div>
      <div>
        <h2>Question</h2>
        <p>{question}</p>
      </div>
      <input
        type="text"
        placeholder="Your answer"
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
      />
      <button onClick={submitAnswer}>Submit Answer</button>
      <br />
      <div>
        <h2>Feedback</h2>
        <p>{feedback}</p>
        <p>Score: {score}</p>
        <p>Next: {nextAction}</p>
      </div>
    </div>
  );
}