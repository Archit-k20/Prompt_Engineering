"""
Validation suite for AI Judge
Run with: python -m pytest test_judge.py -v
"""
import os
import json
from dotenv import load_dotenv
from judge import RockPaperScissorsJudge

# Load environment for tests
load_dotenv()

def test_environment_loaded():
    """Verify API key is configured"""
    assert os.getenv("GOOGLE_API_KEY") not in [None, "", "your_actual_gemini_api_key_here"]

def test_judge_initialization():
    """Verify judge starts in clean state"""
    judge = RockPaperScissorsJudge()
    state = judge.get_game_state()
    assert state["current_round"] == 0
    assert state["bomb_available"] is True

def test_valid_moves():
    """Test standard move validation"""
    judge = RockPaperScissorsJudge()
    
    # Rock beats scissors
    result = judge.evaluate_move("rock")
    assert result["decision"] == "VALID"
    assert result["normalized_move"] == "rock"
    assert result["bot_move"] == "paper"  # Bot plays winning move
    assert result["round_winner"] == "bot"

def test_bomb_restriction():
    """Test bomb can only be used once"""
    judge = RockPaperScissorsJudge()
    
    # First bomb: valid
    result1 = judge.evaluate_move("bomb")
    assert result1["decision"] == "VALID"
    assert result1["normalized_move"] == "bomb"
    
    # Second bomb: invalid
    result2 = judge.evaluate_move("bomb")
    assert result2["decision"] == "INVALID"
    assert "bomb has already been used" in result2["explanation"].lower()

def test_ambiguous_input():
    """Test unclear move detection"""
    judge = RockPaperScissorsJudge()
    
    result = judge.evaluate_move("maybe rock or paper?")
    assert result["decision"] == "UNCLEAR"
    assert result["round_winner"] == "bot"  # Unclear moves lose by default

def test_json_output_structure():
    """Verify output schema compliance"""
    judge = RockPaperScissorsJudge()
    result = judge.evaluate_move("scissors")
    
    # Required fields per assignment spec
    required = ["decision", "explanation", "normalized_move", "bot_move", 
                "round_winner", "state_update", "next_action"]
    
    for field in required:
        assert field in result, f"Missing required field: {field}"
    
    # State update structure
    assert "bomb_used" in result["state_update"]
    assert "round_number" in result["state_update"]