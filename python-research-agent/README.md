# 🔬 Deep Research Agent

A powerful Python-based research agent powered by **Gemini 2.5 Flash**, **LangChain**, and **SearXNG** for unlimited, undetected web searches. This agent implements advanced hallucination reduction techniques to provide accurate, well-sourced research results.

## ✨ Features

- **🤖 Gemini 2.5 Flash Integration**: Leverages Google's latest fast and efficient AI model
- **🔍 Unlimited Free Web Search**: Uses SearXNG meta-search engine (aggregates 244+ search engines)
- **🛡️ Hallucination Reduction**: Implements RAG (Retrieval-Augmented Generation) and fact verification
- **🧠 ReAct Agent Framework**: Uses LangChain's ReAct pattern for reasoning and acting
- **📊 Multi-Source Verification**: Cross-references information from multiple sources
- **🎨 Beautiful CLI Interface**: Rich terminal interface with progress indicators
- **🔒 Privacy-Focused**: No tracking, no ads, completely anonymous searches

## 🎯 Hallucination Reduction Techniques

This research agent implements multiple state-of-the-art techniques to minimize AI hallucinations:

### 1. **Retrieval-Augmented Generation (RAG)**
- All answers are grounded in real-time web search results
- Never generates information without searching first
- Anchors responses to verified external sources

### 2. **Multi-Source Cross-Verification**
- Searches multiple categories (general web, news, scientific sources)
- Cross-references information across different sources
- Identifies contradictions and inconsistencies

### 3. **Fact Verification System**
- Dedicated verification tool checks important claims
- Confidence scoring for each verification
- Identifies vague language and unsupported claims

### 4. **Transparency & Source Attribution**
- Always includes source URLs in responses
- Clearly states when information is uncertain
- Distinguishes between facts and interpretations

### 5. **Low-Temperature Sampling**
- Uses temperature=0.3 for more deterministic outputs
- Reduces creative hallucinations

### 6. **Hallucination Pattern Detection**
- Automatically detects common hallucination indicators
- Flags vague language and overconfident claims
- Monitors for lack of source citations

## 📋 Prerequisites

- **Python 3.9+** (Python 3.10+ recommended)
- **Gemini API Key** (free from Google AI Studio)
- **Internet connection** (for SearXNG access)

## 🚀 Quick Start

### 1. Clone or Download the Repository

```bash
cd python-research-agent
```

### 2. Install Dependencies

```bash
# Install pip if not already installed
python3 -m ensurepip --default-pip

# Install required packages
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key_here
SEARXNG_URL=https://search.ononoki.org
```

