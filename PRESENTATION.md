# AgentBridge MCP - Project Presentation

## Slide 1: Project Overview

**AgentBridge MCP: Agent-Managed Tool Orchestration**

### What is it?
- AI Agent that accepts **natural language queries**
- Intelligently routes requests to appropriate **tools via MCP** (Model Context Protocol)
- **Weather service** as proof-of-concept tool
- **Production-ready** deployment on Google Cloud Run

### Key Innovation
Bridge between AI agents and real-world tools through standardized MCP interface

---

## Slide 2: System Architecture

```
User Request (Natural Language)
        ↓
    FastAPI App
        ↓
  /ask Endpoint (Agent)
        ↓
  Agent Decision Layer
  (Query Understanding)
        ↓
   MCP Client
        ↓
  Weather Tool (/weather)
        ↓
  JSON Response
        ↓
   User Gets Answer
```

### Architecture Benefits:
- ✅ **Modular**: Tools are independent, reusable
- ✅ **Scalable**: Add new tools without changing agent logic
- ✅ **MCP-Compliant**: Industry-standard protocol
- ✅ **Cloud-Native**: Containerized on Cloud Run

---

## Slide 3: Deployment & Results

### Live Deployment
🚀 **Cloud Run URL**: `https://ai-agent-437199688342.asia-south1.run.app`

### Endpoints Overview
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Health check |
| `/weather?city=X` | GET | Low-level tool access |
| `/ask` | POST | Agent interface |

### Test Command (Agent Endpoint)
```bash
curl -X POST https://ai-agent-437199688342.asia-south1.run.app/ask \
  -H "Content-Type: application/json" \
  -d '{"query":"weather in Delhi"}'
```

### Expected Response
```json
{"response": "Weather in Delhi: 28°C, Sunny"}
```

### Outcomes Achieved
- ✅ Full-stack agent implementation
- ✅ MCP integration working seamlessly
- ✅ Production deployment on Google Cloud Run
- ✅ RESTful API design
- ✅ Scalable architecture for tool expansion
- ✅ Containerized with Docker

### Technologies Used
- **Framework**: FastAPI (Python)
- **Infrastructure**: Google Cloud Run
- **Containerization**: Docker
- **Protocol**: Model Context Protocol (MCP)
- **Architecture**: Event-driven, microservices-ready

---

## Quick Links
- **Deployed App**: https://ai-agent-437199688342.asia-south1.run.app
- **GitHub Repository**: [Share your repo link]
- **Documentation**: See README.md in project root
