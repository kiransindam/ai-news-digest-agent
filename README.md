
# Autonomous Weekly AI News Digest Agent

An autonomous AI research agent that collects, filters,
clusters, ranks and summarizes important AI engineering
news from multiple public sources.

## Project Objectives

- Collect AI engineering news from multiple sources.
- Remove duplicate stories.
- Analyse news using LLMs.
- Rank updates by engineering impact.
- Generate a weekly Markdown digest.
- Automate execution using GitHub Actions.

## Technology Stack

- Python 3.12
- Pydantic
- Gemini API
- Groq API
- Feedparser
- Hacker News Algolia API
- Hugging Face API
- DDGS
- RapidFuzz
- Jinja2
- Pytest
- GitHub Actions

## Project Structure

```text
src/ai_news_agent/
    main.py
    config.py
    logger.py
    sources/
    ai/

config/
data/
prompts/
reports/
templates/
tests/
```

## Local Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-news-digest-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment

```powershell
Copy-Item .env.example .env
```

### 6. Run the application

```bash
python -m ai_news_agent.main
```

### 7. Run tests

```bash
python -m pytest
```

## Development Status

- [x] Milestone 1: Project setup and foundation
- [ ] Milestone 2: News source ingestion
- [ ] Milestone 3: Deduplication and clustering
- [ ] Milestone 4: AI analysis and ranking
- [ ] Milestone 5: Digest generation
- [ ] Milestone 6: Automated testing
- [ ] Milestone 7: GitHub Actions scheduling
- [ ] Milestone 8: Final documentation and submission

## License

MIT
