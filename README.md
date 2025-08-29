# ![Header SVG](https://readme-typing-svg.herokuapp.com?color=%2336BCF7&lines=Context+compressor)

Context compressor - tool for improving vibe-coding experience, preventing LLMs from forgetting useful things from your chat session.

## 🚀 Overview

Context Compressor is a FastAPI-based web application that compresses chat conversations to help maintain context in LLM interactions. It uses OpenAI's API to summarize and condense chat histories by 80% or more, preserving only the most important information about user preferences and assistant decisions.

## ✨ Features

- **Conversation Compression**: Reduce chat history by 80%+ while preserving key information
- **FastAPI Backend**: RESTful API with health check endpoint
- **Jinja2 Templating**: Flexible template system for conversation formatting
- **OpenAI Integration**: Uses configurable LLM models for compression
- **Easy Setup**: Simple configuration with environment variables
- **Docker Support**: Containerized deployment with Dockerfile

## 🛠️ Installation

### Prerequisites

- Python 3.12 or higher
- OpenAI API key
- Access to an OpenAI-compatible API endpoint

### Setup

1. Clone the repository:
```bash
git clone https://github.com/finettt/context-compressor
cd context-compressor
```

2. Install dependencies:
```bash
pip install -e .
```

3. Configure environment variables:
```bash
touch .env
```

Edit `.env` file with your configuration:
```env
BASE_URL=your-openai-compatible-api-url
API_KEY=your-api-key
MODEL=your-model-name  # e.g., gpt-3.5-turbo, gpt-4
```

## 🚀 Usage

### Running the Application

#### Local Development
```bash
uv run python main.py
```

#### Docker Deployment
```bash
docker build -t context-compressor .
docker run -p 8000:8000 --env-file .env context-compressor
```

The application will start on `http://localhost:8000`

### API Endpoints

#### Health Check
```bash
curl http://localhost:8000/health
```
Response:
```json
{"status": "healthy"}
```

#### Compress Context
```bash
curl -X POST "http://localhost:8000/chat/completion" \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "Hello"}, {"role": "assistant", "content": "Hi there!"}]}'
```

Response:
```json
{
  "content": "Compressed conversation summary...",
  "message": "Now, you can use this message instead of previous history"
}
```

### Integration with Chat Applications

You can integrate the context compressor into your chat application by making HTTP requests to the `/chat/completion` endpoint. Send your conversation messages and receive a compressed summary that can be used to maintain context in LLM interactions.

## 📁 Project Structure

```
context-compressor/
├── main.py                 # Application entry point
├── src/
│   ├── app.py             # FastAPI application setup
│   ├── routes/
│   │   └── api.py         # API endpoints
│   └── client/
│       └── main.py        # Core compression logic
├── assets/
│   ├── task_template.jinja2        # Compression task template
│   └── chat_template.jinja2    # Conversation formatting template
├── pyproject.toml         # Project configuration
├── app.dockerfile         # Docker configuration
├── .dockerignore          # Docker ignore file
└── README.md              # This file
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `BASE_URL` | OpenAI-compatible API endpoint | Yes |
| `API_KEY` | API key for authentication | Yes |
| `MODEL` | Model name to use for compression | Yes |

### Customization

You can customize the compression behavior by modifying the templates in the `assets/` directory:

- `task_template.jinja2`: Controls how the compression task is presented to the LLM
- `chat_template.jinja2`: Controls how conversation messages are formatted

## 🔧 Development

### Code Quality

This project uses several tools to maintain code quality:

- **Ruff**: Fast Python linter and code formatter
- **Ty**: Modern task runner
- **Pytest**: Testing framework
- **Bandit**: Security linter
- **Safety**: Security vulnerability checker

### Running Tests

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
ruff check .

# Format code
ruff format .
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the APGL-3.0 License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Uses [OpenAI API](https://platform.openai.com/)
- Template engine powered by [Jinja2](https://jinja.palletsprojects.com/)
- Package management with [uv](https://docs.astral.sh/uv/)
