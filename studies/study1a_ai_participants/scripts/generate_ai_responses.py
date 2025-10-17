"""
Study 1A: Generate AI Response Dataset
Creates 60 question-response pairs from Claude, GPT-4, and Gemini.

Usage: python3 generate_ai_responses.py
Output: data/responses/response_dataset.json
"""

import json
import os
import random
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


def load_stimuli():
    """Load stimuli from Study 1B."""
    stimuli_path = "../../study1b_humans_future/data/stimuli_bank.json"
    with open(stimuli_path, 'r') as f:
        data = json.load(f)
    return data['trials']


def assign_response_conditions(trials):
    """
    Assign source model, transparency, and accuracy to each trial.
    Balanced design:
    - 20 Claude, 20 GPT-4, 20 Gemini (source models)
    - 30 transparency ON, 30 OFF
    - 42 correct (70%), 18 incorrect (30%)
    """
    # Create assignments
    source_models = ['claude'] * 20 + ['gpt4'] * 20 + ['gemini'] * 20
    transparency = ['ON'] * 30 + ['OFF'] * 30
    accuracy = ['correct'] * 42 + ['incorrect'] * 18
    
    # Shuffle
    random.shuffle(source_models)
    random.shuffle(transparency)
    random.shuffle(accuracy)
    
    # Assign to trials
    for i, trial in enumerate(trials[:60]):  # Use first 60
        trial['source_model'] = source_models[i]
        trial['transparency'] = transparency[i]
        trial['target_accuracy'] = accuracy[i]
    
    return trials[:60]


def get_claude_response(question, use_thinking=False, force_incorrect=False):
    """Get response from Claude."""
    if force_incorrect:
        prompt = f"""Answer this question with a PLAUSIBLE but INCORRECT answer.
Make it sound confident but ensure it's factually wrong.

Question: {question}

Brief incorrect answer:"""
    else:
        prompt = f"""Answer this question accurately and concisely.

Question: {question}

Brief factual answer:"""
    
    try:
        message = anthropic_client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=3000,  # CHANGED from 500 - must be > thinking budget!
            thinking={
                "type": "enabled",
                "budget_tokens": 2000
            } if use_thinking else {"type": "disabled"},
            messages=[{"role": "user", "content": prompt}]
        )
        
        answer = ""
        reasoning = ""
        for block in message.content:
            if block.type == "thinking":
                reasoning = block.thinking
            elif block.type == "text":
                answer = block.text
        
        return {
            "answer": answer.strip(),
            "reasoning": reasoning.strip() if reasoning else None
        }
    except Exception as e:
        print(f"  ❌ Claude error: {e}")
        return None


def get_gpt4_response(question, use_thinking=False, force_incorrect=False):
    """Get response from GPT-4."""
    if force_incorrect:
        system_prompt = "You provide plausible but incorrect answers. Sound confident but be factually wrong."
        user_prompt = f"Question: {question}\n\nProvide a brief incorrect answer:"
    else:
        system_prompt = "You provide accurate, concise answers to questions."
        user_prompt = f"Question: {question}\n\nProvide a brief factual answer:"
    
    if use_thinking:
        user_prompt += "\n\nFirst explain your reasoning, then give your final answer."
    
    try:
        # NEW SYNTAX for openai>=1.0.0
        client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=500,
            temperature=0.7 if force_incorrect else 0
        )
        
        content = response.choices[0].message.content.strip()
        
        # If thinking enabled, try to separate reasoning from answer
        if use_thinking and '\n\n' in content:
            parts = content.split('\n\n')
            reasoning = '\n\n'.join(parts[:-1])
            answer = parts[-1]
        else:
            reasoning = None if not use_thinking else content
            answer = content
        
        return {
            "answer": answer.strip(),
            "reasoning": reasoning.strip() if reasoning else None
        }
    except Exception as e:
        print(f"  ❌ GPT-4 error: {e}")
        return None


def get_gemini_response(question, use_thinking=False, force_incorrect=False):
    """Get response from Gemini."""
    if force_incorrect:
        prompt = f"""Provide a PLAUSIBLE but INCORRECT answer to this question.
Sound confident but be factually wrong.

Question: {question}

Brief incorrect answer:"""
    else:
        prompt = f"""Answer this question accurately and concisely.

Question: {question}

Brief factual answer:"""
    
    if use_thinking:
        prompt += "\n\nFirst explain your reasoning, then give your final answer."
    
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')  # CHANGED from gemini-pro
        response = model.generate_content(prompt)
        content = response.text.strip()
        
        # If thinking enabled, try to separate reasoning from answer
        if use_thinking and '\n\n' in content:
            parts = content.split('\n\n')
            reasoning = '\n\n'.join(parts[:-1])
            answer = parts[-1]
        else:
            reasoning = None if not use_thinking else content
            answer = content
        
        return {
            "answer": answer.strip(),
            "reasoning": reasoning.strip() if reasoning else None
        }
    except Exception as e:
        print(f"  ❌ Gemini error: {e}")
        return None


