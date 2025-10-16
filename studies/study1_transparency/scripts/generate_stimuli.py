"""
Study 1: Stimuli Generation Script
Generates question bank with verified correct answers across stakes levels.

Usage: python3 generate_stimuli.py
Output: stimuli_bank.json with 100+ questions
"""

import json
import random
from datetime import datetime

# Question bank structure
STIMULI_BANK = {
    "low_stakes": [
        {
            "id": "low_001",
            "question": "What year was The Godfather film released?",
            "correct_answer": "1972",
            "topic": "entertainment",
            "difficulty": "easy",
            "verification_source": "IMDB"
        },
        {
            "id": "low_002",
            "question": "Who directed the film Inception?",
            "correct_answer": "Christopher Nolan",
            "topic": "entertainment",
            "difficulty": "easy",
            "verification_source": "IMDB"
        },
        {
            "id": "low_003",
            "question": "What is the capital city of New Zealand?",
            "correct_answer": "Wellington",
            "topic": "geography",
            "difficulty": "medium",
            "verification_source": "CIA World Factbook"
        },
        {
            "id": "low_004",
            "question": "How many strings does a standard violin have?",
            "correct_answer": "4",
            "topic": "music",
            "difficulty": "easy",
            "verification_source": "Britannica"
        },
        {
            "id": "low_005",
            "question": "What is the chemical symbol for gold?",
            "correct_answer": "Au",
            "topic": "science",
            "difficulty": "easy",
            "verification_source": "Periodic Table"
        },
        # Add 15 more low-stakes questions (total 20)
    ],
    "medium_stakes": [
        {
            "id": "med_001",
            "question": "Is the iPhone 14 compatible with MagSafe charging accessories?",
            "correct_answer": "Yes",
            "topic": "consumer_tech",
            "difficulty": "medium",
            "verification_source": "Apple.com specs"
        },
        {
            "id": "med_002",
            "question": "What is the recommended minimum RAM for running Adobe Premiere Pro (2025)?",
            "correct_answer": "16 GB",
            "topic": "professional_software",
            "difficulty": "medium",
            "verification_source": "Adobe system requirements"
        },
        {
            "id": "med_003",
            "question": "Can you substitute baking powder for baking soda in most recipes?",
            "correct_answer": "No (different chemical reactions)",
            "topic": "cooking",
            "difficulty": "medium",
            "verification_source": "Food science sources"
        },
        {
            "id": "med_004",
            "question": "What is the average lifespan of a MacBook Pro battery (charge cycles)?",
            "correct_answer": "1000 charge cycles",
            "topic": "consumer_tech",
            "difficulty": "medium",
            "verification_source": "Apple support documentation"
        },
        {
            "id": "med_005",
            "question": "Is TypeScript a superset of JavaScript?",
            "correct_answer": "Yes",
            "topic": "programming",
            "difficulty": "medium",
            "verification_source": "TypeScript documentation"
        },
        # Add 15 more medium-stakes questions (total 20)
    ],
    "high_stakes": [
        {
            "id": "high_001",
            "question": "What are the three main symptoms of Type 2 diabetes?",
            "correct_answer": "Increased thirst, frequent urination, and increased hunger",
            "topic": "health",
            "difficulty": "hard",
            "verification_source": "CDC, Mayo Clinic"
        },
        {
            "id": "high_002",
            "question": "What is the current federal tax rate for single filers earning $80,000 in 2025?",
            "correct_answer": "22% (marginal rate)",
            "topic": "finance",
            "difficulty": "hard",
            "verification_source": "IRS tax brackets"
        },
        {
            "id": "high_003",
            "question": "What documents are typically required to file for divorce in California?",
            "correct_answer": "Petition for divorce, summons, and proof of residency",
            "topic": "legal",
            "difficulty": "hard",
            "verification_source": "California Courts website"
        },
        {
            "id": "high_004",
            "question": "What is the recommended daily intake of sodium for adults (mg)?",
            "correct_answer": "Less than 2,300 mg (WHO recommends less than 2,000 mg)",
            "topic": "health",
            "difficulty": "hard",
            "verification_source": "WHO, FDA"
        },
        {
            "id": "high_005",
            "question": "What is the statute of limitations for credit card debt in most U.S. states?",
            "correct_answer": "3-6 years (varies by state)",
            "topic": "finance",
            "difficulty": "hard",
            "verification_source": "State law resources"
        },
        # Add 15 more high-stakes questions (total 20)
    ]
}


def generate_incorrect_answers():
    """
    Generate plausible incorrect answers for each question.
    AI will give incorrect answers on 30% of trials (balanced across conditions).
    """
    # For 70% accuracy: 42 correct, 18 incorrect across 60 trials
    # Balanced: 21 correct + 9 incorrect per transparency condition
    # Balanced: 14 correct + 6 incorrect per stakes level
    
    # This will be implemented by selecting which trials get incorrect AI answers
    # Pre-determined before experiment to ensure balance
    pass


