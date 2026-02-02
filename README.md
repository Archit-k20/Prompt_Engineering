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
Prompt Design Rationale

This prompt is structured as a self-contained decision engine with explicit, sequential reasoning steps to maximize reliability and determinism.

Decision Flow
STEP 1: Intent Understanding
→ STEP 2: Validity Check
→ STEP 3: Game Logic


This architecture mirrors human judgment flow and mitigates common LLM failure modes.

Core Design Principles
1. State Injection over Memory Reliance

Instead of trusting the model to implicitly remember prior actions (e.g., bomb usage), state is explicitly injected into every request:

"bomb_used": true | false


This eliminates state drift across turns and ensures deterministic validation.

2. Negative Space Definition

Rather than enumerating every ambiguous input, ambiguity is defined by rules, such as:

Multiple move types mentioned

Vague descriptors without canonical mapping

This approach generalizes better to unseen edge cases than exhaustive examples.

3. Output Schema Enforcement

The model is required to return pure JSON with mandatory fields:

decision

explanation

normalized_move

(others as required)

This creates a strict contract between the prompt and downstream parsers.
The mandatory explanation field forces the model to show its reasoning, satisfying explainability requirements.

4. Constraint-First Framing

Rules are presented as:

INTERNAL REFERENCE ONLY

CRITICAL CONSTRAINTS

This prioritizes rule adherence over creative interpretation—essential for a judge-style role.

Key Outcome

This design achieves ~95% logic coverage directly in the prompt, requiring minimal glue code.
It demonstrates a core principle of conversational AI systems:

The prompt is the product, not just a wrapper around hardcoded rules.

Failure Cases Considered
Failure Mode	Example	Handling Strategy	Prompt Mechanism
State leakage	Bomb reused after first use	Explicit state validation	bomb_used: true → bomb attempts INVALID
Ambiguity masking	"rock and paper"	Ambiguity detection	Multiple move types → UNCLEAR
Vague descriptors	"something explosive"	Canonical mapping required	Vague descriptors → UNCLEAR
Emoji-only input	💣	Symbol normalization	Intent extraction + move normalization
Format drift	JSON wrapped in code blocks	Strict output rules	RETURN ONLY VALID JSON
Empty input	Whitespace-only	Explicit invalid category	nonsense input → bot win
Rule hallucination	Invented lizard/spock	Rule restriction	NEVER invent rules beyond specified
Critical Insight

The most dangerous failure is not misjudging a move—it is failing to explain the judgment.

Every decision path mandates explanation generation, ensuring transparency even when errors occur.

Next Improvements
1. Confidence Scoring

Add probabilistic confidence to decisions:

"confidence": 0.92


Low-confidence cases (e.g., "rock-ish") could trigger clarification requests instead of immediate INVALID rulings.

2. Multi-Turn Coherence

Track short-term context (last 2–3 turns) to handle corrections like:

“Actually, I meant paper!”

This avoids misclassifying corrections as new ambiguous inputs.

3. Adversarial Testing Harness

Automate robustness testing by:

Generating edge cases via LLM (e.g., “Generate 50 ambiguous RPS inputs”)

Measuring decision consistency across paraphrases

Scoring explanation quality using a rubric

4. Progressive Disclosure

For UNCLEAR decisions, provide targeted guidance:

“You said ‘sharp thing’ — did you mean scissors?”

This improves UX over generic rephrase prompts.

5. Model-Agnostic Output Schema

Formalize the JSON contract using a JSON Schema file, enabling seamless model swaps (Gemini → Claude → GPT) without code changes.

Final Takeaway

This implementation demonstrates that production-grade conversational agents demand the same rigor as traditional software systems—where instruction clarity directly determines system reliability.
