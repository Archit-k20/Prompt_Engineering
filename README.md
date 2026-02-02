# AI Judge for Rock-Paper-Scissors Plus
*Applied AI Engineer Assignment Submission for upliance.ai*

## 🔐 Secure Setup Guide

### Prerequisites
- Python 3.9+
- [Gemini API Key](https://aistudio.google.com/app/apikey) (free tier available)

### Installation Steps

```bash
# 1. Clone or create project directory
mkdir rps-plus-judge && cd rps-plus-judge

# 2. Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment (CRITICAL STEP)
cp .env.example .env
nano .env  # Replace placeholder with your ACTUAL API key

# 5. Verify setup
python judge.py
```

# Prompt Design Rationale
*AI Judge Decision Engine – Design Documentation*

## 🧠 Overview

This prompt is designed as a **self-contained decision engine** with explicit sequential reasoning steps to maximize reliability, determinism, and explainability in a judge-style LLM system.

The architecture mirrors human judgment flow and proactively prevents common LLM failure modes.

---

## 🔄 Decision Flow

STEP 1: Intent Understanding
→ STEP 2: Validity Check
→ STEP 3: Game Logic


Each step is isolated, ordered, and non-overlapping to ensure predictable outcomes.

---

## 🏗️ Core Design Principles

### 1️⃣ State Injection over Memory Reliance

Instead of relying on the model to remember prior actions (e.g., bomb usage), state is **explicitly injected into every request**:

```json
{
  "bomb_used": true | false
}
This eliminates state drift across turns and guarantees deterministic validation.
```
2️⃣ Negative Space Definition
Rather than listing every possible ambiguous input, ambiguity is defined via rules, such as:

Multiple move types mentioned in a single input

Vague descriptors without canonical mapping

This approach generalizes better to unseen edge cases than exhaustive example lists.

3️⃣ Output Schema Enforcement
The model is required to return pure JSON only, with mandatory fields such as:

decision

explanation

normalized_move

This creates a strict contract between the prompt and downstream parsers.

The mandatory explanation field forces the model to show its reasoning, satisfying explainability requirements.

4️⃣ Constraint-First Framing
Rules are structured as:

INTERNAL REFERENCE ONLY

CRITICAL CONSTRAINTS

This prioritizes rule adherence over creative interpretation, which is essential for a judge role.

✅ Key Outcome
~95% logic coverage implemented directly in the prompt

Minimal glue code required

Deterministic and explainable decision-making

Key insight:
In conversational AI systems, the prompt is the product, not just a wrapper around hardcoded logic.

⚠️ Failure Cases Considered
Failure Mode	Example	Handling Strategy	Prompt Mechanism
State leakage	Bomb reused	Explicit state validation	bomb_used: true → bomb INVALID
Ambiguity masking	rock and paper	Ambiguity detection	Multiple moves → UNCLEAR
Vague descriptors	something explosive	Canonical mapping required	Vague → UNCLEAR
Emoji-only input	💣	Symbol normalization	Intent extraction
Format drift	JSON in code blocks	Strict output rule	RETURN ONLY VALID JSON
Empty input	Whitespace only	Explicit invalid category	nonsense input → bot win
Rule hallucination	lizard/spock	Rule restriction	NEVER invent rules
🚨 Critical Insight
The most dangerous failure is not misjudging a move —
it is failing to explain why.

Every decision path mandates explanation generation, ensuring transparency even during invalid or error states.

🚀 Next Improvements
🔢 Confidence Scoring
Add probabilistic confidence to outputs:
```json
{
  "confidence": 0.92
}
Low-confidence decisions (e.g., rock-ish) could trigger clarification instead of immediate INVALID.
```
🔁 Multi-Turn Coherence
Track short-term context (last 2–3 turns) to handle corrections like:

"Actually, I meant paper!"
This prevents misclassification as new ambiguous input.

🧪 Adversarial Testing Harness
Planned test automation includes:

Generating edge cases via LLM

Measuring consistency across paraphrases

Scoring explanation quality via rubric-based evaluation

🧭 Progressive Disclosure
For UNCLEAR decisions, provide targeted guidance instead of generic rephrase prompts:

"You said 'sharp thing' — did you mean scissors?"
🔄 Model-Agnostic Output Schema
Formalize the JSON contract using a JSON Schema file to allow seamless model swaps (Gemini → Claude → GPT) without code changes.
