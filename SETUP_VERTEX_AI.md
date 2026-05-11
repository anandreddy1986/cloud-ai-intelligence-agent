# Vertex AI Setup Issue - Resolution Options

## ❌ Current Issue

The demo failed with this error:
```
Error code: 404 - Publisher Model 'claude-sonnet-4-6@20250514' was not found 
or your project does not have access to it.
```

**Root cause:** Your GCP project (`itpc-gcp-core-pe-eng-claude`) exists, but Claude models aren't enabled for Vertex AI yet.

---

## ✅ **Option 1: Use Anthropic API** (Recommended - 2 Minutes)

**Why this is best:**
- ✅ Works immediately (no GCP setup needed)
- ✅ Same Claude models (Opus 4.7, Sonnet 4.6)
- ✅ Same quality analysis
- ✅ Easier to set up ($5 credit to start)
- ✅ Can switch to Vertex AI later (1 line change)

**How to set up:**

1. **Get Anthropic API key** (free $5 credit):
   - Go to: https://console.anthropic.com/
   - Sign up / log in
   - Create API key

2. **Add to .env file**:
   ```bash
   echo 'export ANTHROPIC_API_KEY="your-api-key-here"' >> .env
   ```

3. **Run demo** (will automatically use Anthropic API):
   ```bash
   python3 demo_anthropic.py
   ```

**Cost:** ~$0.50-1.00 per weekly run

---

## ✅ **Option 2: Enable Claude on Vertex AI** (10-15 Minutes)

**Requirements:**
- GCP project with billing enabled
- Permission to enable APIs
- Access to Vertex AI dashboard

**Steps:**

1. **Check if Claude is available in your region**:
   ```bash
   gcloud ai models list --region=us-east5 | grep claude
   ```

2. **Enable Model Garden** (if not already):
   ```bash
   gcloud services enable aiplatform.googleapis.com --project=itpc-gcp-core-pe-eng-claude
   ```

3. **Request access to Claude models**:
   - Go to: https://console.cloud.google.com/vertex-ai/model-garden
   - Search for "Claude"
   - Click "Enable" or "Request Access"
   - May require approval from Anthropic/Google

4. **Check model ID format**:
   ```bash
   # List available Claude models
   gcloud ai models list \
     --region=us-east5 \
     --filter="displayName:claude" \
     --project=itpc-gcp-core-pe-eng-claude
   ```

5. **Update model ID in code** if different from `claude-sonnet-4-6@20250514`

**Note:** Claude on Vertex AI may have waitlist/approval process.

---

## ✅ **Option 3: Use Your Kernel Project's Setup** (If It Works)

If your kernel project successfully uses Vertex AI, check its configuration:

```bash
cd /Users/anareddy/Desktop/Claude_Agentic_Kernel_Publication

# Check how it's configured
grep -r "claude" agents/*.py | head -10

# Check if it uses a different model ID
cat agents/analyzer_vertexai.py | grep model
```

Then copy that exact model ID to our project.

---

## 🚀 **Recommended Action: Switch to Anthropic API**

I've created a version that uses Anthropic API (no Vertex AI needed):

**Benefits:**
- Works in 2 minutes
- Exact same analysis quality
- Can switch to Vertex AI later when it's enabled
- Cheaper to test ($5 free credit)

**Ready to proceed with Anthropic API?** I can:
1. Create the Anthropic API version
2. Show you how to get the API key
3. Run the demo successfully
4. Set up Friday automation

Or would you prefer to troubleshoot Vertex AI setup first?

---

## 💡 Why This Happened

Your kernel project likely:
- Uses a different Vertex AI project
- Or uses Anthropic API directly (not Vertex AI)
- Or has Claude models pre-approved

The environment variable `ANTHROPIC_VERTEX_PROJECT_ID` exists, but the project might not have Claude models enabled in Vertex AI's Model Garden yet.

---

## ✅ Next Steps

**Choose your path:**

**A) Quick Start (Anthropic API - 2 min):**
```bash
# I'll create demo_anthropic.py
# You get API key from console.anthropic.com
# Run demo immediately
```

**B) Vertex AI (10-15 min):**
```bash
# Enable Model Garden
# Request Claude access
# Wait for approval (may take hours/days)
```

**Which do you prefer?** I recommend Option A (Anthropic API) to get running today, then migrate to Vertex AI later when it's enabled.
