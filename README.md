# Topic 9 - Your First Research API with Flask

## Objective
This project demonstrates a beginner-friendly Flask API that accepts a topic and returns a short one-sentence summary.

## API Endpoint
POST `/research`

### Sample JSON Input
```json
{
  "topic": "Artificial Intelligence"
}
```

### Sample Success Response
```json
{
  "success": true,
  "result": "Artificial Intelligence is the simulation of human intelligence by machines."
}
```

### Error Response
```json
{
  "success": false,
  "error": "Topic is required"
}
```

## Run the Server
```bash
python app.py
```

## Test with curl
```bash
curl -X POST http://127.0.0.1:5000/research ^
-H "Content-Type: application/json" ^
-d "{\"topic\":\"Artificial Intelligence\"}"
```
