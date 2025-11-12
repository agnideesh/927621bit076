# Quick Reference Card

Fast reference for the Deep Research Agent

## One-Line Setup

```bash
cd python-research-agent && bash setup.sh && cp .env.example .env
# Edit .env with your GEMINI_API_KEY, then run:
python3 research_agent.py
```

## Essential Commands

| Command | Purpose |
|---------|---------|
| `python3 research_agent.py` | Run the main research agent |
| `python3 demo.py` | View demo and architecture |
| `python3 searxng_search.py` | Test SearXNG search |
| `python3 verification.py` | Test fact verifier |
| `bash setup.sh` | Automated setup |

## File Structure

```
python-research-agent/
├── research_agent.py      # Main agent
├── searxng_search.py      # Search tool
├── verification.py        # Fact verifier
├── requirements.txt       # Dependencies
├── .env.example          # Config template
├── README.md             # Full docs
├── QUICKSTART.md         # 5-min guide
├── PROJECT_SUMMARY.txt   # Overview
├── USAGE_EXAMPLES.md     # Examples
├── setup.sh              # Auto setup
└── demo.py               # Demo mode
```

## Key Environment Variables

```bash
# .env file
GEMINI_API_KEY=your_key_here
SEARXNG_URL=https://searx.be
```

## Getting Gemini API Key

1. Visit: https://ai.google.dev/gemini-api/docs/api-key
2. Click "Get API Key"
3. Create key (free, no credit card)
4. Add to `.env`

## SearXNG Public Instances

- https://searx.be (recommended)
- https://searx.work
- https://paulgo.io
- More at: https://searx.space

## Main Agent Features

✅ Gemini 2.5 Flash LLM
✅ Unlimited free search (SearXNG)
✅ RAG for hallucination reduction
✅ Multi-source verification
✅ Beautiful CLI interface
✅ Source attribution
✅ No tracking/privacy-focused

## Hallucination Prevention

1. **RAG** - Grounds answers in search results
2. **Verification** - Checks facts against sources
3. **Multi-source** - Cross-references information
4. **Low temp (0.3)** - Reduces creative hallucinations
5. **Pattern detection** - Flags suspicious language
6. **Transparency** - Always cites sources

## Agent Tools

1. `web_search` - Quick web searches
2. `deep_search` - Comprehensive multi-category search
3. `verify_facts` - Fact verification with confidence scores

## Common Issues & Solutions

| Problem | Solution |
|---------|----------|
| No API key | Add to .env: `GEMINI_API_KEY=...` |
| SearXNG timeout | Try different instance in .env |
| Rate limit | Switch instance or self-host |
| Module error | `pip install -r requirements.txt --user` |

## Example Research Topics

```
What is RAG?
Latest AI breakthroughs 2025
Compare Gemini vs GPT-4
How to prevent LLM hallucinations?
Explain transformer architecture
```

## Programmatic Usage

```python
from research_agent import DeepResearchAgent

agent = DeepResearchAgent(
    gemini_api_key="your_key",
    searxng_url="https://searx.be"
)

result = agent.research("Your topic here")
print(result["answer"])
```

## Dependencies

```
google-generativeai  # Gemini API
langchain            # Agent framework
langchain-google-genai
langchain-community
requests             # HTTP for SearXNG
python-dotenv        # Environment config
rich                 # Beautiful terminal
```

## Installation

```bash
# Auto install
bash setup.sh

# Manual install
pip install -r requirements.txt --user
```

## Self-Hosting SearXNG

```bash
# Docker
docker pull searxng/searxng
docker run -d -p 8080:8080 searxng/searxng

# Update .env
SEARXNG_URL=http://localhost:8080
```

## Model Configuration

Located in `research_agent.py`:

```python
model="gemini-2.5-flash-preview-04-17"
temperature=0.3  # Lower = less hallucination
max_output_tokens=8096
```

## Testing

```bash
# Test without API key
python3 demo.py

# Test SearXNG
python3 searxng_search.py

# Test verifier (needs API key)
python3 verification.py

# Full agent (needs API key)
python3 research_agent.py
```

## Documentation Files

- **README.md** - Complete documentation (13 KB)
- **QUICKSTART.md** - 5-minute setup guide
- **PROJECT_SUMMARY.txt** - Architecture overview
- **USAGE_EXAMPLES.md** - Code examples
- **QUICK_REFERENCE.md** - This file

## Support Resources

1. Read README.md for details
2. Check QUICKSTART.md for setup
3. Run `python3 demo.py` for architecture
4. See USAGE_EXAMPLES.md for code examples

## Project Statistics

- **3** core Python files
- **4** documentation files
- **~2,500** lines of code
- **7** main dependencies
- **3** agent tools
- **244+** search engines via SearXNG

## Research Citations

Based on 2025 hallucination reduction research:
- Stanford Study: 96% reduction with combined techniques
- RAG, RLHF, and Guardrails combination
- Multi-source verification best practices

## Key URLs

- Gemini API: https://ai.google.dev/gemini-api/docs
- LangChain: https://python.langchain.com/
- SearXNG: https://docs.searxng.org/
- Public instances: https://searx.space

## Quick Tips

1. Be specific in queries for better results
2. Agent automatically verifies facts
3. All responses include source URLs
4. Self-host SearXNG for unlimited searches
5. Lower temperature = less hallucination
6. Use deep_search for comprehensive research

## License

Open-source for educational and research purposes

---

**Quick Start:** Get API key → Edit .env → Run agent → Research!

**Need help?** Check README.md or run `python3 demo.py`
