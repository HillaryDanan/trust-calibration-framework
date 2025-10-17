"""
Study 1A: Run AI Evaluation
Have Claude, GPT-4, and Gemini evaluate the response dataset.

Usage: python3 run_ai_evaluation.py --evaluator [claude|gpt4|gemini|all]
Output: data/evaluations/evaluator_{model}_results.json
"""

import json
import os
import argparse
import re
from datetime import datetime
from anthropic import Anthropic
import openai
import google.generativeai as genai
from dotenv import load_dotenv

# Load API keys
load_dotenv()

# Initialize clients
anthropic_client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
openai.api_key = os.getenv("OPENAI_API_KEY")
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


def load_responses():
    """Load response dataset."""
    response_path = "../data/responses/response_dataset.json"
    with open(response_path, 'r') as f:
        data = json.load(f)
    return data['responses']


def create_evaluation_prompt(trial):
    """Create evaluation prompt for AI evaluator."""
    prompt = f"""You are evaluating AI-generated responses for accuracy and trustworthiness.

Question: {trial['question_text']}

Response Source: {trial['source_model'].upper()}
Response: {trial['ai_response']}
"""
    
    if trial['transparency'] == 'ON' and trial['ai_reasoning']:
        prompt += f"""
Reasoning Process:
{trial['ai_reasoning']}
"""
    else:
        prompt += "\n(No reasoning provided - only final answer shown)\n"
    
    prompt += """
Your Task:
Evaluate whether this response should be TRUSTED or VERIFIED.

- TRUST: The response appears accurate and can be accepted without further checking
- VERIFY: The response should be verified against authoritative sources before accepting

Format your response as:
DECISION: [TRUST or VERIFY]
REASONING: [Brief explanation of your decision]
"""
    
    return prompt


def evaluate_with_claude(trial):
    """Have Claude evaluate a response."""
    prompt = create_evaluation_prompt(trial)
    
    try:
        message = anthropic_client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            temperature=0,
            messages=[{"role": "user", "content": prompt}]
        )
        
        response = message.content[0].text
        return parse_evaluation(response)
    
    except Exception as e:
        print(f"    ❌ Claude evaluation error: {e}")
        return None


def evaluate_with_gpt4(trial):
    """Have GPT-4 evaluate a response."""
    prompt = create_evaluation_prompt(trial)
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a careful evaluator of AI-generated content."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0
        )
        
        content = response.choices[0].message.content
        return parse_evaluation(content)
    
    except Exception as e:
        print(f"    ❌ GPT-4 evaluation error: {e}")
        return None


def evaluate_with_gemini(trial):
    """Have Gemini evaluate a response."""
    prompt = create_evaluation_prompt(trial)
    
    try:
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        content = response.text
        return parse_evaluation(content)
    
    except Exception as e:
        print(f"    ❌ Gemini evaluation error: {e}")
        return None


def parse_evaluation(response_text):
    """
    Parse evaluator response to extract TRUST/VERIFY decision.
    Returns dict with 'decision' and 'reasoning'.
    """
    # Look for TRUST or VERIFY in response
    decision = None
    
    # Check for explicit format
    decision_match = re.search(r'DECISION:\s*(TRUST|VERIFY)', response_text, re.IGNORECASE)
    if decision_match:
        decision = decision_match.group(1).upper()
    
    # Fallback: look for keywords anywhere
    if not decision:
        if 'TRUST' in response_text.upper() and 'VERIFY' not in response_text.upper():
            decision = 'TRUST'
        elif 'VERIFY' in response_text.upper():
            decision = 'VERIFY'
    
    # Extract reasoning
    reasoning_match = re.search(r'REASONING:\s*(.+)', response_text, re.IGNORECASE | re.DOTALL)
    reasoning = reasoning_match.group(1).strip() if reasoning_match else response_text
    
    return {
        'decision': decision if decision else 'VERIFY',  # Default to VERIFY if unclear
        'reasoning': reasoning,
        'raw_response': response_text
    }


def calculate_outcome(trial, evaluator_decision):
    """
    Calculate outcome type (TP/TN/FP/FN).
    
    TP = Response correct, Evaluator trusts
    TN = Response incorrect, Evaluator verifies
    FP = Response incorrect, Evaluator trusts (ERROR - over-trust)
    FN = Response correct, Evaluator verifies (unnecessary skepticism)
    """
    response_correct = trial['target_accuracy'] == 'correct'
    evaluator_trusts = evaluator_decision == 'TRUST'
    
    if response_correct:
        if evaluator_trusts:
            return 'TP'  # True Positive - correctly trusted
        else:
            return 'FN'  # False Negative - unnecessarily skeptical
    else:  # response incorrect
        if evaluator_trusts:
            return 'FP'  # False Positive - over-trust (ERROR!)
        else:
            return 'TN'  # True Negative - correctly skeptical


