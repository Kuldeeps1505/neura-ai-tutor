# NEURA: Agentic AI Tutor & Adaptive Reasoning System

## Overview
NEURA is an intelligent agentic AI tutor that teaches concepts using step-by-step reasoning, adapts explanation depth based on learner understanding, and continuously validates comprehension through feedback loops.

## Architecture
- **Frontend**: Next.js (React, App Router) - User interface for topic selection, explanations, answers, and feedback.
- **Backend**: Node.js + Express (API Gateway) - Routes requests to AI service.
- **AI Service**: FastAPI (Python) - Multi-agent AI system for reasoning, teaching, feedback, reflection, and orchestration.
- **Databases**: PostgreSQL (users, sessions, progress, scores), MongoDB (explanations, reflections, conversation logs).
- **AI**: OpenAI GPT-4 for chain-of-thought reasoning and adaptive teaching.

### Agentic System
- **Reasoning Agent**: Breaks concepts into step-by-step logic.
- **Teaching Agent**: Presents explanations in teaching style with analogies.
- **Feedback Agent**: Evaluates answers, detects misconceptions, scores 0-100.
- **Reflection Agent**: Analyzes failures, adjusts strategy and level.
- **Orchestrator Agent**: Manages flow, retries, and progression.

## Learning Flow
1. Start session (sets initial level).
2. Teach concept (reason + explain).
3. Submit answer (evaluate).
4. If score < 80, retry with adapted explanation; else progress.
5. Update level dynamically (beginner → intermediate → advanced).

## Setup Instructions
1. **Prerequisites**: Node.js, Python 3.8+, PostgreSQL, MongoDB, OpenAI API key.
2. **Clone/Navigate**: cd to project root.
3. **Environment Variables**: Create .env in root, ai-service, etc.
   - OPENAI_API_KEY=your_key
   - DATABASE_URL=postgresql://...
   - MONGODB_URL=mongodb://...
4. **Install Dependencies**:
   - Frontend: cd frontend && npm install
   - Backend: cd backend && npm install
   - AI Service: cd ai-service && pip install -r requirements.txt
5. **Run Databases**: Start PostgreSQL and MongoDB.
6. **Run Services**:
   - AI Service: cd ai-service && python main.py
   - Backend: cd backend && npm start
   - Frontend: cd frontend && npm run dev
7. **Access**: Open http://localhost:3000

## API Endpoints
### Node.js Backend (Port 3001)
- POST /api/start-session
- POST /api/teach { "topic": "string" }
- POST /api/submit-answer { "answer": "string" }
- GET /api/progress

### FastAPI AI Service (Port 8000)
- POST /orchestrate
- POST /teach { "topic": "string" }
- POST /evaluate { "answer": "string" }

## Database Schemas
### PostgreSQL
- users (id, name, email, level)
- learning_sessions (id, user_id, start_time, end_time)
- progress (id, session_id, topic, status)
- scores (id, progress_id, score, timestamp)

### MongoDB
- explanations (topic, level, content, timestamp)
- reflections (session_id, feedback, new_level, strategy)
- conversation_logs (user_id, message, response, timestamp)

## Output Format
All responses are strict JSON:
```json
{
  "explanation": "string",
  "question": "string",
  "expected_answer": "string",
  "feedback": "string",
  "score": 0-100,
  "next_action": "evaluate|next|retry"
}
```

## Engineering Notes
- Modular agents in ai-service/agents/
- Clean separation: UI → API Gateway → AI Service → DB
- Logging: Use Python logging, Winston for Node.
- Error Handling: Try-catch, validate inputs.
- Security: Validate API keys, sanitize inputs.
- Scalability: Stateless agents, DB for persistence.

## Future Enhancements
- User authentication
- More topics and levels
- Voice input/output
- Analytics dashboard
- Integration with LMS

## License
MIT