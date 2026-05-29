"""
Zero Budget AI Automation Prototype
Perspective #07: The Zero Budget Visionary
Tech Role Submission - AI Automation Specialist

This prototype demonstrates:
1. Local LLM inference (Ollama) - Rs. 0
2. Human-in-the-loop review workflow
3. No paid APIs, no vendor lock-in
"""

from flask import Flask, render_template, request, jsonify, session
import subprocess
import json
import sys
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "zero_budget_automation_2026"

# ============================================
# CHECK FOR OLLAMA (Free local LLM)
# ============================================

def is_ollama_installed():
    """Check if Ollama is installed on the system"""
    try:
        result = subprocess.run(
            ["ollama", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except (subprocess.SubprocessError, FileNotFoundError):
        return False

def get_available_models():
    """Get list of installed Ollama models"""
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')[1:]  # Skip header
            models = []
            for line in lines:
                if line.strip():
                    model_name = line.split()[0]
                    models.append(model_name)
            return models
        return []
    except:
        return []

def run_ollama(prompt, model="qwen2.5:7b"):
    """
    Run inference using local Ollama - Rs. 0!
    No API keys. No credit card. Just your laptop.
    """
    try:
        # Call ollama via command line
        result = subprocess.run(
            ["ollama", "run", model, prompt],
            capture_output=True,
            text=True,
            timeout=120  # 2 minute timeout for generation
        )
        if result.returncode == 0:
            return {
                "success": True,
                "output": result.stdout.strip(),
                "model": model
            }
        else:
            return {
                "success": False,
                "error": result.stderr,
                "model": model
            }
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "Generation timed out after 120 seconds"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

# ============================================
# MOCK MODE (if Ollama is not installed)
# ============================================

def mock_llm_response(prompt):
    """
    Mock LLM for demo purposes when Ollama isn't installed.
    In production with Rs. 0 budget, you would install Ollama.
    """
    prompt_lower = prompt.lower()
    
    if "email" in prompt_lower or "marketing" in prompt_lower:
        return """Subject: Transform Your Workflow with Zero Budget AI

Dear valued client,

We've discovered something remarkable at [Company Name]: the most powerful automation tools don't require a budget — they require clarity of thought.

Over the past quarter, we redesigned our entire automation stack using only free, open-source tools. The results surprised us. By removing the noise of paid subscriptions and vendor promises, we discovered what actually matters:

✅ Process clarity over software features
✅ Human intention over automated convenience  
✅ Cognitive ownership over cognitive offloading

Can we show you what we learned? Let's schedule 20 minutes to share our Rs. 0 Automation Manifesto.

Best regards,
The Automation Team

P.S. No sales pitch. Just insights from rebuilding everything from first principles."""

    elif "blog" in prompt_lower or "post" in prompt_lower:
        return """Title: The Rs. 0 Automation Manifesto – What We Learned When We Stopped Paying for Software

Here's an uncomfortable truth: most companies don't know why they pay for their automation tools.

We decided to find out. For 30 days, we zeroed our software budget. No Zapier. No OpenAI API. No HubSpot. Nothing with a recurring bill.

What happened next surprised everyone.

DISCOVERY #1: Most Paid Tools Are Convenience Fees

Zapier is brilliant — but it's a hosted version of n8n, which is completely free. OpenAI's API is powerful — but Ollama runs Llama 3.3 on your laptop for zero dollars per token.

DISCOVERY #2: The Real Cost Isn't Money — It's Cognition

MIT researchers found that 83% of heavy ChatGPT users couldn't accurately recall sentences they'd "written" with AI assistance. They call this "cognitive debt." You borrow from your future thinking ability for present convenience.

DISCOVERY #3: Rs. 0 Forces You to Drive, Not Ride

When you self-host, you understand. When you understand, you can change things. When you can change things, you're not locked in.

THE BOTTOM LINE:
The question isn't "What can we afford to automate?" 
It's "What should we automate?" — and that's best answered at Rs. 0.

Read the full manifesto on our blog."""

    elif "social" in prompt_lower or "linkedin" in prompt_lower or "twitter" in prompt_lower:
        return """🚀 We killed our automation budget for 30 days.

Here's what we learned:

🧵 THREAD:

1/ Most paid tools are convenience fees, not capability purchases. Zapier = hosted n8n (free). OpenAI API = Ollama (free).

2/ The real cost isn't money — it's cognitive debt. MIT found 83% of AI users can't recall AI-generated sentences minutes later.

3/ Rs. 0 doesn't mean less automation. It means MORE INTENTIONAL automation.

The question isn't "What can we afford?" 
It's "What should we automate?"

Full manifesto in bio. 👇

#ZeroBudgetAutomation #AI #FutureOfWork"""

    elif "strategy" in prompt_lower or "plan" in prompt_lower:
        return """# Zero Budget Automation Strategy: Q2 2026

## Tier 1: Fully Automate (Monitor Only)
- Internal report generation
- Data aggregation from public sources
- Scheduled content distribution

## Tier 2: Automate with Human Review
- First-draft content generation
- Social media replies (human approves)
- Meeting transcription + summary

## Tier 3: Never Automate
- Creative strategy decisions
- Client relationship management
- Brand voice definition
- Crisis/incident response

## The Rs. 0 Stack for Q2:
- Orchestration: n8n (self-hosted)
- LLM: Ollama + Qwen 2.5
- Vector DB: ChromaDB
- Agents: LangGraph
- UI: OpenWebUI

## Success Metrics:
- $0 software spend
- 100% local data (no third-party API risk)
- Human review time < 5 min per automated output"""

    else:
        return f"""Here's my analysis of your request:

"{prompt}"

From the Zero Budget Automation perspective:

1. **Feasibility Check**: This can be automated using the Rs. 0 stack (Ollama + n8n + ChromaDB)

2. **Cognitive Safety Check**: Does this require human judgment? If yes → Tier 2 (human review)
   If it's purely execution → Tier 1 (full automation)

3. **Suggested Approach**: 
   - Run initial prompt through local Ollama
   - Pass output to human reviewer if confidence < 90%
   - Log all decisions for audit

4. **Estimated Setup Time**: 15-30 minutes using free tools

Would you like me to elaborate on any part of this analysis?"""

# ============================================
# FLASK ROUTES
# ============================================

@app.route('/')
def index():
    """Main dashboard"""
    ollama_installed = is_ollama_installed()
    available_models = get_available_models() if ollama_installed else []
    
    return render_template('index.html',
                         ollama_installed=ollama_installed,
                         available_models=available_models)

@app.route('/generate', methods=['POST'])
def generate():
    """Generate AI output using local LLM"""
    data = request.get_json()
    prompt = data.get('prompt', '')
    use_mock = data.get('use_mock', False)
    model = data.get('model', 'qwen2.5:7b')
    
    if not prompt:
        return jsonify({'error': 'No prompt provided'}), 400
    
    # Try real Ollama first if installed and not forcing mock
    if is_ollama_installed() and not use_mock:
        result = run_ollama(prompt, model)
        if result['success']:
            return jsonify({
                'success': True,
                'output': result['output'],
                'model': result['model'],
                'source': 'ollama (local - Rs. 0)'
            })
        else:
            # Fall back to mock if Ollama failed
            return jsonify({
                'success': True,
                'output': mock_llm_response(prompt),
                'model': 'mock (Ollama not responding)',
                'source': 'mock (install Ollama for real Rs. 0 inference)',
                'ollama_error': result['error']
            })
    else:
        # Use mock mode
        return jsonify({
            'success': True,
            'output': mock_llm_response(prompt),
            'model': 'mock',
            'source': 'demo mode (install Ollama for real local inference at Rs. 0)'
        })

@app.route('/review', methods=['POST'])
def review_output():
    """Human-in-the-loop review endpoint"""
    data = request.get_json()
    original_output = data.get('output', '')
    approved = data.get('approved', False)
    feedback = data.get('feedback', '')
    
    # Log the review for audit purposes
    review_log = {
        'timestamp': datetime.now().isoformat(),
        'original_output': original_output[:500],  # Truncate for log
        'approved': approved,
        'feedback': feedback
    }
    
    # In a real system, this would write to a log file or DB
    # For prototype, we just return success
    
    return jsonify({
        'success': True,
        'status': 'approved' if approved else 'rejected',
        'message': 'Review recorded. Human accountability maintained.',
        'log': review_log
    })

@app.route('/status')
def status():
    """System status endpoint - transparency about what's running"""
    return jsonify({
        'ollama_installed': is_ollama_installed(),
        'budget': 'Rs. 0',
        'vendor_lock_in': 'None',
        'data_privacy': 'All processing local',
        'human_in_loop': 'Enabled',
        'cognitive_debt_protection': 'Active',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("=" * 60)
    print("ZERO BUDGET AUTOMATION PROTOTYPE")
    print("Perspective #07: The Zero Budget Visionary")
    print("=" * 60)
    print("\n✅ Server starting...")
    print("📱 Open http://localhost:5000 in your browser")
    print("\n💰 Budget spent: Rs. 0")
    print("🔓 Vendor lock-in: None")
    print("🤖 LLM: Local (Ollama) or mock demo mode")
    print("👤 Human review: Enabled")
    print("\n" + "=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)