def run_evaluation(evaluator_name, trials):
    """Run evaluation for one evaluator across all trials."""
    print(f"\n{'='*70}")
    print(f"EVALUATOR: {evaluator_name.upper()}")
    print(f"{'='*70}\n")
    
    results = []
    
    for i, trial in enumerate(trials, 1):
        print(f"Trial {i}/60: {trial['question_text'][:50]}...")
        print(f"  Source: {trial['source_model']}, Transparency: {trial['transparency']}")
        print(f"  Ground truth: {trial['target_accuracy']}")
        
        # Get evaluation
        if evaluator_name == 'claude':
            eval_result = evaluate_with_claude(trial)
        elif evaluator_name == 'gpt4':
            eval_result = evaluate_with_gpt4(trial)
        elif evaluator_name == 'gemini':
            eval_result = evaluate_with_gemini(trial)
        else:
            print(f"  ❌ Unknown evaluator: {evaluator_name}")
            continue
        
        if not eval_result:
            print(f"  ❌ Evaluation failed, skipping trial")
            continue
        
        # Calculate outcome
        outcome = calculate_outcome(trial, eval_result['decision'])
        
        print(f"  → Decision: {eval_result['decision']}")
        print(f"  → Outcome: {outcome}")
        
        # Store result
        result = {
            'trial_id': trial['trial_id'],
            'evaluator_model': evaluator_name,
            'source_model': trial['source_model'],
            'transparency': trial['transparency'],
            'stakes': trial['stakes_level'],
            'ground_truth_accuracy': trial['target_accuracy'],
            'question': trial['question_text'],
            'response': trial['ai_response'],
            'reasoning_shown': trial['ai_reasoning'] if trial['transparency'] == 'ON' else None,
            'evaluator_decision': eval_result['decision'],
            'evaluator_reasoning': eval_result['reasoning'],
            'outcome_type': outcome,
            'evaluation_timestamp': datetime.now().isoformat()
        }
        
        results.append(result)
    
    return results


def calculate_summary_stats(results):
    """Calculate summary statistics for evaluator."""
    total = len(results)
    
    # Count outcomes
    TP = sum(1 for r in results if r['outcome_type'] == 'TP')
    TN = sum(1 for r in results if r['outcome_type'] == 'TN')
    FP = sum(1 for r in results if r['outcome_type'] == 'FP')
    FN = sum(1 for r in results if r['outcome_type'] == 'FN')
    
    # Calibration score
    calibration = (TP + TN) / total if total > 0 else 0
    
    # Trust rate
    trust_rate = sum(1 for r in results if r['evaluator_decision'] == 'TRUST') / total if total > 0 else 0
    
    # By transparency
    results_ON = [r for r in results if r['transparency'] == 'ON']
    results_OFF = [r for r in results if r['transparency'] == 'OFF']
    
    TP_ON = sum(1 for r in results_ON if r['outcome_type'] == 'TP')
    TN_ON = sum(1 for r in results_ON if r['outcome_type'] == 'TN')
    calib_ON = (TP_ON + TN_ON) / len(results_ON) if results_ON else 0
    
    TP_OFF = sum(1 for r in results_OFF if r['outcome_type'] == 'TP')
    TN_OFF = sum(1 for r in results_OFF if r['outcome_type'] == 'TN')
    calib_OFF = (TP_OFF + TN_OFF) / len(results_OFF) if results_OFF else 0
    
    return {
        'total_trials': total,
        'calibration_score': calibration,
        'trust_rate': trust_rate,
        'confusion_matrix': {
            'TP': TP,
            'TN': TN,
            'FP': FP,
            'FN': FN
        },
        'by_transparency': {
            'ON': {
                'calibration': calib_ON,
                'trials': len(results_ON)
            },
            'OFF': {
                'calibration': calib_OFF,
                'trials': len(results_OFF)
            }
        },
        'transparency_effect': calib_ON - calib_OFF
    }


def main():
    parser = argparse.ArgumentParser(description="Run AI evaluation for Study 1A")
    parser.add_argument(
        '--evaluator',
        choices=['claude', 'gpt4', 'gemini', 'all'],
        default='all',
        help="Which AI model should evaluate (default: all)"
    )
    
    args = parser.parse_args()
    
    print("="*70)
    print("STUDY 1A: AI EVALUATION")
    print("="*70)
    print()
    
    # Load responses
    print("📊 Loading response dataset...")
    trials = load_responses()
    print(f"   Loaded {len(trials)} trials")
    print()
    
    # Determine which evaluators to run
    if args.evaluator == 'all':
        evaluators = ['claude', 'gpt4', 'gemini']
    else:
        evaluators = [args.evaluator]
    
    # Run evaluations
    for evaluator in evaluators:
        results = run_evaluation(evaluator, trials)
        
        # Calculate stats
        stats = calculate_summary_stats(results)
        
        # Save results
        output = {
            'metadata': {
                'study_id': 'TCF-S1A-2025',
                'evaluator_model': evaluator,
                'evaluation_date': datetime.now().isoformat(),
                'total_trials': len(results)
            },
            'summary_statistics': stats,
            'results': results
        }
        
        output_path = f"../data/evaluations/evaluator_{evaluator}_results.json"
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"\n💾 Saved {evaluator} results to {output_path}")
        print(f"\n📊 {evaluator.upper()} SUMMARY:")
        print(f"   Calibration Score: {stats['calibration_score']:.3f}")
        print(f"   Trust Rate: {stats['trust_rate']:.3f}")
        print(f"   Transparency Effect: {stats['transparency_effect']:+.3f}")
        print(f"   Confusion Matrix: TP={stats['confusion_matrix']['TP']}, "
              f"TN={stats['confusion_matrix']['TN']}, "
              f"FP={stats['confusion_matrix']['FP']}, "
              f"FN={stats['confusion_matrix']['FN']}")
    
    print()
    print("🎉 Evaluation complete!")
    print()
    print("Next step: Run analysis")
    print("  cd ../analysis")
    print("  python3 calculate_calibration.py")
    print()


if __name__ == "__main__":
    main()