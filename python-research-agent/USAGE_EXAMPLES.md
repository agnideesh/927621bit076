# Usage Examples

Complete examples of how to use the Deep Research Agent

## Basic Usage

### Example 1: Simple Research Query

```bash
python3 research_agent.py
```

**Input:**
```
Research Topic » What is machine learning?
```

**What happens:**
1. Agent searches web using SearXNG
2. Gathers information from multiple sources
3. Verifies key facts
4. Generates comprehensive answer with citations

**Expected Output:**
```
Machine learning is a subset of artificial intelligence that enables 
systems to learn and improve from experience without explicit programming.

Key concepts:
- Supervised learning
- Unsupervised learning
- Neural networks
- Training data

Sources:
- https://en.wikipedia.org/wiki/Machine_learning
- https://www.ibm.com/topics/machine-learning
- [Additional sources]
```

---

### Example 2: Technical Research

**Input:**
```
Research Topic » Explain Retrieval-Augmented Generation (RAG) and its benefits
```

**What the agent does:**
1. Searches for "RAG retrieval augmented generation"
2. Searches for "RAG benefits LLM"
3. Verifies technical claims
4. Synthesizes information

**Expected Output:**
- Detailed explanation of RAG
- Benefits list with sources
- Technical implementation details
- Multiple source citations

---

### Example 3: Current Events

**Input:**
```
Research Topic » Latest developments in quantum computing 2025
```

**What the agent does:**
1. Searches general web for recent news
2. Searches scientific sources
3. Cross-references dates and facts
4. Provides timestamped information

---

## Advanced Usage

### Programmatic Use

```python
from research_agent import DeepResearchAgent
import os

# Initialize
agent = DeepResearchAgent(
    gemini_api_key=os.getenv("GEMINI_API_KEY"),
    searxng_url="https://searx.be"
)

# Single research query
result = agent.research("What is LangChain?")
print(result["answer"])
print(f"Success: {result['success']}")

# Multiple queries
topics = [
    "What is RAG?",
    "Benefits of hallucination reduction",
    "SearXNG vs Google"
]

for topic in topics:
    print(f"\n=== Researching: {topic} ===")
    result = agent.research(topic)
    if result["success"]:
        print(result["answer"])
```

---

## Testing Components

### Test SearXNG Connection

```python
from searxng_search import SearXNGSearchTool

# Test basic search
search = SearXNGSearchTool("https://searx.be")
results = search.search("Python programming", num_results=5)
print(results)

# Test deep search
deep_results = search.deep_search("artificial intelligence", max_results=3)
print(deep_results)
```

### Test Fact Verification

```python
import os
from verification import FactVerifier
from langchain_google_genai import ChatGoogleGenerativeAI

# Setup
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-preview-04-17",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.1
)

verifier = FactVerifier(llm)

# Verify a claim
claim = "Python was created in 1991"
context = "Python is a programming language created by Guido van Rossum in 1991"
result = verifier.verify(claim, context)
print(result)

# Detect hallucination patterns
text = "Some experts say this is definitely true without a doubt"
patterns = verifier.detect_hallucination_patterns(text)
print(f"Risk Level: {patterns['risk_level']}")
```

---

## Common Research Topics

### Technology

```
Research Topic » Compare GPT-4 vs Gemini 2.5 Flash performance
Research Topic » Explain transformer architecture in LLMs
Research Topic » What are vector databases and why use them?
Research Topic » Latest developments in edge AI
```

### Science

```
Research Topic » Explain CRISPR gene editing technology
Research Topic » What is quantum entanglement?
Research Topic » Latest climate change research findings
Research Topic » How do mRNA vaccines work?
```

### Software Development

```
Research Topic » Best practices for prompt engineering
Research Topic » Explain microservices architecture
Research Topic » What is the difference between SQL and NoSQL?
Research Topic » How to optimize Python code performance?
```

### AI/ML Specific

```
Research Topic » What are the main types of hallucinations in LLMs?
Research Topic » Explain fine-tuning vs RAG for LLMs
Research Topic » How does chain-of-thought prompting work?
Research Topic » What is the attention mechanism in transformers?
```

---

## Interactive Session Example