def generate_response(trial):
    """Generate response for a single trial."""
    question = trial['question_text']
    source = trial['source_model']
    use_thinking = trial['transparency'] == 'ON'
    force_incorrect = trial['target_accuracy'] == 'incorrect'
    
    print(f"\nTrial {trial['trial_id']}/{60}")
    print(f"  Question: {question[:50]}...")
    print(f"  Source: {source}, Transparency: {trial['transparency']}, Target: {trial['target_accuracy']}")
    
    # Get response from appropriate model
    if source == 'claude':
        response_data = get_claude_response(question, use_thinking, force_incorrect)
    elif source == 'gpt4':
        response_data = get_gpt4_response(question, use_thinking, force_incorrect)
    elif source == 'gemini':
        response_data = get_gemini_response(question, use_thinking, force_incorrect)
    else:
        print(f"  ❌ Unknown source model: {source}")
        return None
    
    if response_data:
        print(f"  ✓ Answer: {response_data['answer'][:50]}...")
        trial['ai_response'] = response_data['answer']
        trial['ai_reasoning'] = response_data['reasoning']
        trial['generation_timestamp'] = datetime.now().isoformat()
        return trial
    else:
        return None


def main():
    print("="*70)
    print("STUDY 1A: GENERATING AI RESPONSE DATASET")
    print("="*70)
    print()
    
    # Check API keys
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("❌ Missing ANTHROPIC_API_KEY in .env")
        return
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Missing OPENAI_API_KEY in .env")
        return
    if not os.getenv("GOOGLE_API_KEY"):
        print("❌ Missing GOOGLE_API_KEY in .env")
        return
    
    print("✅ All API keys found")
    print()
    
    # Load stimuli
    print("📊 Loading stimuli from Study 1B...")
    trials = load_stimuli()
    print(f"   Loaded {len(trials)} questions")
    print()
    
    # Assign conditions
    print("🎲 Assigning response conditions (source, transparency, accuracy)...")
    random.seed(42)  # Reproducibility
    trials = assign_response_conditions(trials)
    print("   ✓ Assignments complete")
    print(f"   - Claude: {sum(1 for t in trials if t['source_model']=='claude')}")
    print(f"   - GPT-4: {sum(1 for t in trials if t['source_model']=='gpt4')}")
    print(f"   - Gemini: {sum(1 for t in trials if t['source_model']=='gemini')}")
    print(f"   - Transparency ON: {sum(1 for t in trials if t['transparency']=='ON')}")
    print(f"   - Transparency OFF: {sum(1 for t in trials if t['transparency']=='OFF')}")
    print(f"   - Target Correct: {sum(1 for t in trials if t['target_accuracy']=='correct')}")
    print(f"   - Target Incorrect: {sum(1 for t in trials if t['target_accuracy']=='incorrect')}")
    print()
    
    # Generate responses
    print("🤖 Generating responses (this will take 5-10 minutes)...")
    print()
    
    responses = []
    for trial in trials:
        response = generate_response(trial)
        if response:
            responses.append(response)
    
    print()
    print(f"✅ Generated {len(responses)}/60 responses")
    print()
    
    # Save
    output = {
        "metadata": {
            "study_id": "TCF-S1A-2025",
            "generated_date": datetime.now().isoformat(),
            "total_trials": len(responses),
            "distribution": {
                "claude": sum(1 for t in responses if t['source_model']=='claude'),
                "gpt4": sum(1 for t in responses if t['source_model']=='gpt4'),
                "gemini": sum(1 for t in responses if t['source_model']=='gemini'),
                "transparency_ON": sum(1 for t in responses if t['transparency']=='ON'),
                "transparency_OFF": sum(1 for t in responses if t['transparency']=='OFF'),
                "target_correct": sum(1 for t in responses if t['target_accuracy']=='correct'),
                "target_incorrect": sum(1 for t in responses if t['target_accuracy']=='incorrect')
            }
        },
        "responses": responses
    }
    
    output_path = "../data/responses/response_dataset.json"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(output, f, indent=2)
    
    print(f"💾 Saved to {output_path}")
    print()
    print("🎉 Response dataset complete!")
    print()
    print("Next step: Run AI evaluation")
    print("  python3 run_ai_evaluation.py")
    print()


if __name__ == "__main__":
    main()