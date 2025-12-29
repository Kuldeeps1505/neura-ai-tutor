const express = require('express');
const axios = require('axios');

const app = express();
app.use(express.json());

const AI_SERVICE_URL = process.env.AI_SERVICE_URL || 'http://localhost:8000';

app.post('/api/start-session', async (req, res) => {
  try {
    const response = await axios.post(`${AI_SERVICE_URL}/orchestrate`, { action: 'start' });
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: 'Failed to start session' });
  }
});

app.post('/api/teach', async (req, res) => {
  try {
    const { topic } = req.body;
    const response = await axios.post(`${AI_SERVICE_URL}/teach`, { topic });
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: 'Failed to teach' });
  }
});

app.post('/api/submit-answer', async (req, res) => {
  try {
    const { answer } = req.body;
    const response = await axios.post(`${AI_SERVICE_URL}/evaluate`, { answer });
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: 'Failed to submit answer' });
  }
});

app.get('/api/progress', async (req, res) => {
  // Mock or from DB
  res.json({ progress: 'In progress' });
});

app.listen(3001, () => console.log('Backend API Gateway running on port 3001'));