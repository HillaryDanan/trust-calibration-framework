#!/bin/bash
# Study 1 Complete Setup and Execution
# Run this after copying all artifacts

echo "🔬 TRUST CALIBRATION FRAMEWORK - STUDY 1 SETUP"
echo "=============================================="
echo ""

# Navigate to repo
cd /Users/hillarylevinson/Desktop/trust-calibration-framework

# Activate venv
echo "📦 Activating virtual environment..."
source venv/bin/activate
echo ""

# Update STATUS.md
echo "📝 Updating STATUS.md..."
git add STATUS.md
echo ""

# Commit new study files
echo "💾 Committing Study 1 files..."
git add studies/
git commit -m "Add Study 1: Transparency manipulation - complete protocol and scripts"
echo ""

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "⚠️  Creating .env file..."
    touch .env
    echo "ANTHROPIC_API_KEY=your_key_here" >> .env
    echo "OPENAI_API_KEY=your_key_here" >> .env
    echo "GOOGLE_API_KEY=your_key_here" >> .env
    echo "✅ .env created - ADD YOUR API KEYS IN VS CODE!"
    echo ""
fi

echo "🎯 STUDY 1 READY!"
echo ""
echo "QUICK START GUIDE:"
echo "=================="
echo ""
echo "1. Add API keys to .env file (do it yourself!)"
echo ""
echo "2. Generate stimuli:"
echo "   cd studies/study1_transparency/scripts"
echo "   python3 generate_stimuli.py"
echo ""
echo "3. Test with simulated data (no API calls):"
echo "   python3 run_experiment.py --mode simulate"
echo ""
echo "4. Generate real AI responses (uses API):"
echo "   python3 run_experiment.py --mode generate"
echo ""
echo "5. Run analysis (coming next!):"
echo "   cd ../analysis"
echo "   python3 calculate_calibration.py"
echo ""
echo "6. GPOM when ready:"
echo "   git add ."
echo "   git commit -m \"Study 1 data collected\""
echo "   git push origin main"
echo ""