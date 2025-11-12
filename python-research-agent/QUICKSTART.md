# Quick Start Guide

Get up and running with the Deep Research Agent in 5 minutes!

## Step 1: Get Your Gemini API Key (2 minutes)

1. Go to [Google AI Studio](https://ai.google.dev/gemini-api/docs/api-key)
2. Click **"Get API Key"**
3. Sign in with your Google account
4. Click **"Create API key"**
5. Copy your API key

**Note:** The Gemini API is free with generous limits. No credit card required!

## Step 2: Configure the Environment (1 minute)

```bash
# Navigate to the project directory
cd python-research-agent

# Create your .env file from the example
cp .env.example .env

# Edit the .env file and paste your API key
nano .env  # or use any text editor
```

Your `.env` should look like:
```env
GEMINI_API_KEY=AIzaSyD...your_actual_key_here...xyz
SEARXNG_URL=https://searx.be
```

## Step 3: Install Dependencies (1 minute)

```bash
# Make sure pip is installed
python3 -m ensurepip --default-pip

# Install required packages
pip install -r requirements.txt --user
```

## Step 4: Run the Agent (30 seconds)

```bash
python3 research_agent.py
```

Or make it executable:
```bash
chmod +x research_agent.py
./research_agent.py
```

## Step 5: Start Researching! (30 seconds)

When prompted, enter your research topic:

```
Research Topic » What are the benefits of using LangChain?
```

The agent will:
- 🔍 Search the web using SearXNG
- 📊 Gather information from multiple sources
- ✅ Verify facts to prevent hallucinations
- 📝 Generate a comprehensive, sourced answer

## Example Topics to Try

- "What is Retrieval-Augmented Generation?"
- "Explain the latest AI breakthroughs in 2025"
- "How do I prevent LLM hallucinations?"
- "What is the difference between RAG and fine-tuning?"
- "Compare Gemini 2.5 Flash vs GPT-4"

## Troubleshooting

### "GEMINI_API_KEY not found"
- Make sure you created the `.env` file
- Check that your API key is correct
- Ensure there are no extra spaces

### "Could not connect to SearXNG"
- Try a different instance in `.env`:
  - `https://searx.be`
  - `https://searx.work`
  - `https://paulgo.io`
- Check your internet connection

### "Module not found"
```bash
pip install -r requirements.txt --user --upgrade
```

## Need Help?

- Check the full [README.md](README.md) for detailed documentation
- Run `python3 demo.py` to see the architecture
- Test individual components:
  - `python3 searxng_search.py` - Test search
  - `python3 verification.py` - Test verifier

## What's Next?

- Try different research topics
- Explore the code to understand how it works
- Modify `research_agent.py` to customize behavior
- Self-host SearXNG for unlimited searches

**Enjoy hallucination-free research!** 🎉