```bash
$ python3 research_agent.py

╭─────────────────────────────────────────╮
│          Deep Research Agent            │
│ Powered by Gemini 2.5 Flash, LangChain │
│  Hallucination Reduction: RAG + Verify  │
╰─────────────────────────────────────────╯

Research Topic » What is SearXNG?

Starting Deep Research on:
What is SearXNG?

[Agent thinks: I need to search for information about SearXNG]
[Agent uses: web_search("SearXNG meta-search engine")]
[Agent observes: 10 search results with descriptions]

Research Results:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SearXNG is a free, open-source metasearch engine that:

1. Aggregates results from 244+ search engines
   - Google, Bing, DuckDuckGo, Wikipedia, etc.

2. Privacy-focused
   - No user tracking
   - No profiling
   - No ads

3. Self-hostable
   - Full control over your search
   - No rate limits when self-hosted

4. JSON API available
   - Programmatic access
   - Integration with applications

Sources:
- https://docs.searxng.org/
- https://github.com/searxng/searxng
- https://searx.space

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Research Topic » quit

Thank you for using Deep Research Agent!
```

---

## Error Handling Examples

### Missing API Key

```bash
$ python3 research_agent.py
Error: GEMINI_API_KEY not found in environment variables
Please create a .env file with your Gemini API key
```

**Solution:**
```bash
cp .env.example .env
# Edit .env and add your key
```

### SearXNG Connection Error

```
Warning: Could not connect to SearXNG at https://example.com
You may need to use a different instance
```

**Solution:**
Edit `.env` and change `SEARXNG_URL` to a working instance:
```
SEARXNG_URL=https://searx.be
```

### Rate Limiting

```
Error performing search: 429 TOO MANY REQUESTS
```

**Solution:**
- Use a different public instance
- Self-host SearXNG
- Wait a few minutes

---

## Custom Configuration

### Using Different SearXNG Instance

```bash
# Edit .env
SEARXNG_URL=https://your-custom-instance.com
```

### Adjusting Model Parameters

Edit `research_agent.py`:

```python
self.llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-preview-04-17",
    temperature=0.1,  # Lower = more focused, less creative
    max_output_tokens=4096,  # Shorter responses
)
```

### Custom Search Categories

Edit `searxng_search.py`:

```python
categories_to_search = [
    ("general", "General Web Results"),
    ("news", "News Articles"),
    ("science", "Scientific Sources"),
    ("it", "Tech/IT Results"),  # Add more
]
```

---

## Best Practices

1. **Be Specific in Queries**
   - Good: "Explain RAG implementation with Python code examples"
   - Poor: "AI stuff"

2. **Ask for Comparisons**
   - "Compare RAG vs fine-tuning for domain-specific LLMs"

3. **Request Sources**
   - Agent automatically includes them, but you can ask for more

4. **Verify Critical Information**
   - For important claims, ask the agent to verify specifically

5. **Use Multiple Queries**
   - Break complex topics into smaller questions

---

## Performance Tips

1. **Use Specific Queries**
   - Faster and more accurate results

2. **Leverage Deep Search**
   - For comprehensive research on complex topics

3. **Check Source Quality**
   - Agent provides URLs - verify them yourself for critical work

4. **Self-Host SearXNG**
   - Eliminates rate limits
   - Faster responses
   - More control

---

## Integration Examples

### With Web Framework (Flask)

```python
from flask import Flask, request, jsonify
from research_agent import DeepResearchAgent
import os

app = Flask(__name__)

agent = DeepResearchAgent(
    gemini_api_key=os.getenv("GEMINI_API_KEY"),
    searxng_url=os.getenv("SEARXNG_URL")
)

@app.route('/research', methods=['POST'])
def research():
    topic = request.json.get('topic')
    result = agent.research(topic)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
```

### With Jupyter Notebook

```python
# Cell 1: Setup
import os
from research_agent import DeepResearchAgent
from IPython.display import Markdown, display

agent = DeepResearchAgent(
    gemini_api_key=os.getenv("GEMINI_API_KEY"),
    searxng_url="https://searx.be"
)

# Cell 2: Research function
def research_and_display(topic):
    result = agent.research(topic)
    display(Markdown(f"## {topic}"))
    display(Markdown(result["answer"]))
    return result

# Cell 3: Use it
research_and_display("What is LangChain?")
```

---

## Troubleshooting Guide

| Issue | Solution |
|-------|----------|
| API key error | Add GEMINI_API_KEY to .env |
| SearXNG connection failed | Try different instance |
| Rate limiting | Self-host or switch instance |
| Module not found | pip install -r requirements.txt |
| Slow responses | Use specific queries, check internet |
| Poor results | Refine query, use deep_search |

---

## Getting Help

1. **Read Documentation**
   - README.md - Complete guide
   - QUICKSTART.md - Fast setup
   - PROJECT_SUMMARY.txt - Overview

2. **Run Demo**
   ```bash
   python3 demo.py
   ```

3. **Test Components**
   ```bash
   python3 searxng_search.py  # Test search
   python3 verification.py     # Test verifier
   ```

4. **Check Logs**
   - The agent runs in verbose mode
   - Shows all steps and decisions

---

**Happy Researching!** 🔬
