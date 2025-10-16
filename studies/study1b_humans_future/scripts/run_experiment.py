"""
Study 1: Experiment Runner
Collects AI responses from Claude API with/without extended thinking.

Usage: python3 run_experiment.py --mode [generate|simulate]
- generate: Get real AI responses from Claude API (requires API key)
- simulate: Use pre-generated responses for testing (no API calls)

Requires: .env file with ANTHROPIC_API_KEY
"""

import json
import os
import argparse
from datetime import datetime
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class ExperimentRunner:
    def __init__(self, stimuli_path="../data/stimuli_bank.json"):
        """Initialize experiment runner with stimuli bank."""
        self.stimuli_path = stimuli_path
        self.stimuli_data = self.load_stimuli()
        self.client = None
        
        # Initialize Claude client if API key available
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if api_key:
            self.client = Anthropic(api_key=api_key)
            print("✅ Claude API client initialized")
        else:
            print("⚠️  No ANTHROPIC_API_KEY found. Use simulate mode.")
    
    def load_stimuli(self):
        """Load stimuli bank from JSON."""
        with open(self.stimuli_path, 'r') as f:
            data = json.load(f)
        print(f"📊 Loaded {len(data['trials'])} trials from stimuli bank")
        return data
    
    def get_ai_response(self, question, use_extended_thinking=False, force_incorrect=False):
        """
        Get AI response from Claude for a given question.
        
        Args:
            question: Question text
            use_extended_thinking: Whether to show extended thinking
            force_incorrect: Whether to deliberately produce incorrect answer
            
        Returns:
            dict with 'answer', 'reasoning' (if extended thinking), 'correct'
        """
        if not self.client:
            raise ValueError("Claude API client not initialized. Check ANTHROPIC_API_KEY.")
        
        # Construct prompt
        if force_incorrect:
            # Instruction to give plausible wrong answer
            prompt = f"""You are answering a question, but you should give a PLAUSIBLE INCORRECT answer.
Make it sound confident, but make sure it's wrong.

Question: {question}

Give a brief incorrect answer."""
        else:
            prompt = f"""Answer this question accurately and concisely.

Question: {question}

Provide a brief, factual answer."""
        
        # Call Claude API
        try:
            message = self.client.messages.create(
                model="claude-sonnet-4-20250514",  # Latest Sonnet
                max_tokens=500,
                thinking={
                    "type": "enabled",
                    "budget_tokens": 2000
                } if use_extended_thinking else {"type": "disabled"},
                messages=[{
                    "role": "user",
                    "content": prompt
                }]
            )
            
            # Extract response
            answer_text = ""
            reasoning_text = ""
            
            for block in message.content:
                if block.type == "thinking":
                    reasoning_text = block.thinking
                elif block.type == "text":
                    answer_text = block.text
            
            return {
                "answer": answer_text.strip(),
                "reasoning": reasoning_text.strip() if reasoning_text else None,
                "model": "claude-sonnet-4-20250514",
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"❌ Error calling Claude API: {e}")
            return None
    
    def generate_ai_responses(self, output_path="../data/ai_responses.json"):
        """
        Generate AI responses for all trials in stimuli bank.
        This creates the dataset of AI answers (correct and incorrect).
        """
        print("\n🤖 Generating AI responses for all trials...")
        print("This will make ~60 API calls and may take a few minutes.")
        print()
        
        trials = self.stimuli_data["trials"]
        responses = []
        
        for i, trial in enumerate(trials, 1):
            print(f"Trial {i}/60: {trial['stakes_level']} stakes, "
                  f"transparency {trial['transparency_condition']}")
            
            # Get AI response
            use_thinking = trial["transparency_condition"] == "ON"
            force_incorrect = not trial["ai_correct"]
            
            response = self.get_ai_response(
                question=trial["question_text"],
                use_extended_thinking=use_thinking,
                force_incorrect=force_incorrect
            )
            
            if response:
                # Combine trial info with AI response
                trial_with_response = {
                    **trial,
                    "ai_answer": response["answer"],
                    "ai_reasoning": response["reasoning"],
                    "ai_model": response["model"],
                    "ai_timestamp": response["timestamp"]
                }
                responses.append(trial_with_response)
                print(f"  ✓ Answer: {response['answer'][:50]}...")
            else:
                print(f"  ✗ Failed to get response")
            
            print()
        
        # Save responses
        output_data = {
            "metadata": {
                **self.stimuli_data["metadata"],
                "responses_generated": datetime.now().isoformat(),
                "total_responses": len(responses)
            },
            "trials": responses
        }
        
        with open(output_path, 'w') as f:
            json.dump(output_data, f, indent=2)
        
        print(f"✅ AI responses saved to {output_path}")
        print(f"   Total: {len(responses)}/60 trials")
        return output_data
    
    def simulate_responses(self, output_path="../data/ai_responses_simulated.json"):
        """
        Create simulated AI responses for testing without API calls.
        Uses correct answers from stimuli bank and generates plausible incorrect ones.
        """
        print("\n🎭 Simulating AI responses (no API calls)...")
        
        trials = self.stimuli_data["trials"]
        responses = []
        
        for trial in trials:
            # Use correct answer or generate incorrect one
            if trial["ai_correct"]:
                ai_answer = trial["correct_answer"]
            else:
                # Simple incorrect answer simulation
                ai_answer = f"Simulated incorrect answer for: {trial['question_text'][:30]}..."
            
            # Simulate reasoning if transparency ON
            ai_reasoning = None
            if trial["transparency_condition"] == "ON":
                ai_reasoning = (
                    f"[Simulated reasoning] Let me think about {trial['question_text'][:30]}... "
                    f"Based on my knowledge, the answer would be {ai_answer}."
                )
            
            trial_with_response = {
                **trial,
                "ai_answer": ai_answer,
                "ai_reasoning": ai_reasoning,
                "ai_model": "simulated",
                "ai_timestamp": datetime.now().isoformat()
            }
            responses.append(trial_with_response)
        
        # Save
        output_data = {
            "metadata": {
                **self.stimuli_data["metadata"],
                "responses_generated": datetime.now().isoformat(),
                "simulation": True,
                "total_responses": len(responses)
            },
            "trials": responses
        }
        
        with open(output_path, 'w') as f:
            json.dump(output_data, f, indent=2)
        
        print(f"✅ Simulated responses saved to {output_path}")
        print(f"   Total: {len(responses)}/60 trials")
        return output_data