**Get your free Gemini API key:**
1. Go to [Google AI Studio](https://ai.google.dev/gemini-api/docs/api-key)
2. Click "Get API Key"
3. Create a new API key
4. Copy and paste it into your `.env` file

### 4. Run the Research Agent

```bash
python3 research_agent.py
```

Or make it executable:

```bash
chmod +x research_agent.py
./research_agent.py
```

## 📖 Usage

When you run the agent, it will prompt you for a research topic:

```
┌─────────────────────────────────────────────────────────┐
│            Deep Research Agent                          │
│ Powered by Gemini 2.5 Flash, LangChain, and SearXNG   │
│     Hallucination Reduction: RAG + Verification         │
└─────────────────────────────────────────────────────────┘

Research Topic » What are the latest breakthroughs in quantum computing?
```

The agent will:
1. ✅ Search the web using SearXNG
2. ✅ Gather information from multiple sources
3. ✅ Verify important facts
4. ✅ Generate a comprehensive, sourced response
5. ✅ Display results with source URLs

### Example Queries

- "Explain the latest developments in artificial intelligence"
- "What are the most effective techniques for reducing LLM hallucinations?"
- "Compare different meta-search engines"
- "What is the current state of quantum computing research?"
- "How does LangChain's ReAct agent framework work?"

## 🔧 Configuration

### SearXNG Instances

By default, the agent uses `https://search.ononoki.org`. You can use any public SearXNG instance:

**Popular Public Instances:**
- `https://search.ononoki.org`
- `https://searx.be`
- `https://searx.work`
- `https://paulgo.io`
- Find more at [searx.space](https://searx.space)

**Self-Hosting SearXNG:**

For unlimited searches without rate limits, consider self-hosting:

```bash
# Using Docker
docker pull searxng/searxng
docker run -d -p 8080:8080 searxng/searxng
```

Then set in `.env`:
```env
SEARXNG_URL=http://localhost:8080
```

See [SearXNG documentation](https://docs.searxng.org) for detailed setup.

### Model Configuration

You can modify the model settings in `research_agent.py:37-42`:

```python
self.llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-preview-04-17",  # Model version
    google_api_key=self.gemini_api_key,
    temperature=0.3,  # Lower = less creative, fewer hallucinations
    max_output_tokens=8096,  # Maximum response length
)
```

## 🏗️ Architecture

### Project Structure

```
python-research-agent/
├── research_agent.py       # Main agent application
├── searxng_search.py      # SearXNG search tool
├── verification.py        # Fact verification module
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── .env                  # Your configuration (create this)
└── README.md            # This file
```

### Components

#### 1. **DeepResearchAgent** (`research_agent.py`)
- Main orchestrator
- Integrates Gemini 2.5 Flash LLM
- Implements ReAct agent pattern
- Manages research workflow

#### 2. **SearXNGSearchTool** (`searxng_search.py`)
- Web search interface
- Supports basic and deep searches
- Multi-category search capability
- Formats results for LLM consumption

#### 3. **FactVerifier** (`verification.py`)
- Verifies claims against evidence
- Cross-references multiple sources
- Detects hallucination patterns
- Provides confidence scores

### Agent Tools

The ReAct agent has access to three tools:

1. **web_search**: Quick web searches for specific information
2. **deep_search**: Comprehensive searches across multiple categories
3. **verify_facts**: Fact-checking and verification

## 📊 How It Works

### ReAct Agent Pattern

The agent uses the **ReAct (Reasoning and Acting)** framework:

```
Question: [User's research topic]
  ↓
Thought: [What information do I need?]
  ↓
Action: [Use web_search tool]
  ↓
Observation: [Search results]
  ↓
Thought: [Do I need more information?]
  ↓
Action: [Use verify_facts tool]
  ↓
Observation: [Verification result]
  ↓
Thought: [I have enough verified information]
  ↓
Final Answer: [Comprehensive response with sources]
```

### Hallucination Prevention Workflow

```
User Query
    ↓
[1] Search Web (SearXNG) → Gather Facts
    ↓
[2] Extract Information → Multiple Sources
    ↓
[3] Verify Facts → Cross-Reference
    ↓
[4] Detect Patterns → Check for Hallucination Indicators
    ↓
[5] Generate Response → Ground in Evidence
    ↓
[6] Cite Sources → Transparency
    ↓
Final Response with URLs
```

## 🔍 Advanced Usage

### Testing Individual Components

**Test SearXNG Search:**
```bash
python3 searxng_search.py
```

**Test Fact Verifier:**
```bash
python3 verification.py
```

### Programmatic Usage

```python
from research_agent import DeepResearchAgent

# Initialize
agent = DeepResearchAgent(
    gemini_api_key="your_key",
    searxng_url="https://search.ononoki.org"
)

# Research a topic
result = agent.research("What is quantum entanglement?")

print(result["answer"])
```

## 🛠️ Dependencies

- **google-generativeai**: Gemini API client
- **langchain**: Agent framework
- **langchain-google-genai**: LangChain + Gemini integration
- **langchain-community**: Community tools
- **requests**: HTTP library for SearXNG
- **python-dotenv**: Environment variable management
- **rich**: Beautiful terminal formatting

## 🐛 Troubleshooting

### "GEMINI_API_KEY not found"

**Solution:** Create a `.env` file with your API key:
```bash
echo "GEMINI_API_KEY=your_key_here" > .env
```

### "Could not connect to SearXNG"

**Solutions:**
1. Try a different public instance from [searx.space](https://searx.space)
2. Check your internet connection
3. Some instances may have rate limits - consider self-hosting
4. Update `SEARXNG_URL` in `.env`

### "Module not found" errors

**Solution:** Install dependencies:
```bash
pip install --upgrade -r requirements.txt
```

### Rate Limiting Issues

**Solutions:**
1. Use a self-hosted SearXNG instance
2. Switch to a different public instance
3. Add delays between searches (modify `searxng_search.py`)

## 🎓 Understanding Hallucinations

**What are LLM Hallucinations?**

Hallucinations occur when AI models generate information that is:
- Factually incorrect
- Not supported by the input data
- Fabricated or made-up
- Presented confidently despite being wrong

**How This Agent Prevents Them:**

1. ✅ **Always searches first** - Never generates without evidence
2. ✅ **Verifies important claims** - Double-checks facts
3. ✅ **Uses multiple sources** - Cross-references information
4. ✅ **Includes source URLs** - Full transparency
5. ✅ **Low temperature** - Less creative, more factual
6. ✅ **Pattern detection** - Flags suspicious language

## 🔬 Research Use Cases

This agent is perfect for:

- 📚 **Academic Research**: Gather sources for papers
- 📰 **News Analysis**: Get multiple perspectives
- 💡 **Technology Research**: Latest developments
- 🔍 **Fact Checking**: Verify information
- 📊 **Market Research**: Industry insights
- 🧪 **Scientific Literature**: Latest findings
- 📖 **Learning**: Deep dives into topics

## 🤝 Contributing

Improvements welcome! Consider adding:

- Additional search engines
- More verification techniques
- Export to different formats (PDF, Markdown)
- Web interface
- More agent tools
- Citation formatting

## 📄 License

This project is open-source and available for educational and research purposes.

## 🙏 Acknowledgments

- **Google Gemini**: For the powerful 2.5 Flash model
- **LangChain**: For the excellent agent framework
- **SearXNG**: For privacy-respecting meta-search
- Research papers on hallucination reduction techniques

## 📚 References

### Hallucination Reduction Research
- Stanford Study (2024): 96% reduction using RAG + RLHF + Guardrails
- Voiceflow: [How to Prevent LLM Hallucinations](https://www.voiceflow.com/blog/prevent-llm-hallucinations)
- Sparkco.ai: [Cutting-edge Techniques to Reduce LLM Hallucinations 2025](https://sparkco.ai/blog/cutting-edge-techniques-to-reduce-llm-hallucinations-2025)

### Documentation
- [Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [LangChain Documentation](https://python.langchain.com/)
- [SearXNG Documentation](https://docs.searxng.org/)

## 💬 Support

If you encounter issues:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Review the [SearXNG documentation](https://docs.searxng.org)
3. Verify your Gemini API key is valid
4. Try a different SearXNG instance

## 🚀 Future Enhancements

Potential improvements:

- [ ] Add PDF export functionality
- [ ] Implement citation management (APA, MLA, etc.)
- [ ] Add image search and analysis
- [ ] Create web UI with Streamlit/Gradio
- [ ] Support for multiple languages
- [ ] Add conversation memory
- [ ] Implement result caching
- [ ] Add more verification methods
- [ ] Support for custom search engines
- [ ] Add research report generation

---

**Built with ❤️ using Gemini 2.5 Flash, LangChain, and SearXNG**

*Empowering accurate, hallucination-free research through AI*
