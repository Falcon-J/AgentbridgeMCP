# AgentBridge MCP

**Agent-Managed Tool Orchestration via Model Context Protocol**

A production-ready AI agent that accepts natural language queries and intelligently routes requests to tools through the Model Context Protocol (MCP) standard.

## 🎯 Overview

AgentBridge MCP demonstrates:
- **AI Agent Decision Layer**: Processes natural language queries
- **MCP Integration**: Industry-standard protocol for tool communication
- **Scalable Architecture**: Easily add new tools without modifying agent logic
- **Cloud-Native Deployment**: Running on Google Cloud Run

## 📊 Architecture

```
User Query (Natural Language)
        ↓
    FastAPI /ask Endpoint
        ↓
  Agent (Decision Layer)
        ↓
   MCP Client
        ↓
  Weather Tool (/weather)
        ↓
   JSON Response
```

## 🚀 Live Deployment

**Public URL**: `https://ai-agent-437199688342.asia-south1.run.app`

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/weather` | GET | Weather tool (MCP backend) |
| `/ask` | POST | Agent interface (main entry point) |

## 📋 Features

✅ **Agent-Driven**: Natural language processing with intelligent routing  
✅ **MCP-Compliant**: Uses industry-standard Model Context Protocol  
✅ **RESTful API**: Easy integration with external systems  
✅ **Cloud-Ready**: Containerized and deployed on Google Cloud Run  
✅ **Modular Design**: Add tools without changing core agent  
✅ **Production-Grade**: Error handling, logging, and monitoring ready

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python 3.11)
- **Infrastructure**: Google Cloud Run
- **Containerization**: Docker
- **Protocol**: Model Context Protocol (MCP)

## 📦 Project Structure

```
├── app/
│   ├── agent.py          # Agent logic & decision-making
│   ├── main.py           # FastAPI app & endpoints
│   ├── mcp_client.py     # MCP client for tool communication
│   └── mock_mcp_server.py # Mock MCP server (for local testing)
├── Dockerfile            # Container configuration
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── .gitignore           # Git ignore rules
```

## 🔧 Installation & Local Setup

### Prerequisites
- Python 3.11+
- Docker (for containerization)
- Google Cloud SDK (for deployment)

### 1. Clone & Setup

```bash
git clone https://github.com/YOUR_USERNAME/AgentBridge-MCP.git
cd AgentBridge-MCP
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Locally

```bash
# Terminal 1: Start mock MCP server (port 8001)
uvicorn app.mock_mcp_server:app --port 8001

# Terminal 2: Start main agent app (port 8080)
uvicorn app.main:app --port 8080
```

### 5. Test Locally

```bash
# Health check
curl http://localhost:8080/

# Test weather tool
curl "http://localhost:8080/weather?city=London"

# Test agent endpoint (POST request)
curl -X POST http://localhost:8080/ask \
  -H "Content-Type: application/json" \
  -d '{"query":"weather in Delhi"}'
```

Expected response:
```json
{"response": "Weather in Delhi: 28°C, Sunny"}
```

## 🐳 Docker & Cloud Deployment

### Build Docker Image

```bash
docker build -t gcr.io/agentbridgemcp/ai-agent .
```

### Push to Google Container Registry

```bash
docker push gcr.io/agentbridgemcp/ai-agent
```

### Deploy to Cloud Run

```bash
gcloud run deploy ai-agent \
  --image gcr.io/agentbridgemcp/ai-agent \
  --platform managed \
  --allow-unauthenticated \
  --region asia-south1
```

## 📡 API Usage Examples

### 1. Health Check

```bash
curl https://ai-agent-437199688342.asia-south1.run.app/
```

Response:
```json
{"message": "AI Agent is running"}
```

### 2. Direct Tool Access (Low-level)

```bash
curl "https://ai-agent-437199688342.asia-south1.run.app/weather?city=London"
```

Response:
```json
{"city": "London", "temp": 28, "condition": "Sunny"}
```

### 3. Agent Query (High-level) ⭐

```bash
curl -X POST https://ai-agent-437199688342.asia-south1.run.app/ask \
  -H "Content-Type: application/json" \
  -d '{"query":"what is the weather in Paris?"}'
```

Response:
```json
{"response": "Weather in Paris: 28°C, Sunny"}
```

### Using Postman (GUI)

1. Open Postman
2. Create new **POST** request
3. URL: `https://ai-agent-437199688342.asia-south1.run.app/ask`
4. Body (raw JSON):
   ```json
   {"query": "weather in Tokyo"}
   ```
5. Send

## 🔄 How It Works

### Agent Flow

1. **User sends query** → `/ask` endpoint
2. **Agent parses query** → Extracts intent and parameters
3. **Agent routes to tool** → Calls MCP client
4. **MCP client fetches data** → Calls `/weather` endpoint
5. **Response formatted** → Returns natural language response

### Code Example

```python
# From agent.py
def run_agent(query: str):
    if "weather" not in query.lower():
        return {"response": "Only weather queries supported for now."}
    
    # Extract city name from query
    words = query.split()
    city = words[-1]
    
    # Call MCP tool
    data = get_weather(city)
    
    # Format response
    return {
        "response": f"Weather in {city}: {data['temp']}°C, {data['condition']}"
    }
```

## 📈 Scaling & Future Enhancements

### Add New Tools

1. Create new tool endpoint in `/app`
2. Add route to `main.py`
3. Update `agent.py` to handle new tool queries
4. Redeploy

### Example: Add Currency Converter

```python
@app.get("/convert")
def convert(amount: float, from_currency: str, to_currency: str):
    # Implementation
    return {"converted": amount * exchange_rate}
```

## 🧪 Testing

```bash
# Run all tests
python -m pytest tests/

# With coverage
python -m pytest --cov=app tests/
```

## 📚 Dependencies

- **fastapi**: Web framework
- **uvicorn**: ASGI server
- **requests**: HTTP client for MCP calls
- **pydantic**: Data validation

See `requirements.txt` for full list.

## 🌐 Environment Variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `MCP_SERVER_URL` | `http://localhost:8080/weather` | MCP server endpoint |
| `PORT` | `8080` | Server port |

## 🔐 Security Notes

- ✅ No authentication required (public demo)
- ✅ No sensitive data handled
- ⚠️ For production: Add API keys, rate limiting, authentication

## 📖 Documentation

- **MCP Spec**: [Model Context Protocol](https://modelcontextprotocol.io/)
- **FastAPI Docs**: [FastAPI Framework](https://fastapi.tiangolo.com/)
- **Google Cloud Run**: [Cloud Run Documentation](https://cloud.google.com/run/docs)



"# AgentbridgeMCP" 