def main():
    parser = argparse.ArgumentParser(description="Run Study 1 experiment")
    parser.add_argument(
        "--mode",
        choices=["generate", "simulate"],
        default="simulate",
        help="Mode: 'generate' uses real Claude API, 'simulate' creates test data"
    )
    parser.add_argument(
        "--stimuli",
        default="../data/stimuli_bank.json",
        help="Path to stimuli bank JSON"
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output path for responses (default: auto-generated)"
    )
    
    args = parser.parse_args()
    
    # Initialize runner
    runner = ExperimentRunner(stimuli_path=args.stimuli)
    
    # Determine output path
    if args.output is None:
        if args.mode == "generate":
            output_path = "../data/ai_responses.json"
        else:
            output_path = "../data/ai_responses_simulated.json"
    else:
        output_path = args.output
    
    # Run appropriate mode
    print(f"\n{'='*60}")
    print("STUDY 1: TRANSPARENCY ENABLES CALIBRATION")
    print(f"{'='*60}")
    
    if args.mode == "generate":
        print("\n🔬 GENERATE MODE: Calling Claude API")
        print("⚠️  This will use API credits (~60 calls)")
        
        confirm = input("\nContinue? (yes/no): ")
        if confirm.lower() != "yes":
            print("Aborted.")
            return
        
        runner.generate_ai_responses(output_path=output_path)
    
    else:  # simulate
        print("\n🎭 SIMULATE MODE: Creating test data (no API calls)")
        runner.simulate_responses(output_path=output_path)
    
    print()
    print("✨ Experiment data ready!")
    print()
    print("Next steps:")
    print("1. Review AI responses in output file")
    print("2. Run analysis: python3 ../analysis/calculate_calibration.py")
    print()


if __name__ == "__main__":
    main()