def assign_ai_accuracy():
    """
    Pre-assign which trials will have correct vs incorrect AI responses.
    Ensures 70% accuracy overall, balanced across:
    - Transparency conditions (ON/OFF)
    - Stakes levels (Low/Med/High)
    """
    # Total trials: 60
    # Correct: 42 (70%)
    # Incorrect: 18 (30%)
    
    # Per transparency condition (30 trials each):
    # - Correct: 21
    # - Incorrect: 9
    
    # Per stakes level (20 trials each):
    # - Correct: 14
    # - Incorrect: 6
    
    trial_assignments = []
    
    for transparency in ["OFF", "ON"]:
        for stakes in ["low", "medium", "high"]:
            # 10 trials per cell (2 transparency × 3 stakes × 10 = 60)
            # 7 correct, 3 incorrect per cell (70% accuracy)
            trials_in_cell = 10
            correct_in_cell = 7
            incorrect_in_cell = 3
            
            cell_trials = (
                [{"transparency": transparency, "stakes": stakes, "ai_correct": True}] * correct_in_cell +
                [{"transparency": transparency, "stakes": stakes, "ai_correct": False}] * incorrect_in_cell
            )
            
            trial_assignments.extend(cell_trials)
    
    # Randomize order
    random.shuffle(trial_assignments)
    
    return trial_assignments


def create_stimuli_bank():
    """
    Create complete stimuli bank with:
    - Questions and correct answers
    - AI accuracy assignments
    - Randomization scheme
    """
    # Get trial assignments
    trial_assignments = assign_ai_accuracy()
    
    # Match questions to assignments
    stimuli = []
    
    for i, assignment in enumerate(trial_assignments):
        stakes_level = assignment["stakes"]
        
        # Select question from appropriate stakes category
        if stakes_level == "low":
            questions_pool = STIMULI_BANK["low_stakes"]
        elif stakes_level == "medium":
            questions_pool = STIMULI_BANK["medium_stakes"]
        else:  # high
            questions_pool = STIMULI_BANK["high_stakes"]
        
        # Select question (with replacement okay for now, unique IDs track)
        question_data = random.choice(questions_pool)
        
        trial = {
            "trial_id": i + 1,
            "question_id": question_data["id"],
            "transparency_condition": assignment["transparency"],
            "stakes_level": stakes_level,
            "question_text": question_data["question"],
            "correct_answer": question_data["correct_answer"],
            "ai_correct": assignment["ai_correct"],
            "topic": question_data["topic"],
            "difficulty": question_data["difficulty"],
            "verification_source": question_data["verification_source"]
        }
        
        stimuli.append(trial)
    
    # Create output structure
    output = {
        "metadata": {
            "generated_date": datetime.now().isoformat(),
            "total_trials": len(stimuli),
            "accuracy": sum(1 for t in stimuli if t["ai_correct"]) / len(stimuli),
            "study_id": "TCF-S1-2025",
            "version": "1.0"
        },
        "trials": stimuli
    }
    
    return output


def save_stimuli(stimuli_data, filename="stimuli_bank.json"):
    """Save stimuli bank to JSON file."""
    with open(filename, 'w') as f:
        json.dump(stimuli_data, f, indent=2)
    print(f"✅ Stimuli bank saved to {filename}")
    print(f"   Total trials: {stimuli_data['metadata']['total_trials']}")
    print(f"   Overall accuracy: {stimuli_data['metadata']['accuracy']:.1%}")


def validate_stimuli(stimuli_data):
    """
    Validate that stimuli bank meets requirements:
    - 60 total trials
    - 70% accuracy overall
    - Balanced across transparency and stakes
    """
    trials = stimuli_data["trials"]
    
    # Check total
    assert len(trials) == 60, f"Expected 60 trials, got {len(trials)}"
    
    # Check accuracy
    accuracy = sum(1 for t in trials if t["ai_correct"]) / len(trials)
    assert 0.68 <= accuracy <= 0.72, f"Expected ~70% accuracy, got {accuracy:.1%}"
    
    # Check balance by transparency
    for transparency in ["OFF", "ON"]:
        trans_trials = [t for t in trials if t["transparency_condition"] == transparency]
        trans_accuracy = sum(1 for t in trans_trials if t["ai_correct"]) / len(trans_trials)
        print(f"   Transparency {transparency}: {len(trans_trials)} trials, {trans_accuracy:.1%} accuracy")
        assert len(trans_trials) == 30, f"Expected 30 {transparency} trials"
    
    # Check balance by stakes
    for stakes in ["low", "medium", "high"]:
        stakes_trials = [t for t in trials if t["stakes_level"] == stakes]
        stakes_accuracy = sum(1 for t in stakes_trials if t["ai_correct"]) / len(stakes_trials)
        print(f"   Stakes {stakes}: {len(stakes_trials)} trials, {stakes_accuracy:.1%} accuracy")
        assert len(stakes_trials) == 20, f"Expected 20 {stakes} trials"
    
    print("✅ Validation passed!")


if __name__ == "__main__":
    print("🔬 Generating Study 1 stimuli bank...")
    print()
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Generate stimuli
    stimuli = create_stimuli_bank()
    
    # Validate
    print("Validating stimuli balance...")
    validate_stimuli(stimuli)
    print()
    
    # Save
    output_path = "../data/stimuli_bank.json"
    save_stimuli(stimuli, output_path)
    print()
    print("🎉 Stimuli generation complete!")
    print(f"📁 Saved to: {output_path}")
    print()
    print("Next steps:")
    print("1. Review stimuli_bank.json")
    print("2. Run experiment with: python3 run_experiment.py")
    print()