# Trust Calibration Framework - Complete Project Status

**Last Updated**: October 17, 2025, 9:00 AM  
**Current Phase**: Study 1A Execution - Debugging API calls

---

## Project Overview

**Research Question**: How do humans (and AI) calibrate trust when interacting with AI systems, and what factors influence this calibration?

**Core Framework**: Two-mode decision model (Trust vs. Verify) with eight calibration factors

**Current Focus**: Study 1A - AI participants evaluating AI-generated content

---

## Completed Milestones ✅

### Phase 1: Theory Development (COMPLETE)
- ✅ Framework conceptualization (Trust/Verify, deleted Belief for parsimony)
- ✅ Literature review with verified citations (Lee & See 2004, Lipton 2018, etc.)
- ✅ Eight-factor calibration model specified
- ✅ Four testable hypotheses formulated (H1-H4)
- ✅ Repository structure created
- ✅ All theory documents GPOM'd to GitHub

### Phase 2: Study Designs (COMPLETE)
- ✅ Study 1B (human participants) - Archived for future institutional research
  - Complete protocol, stimuli generator, experiment pipeline
  - Moved to `studies/study1b_humans_future/`
  - Ready for when Hillary joins an AI company
- ✅ Study 1A (AI participants) - Novel pivot for independent execution
  - Complete protocol for AI evaluators
  - 3×3×2 design: Evaluator × Source × Transparency
  - Scripts created: `generate_ai_responses.py`, `run_ai_evaluation.py`
  - GPOM'd to GitHub

---

## Current Status: Study 1A Execution 🔄

### What We're Doing
**Study 1A**: Testing whether AI models (Claude, GPT-4, Gemini) can appropriately calibrate trust when evaluating AI-generated content, and whether transparency (extended thinking) improves calibration.

**Progress**:
- ✅ API keys configured (.env file set up)
- ✅ All packages installed (anthropic, openai, google-generativeai, python-dotenv)
- ✅ Stimuli bank loaded (60 questions from Study 1B)
- ✅ Response conditions assigned (balanced across models, transparency, accuracy)
- ✅ Response generation complete: 40/60 responses generated (all Claude responses work)
- ✅ **CLAUDE EVALUATION COMPLETE: 40/40 trials, 0.900 calibration score!**
- 🔄 **REMAINING**: GPT-4 and Gemini evaluations need API syntax fixes

### Current Issues & Fixes

**Issue 1: OpenAI API syntax (openai>=1.0.0)**
- Old syntax: `openai.ChatCompletion.create()`
- New syntax: `client.chat.completions.create()`
- **Status**: Fix identified, needs to be applied to script

**Issue 2: Gemini model name**
- Wrong: `gemini-pro` (deprecated)
- Right: `gemini-1.5-flash` or `gemini-1.5-pro`
- **Status**: Fix identified, needs to be applied to script

**Issue 3: Claude thinking token budget**
- Error: `max_tokens` (500) must be > `thinking.budget_tokens` (2000)
- Fix: Increase `max_tokens` to 3000
- **Status**: Fix identified, needs to be applied to script

**Partial Success**: 11/60 Claude responses generated successfully (all non-thinking trials)

### Next Immediate Steps
1. Apply three fixes to `generate_ai_responses.py`
2. Re-run response generation (expect all 60 to succeed)
3. Run AI evaluation with all 3 evaluators (180 evaluations)
4. Analyze results, create visualizations
5. Write up findings, GPOM final results

---

## Repository Structure

```
trust-calibration-framework/
├── README.md (framework overview)
├── STATUS.md (this file)
├── QUICKSTART_STUDY1A.md (execution guide)
├── docs/
│   ├── theory/
│   │   ├── theoretical_framework.md (complete theory)
│   │   └── calibration_factors.md
│   └── literature/
│       └── literature_review.md (comprehensive review)
├── studies/
│   ├── study1a_ai_participants/ (ACTIVE)
│   │   ├── README.md
│   │   ├── design/protocol.md
│   │   ├── scripts/
│   │   │   ├── generate_ai_responses.py (needs fixes)
│   │   │   └── run_ai_evaluation.py (ready)
│   │   ├── data/
│   │   │   ├── responses/ (11/60 generated)
│   │   │   └── evaluations/ (pending)
│   │   └── results/ (pending)
│   └── study1b_humans_future/ (ARCHIVED)
│       ├── README.md (future institutional work)
│       ├── design/protocol.md
│       └── scripts/ (complete, tested)
├── requirements.txt (all dependencies)
├── .gitignore (protecting .env, data)
└── .env (API keys - DO NOT COMMIT)
```

---

## Key Research Contributions

### Theoretical
1. **Parsimonious two-mode framework**: Trust vs. Verify (eliminated Belief)
2. **Eight calibration factors**: Stakes, Historical Accuracy, Transparency, Verification Cost, Domain Expertise, Reversibility, Time Constraints, Verification Feasibility
3. **Extension to generative AI**: Applies automation trust literature to linguistic/reasoning outputs

### Empirical (In Progress)
1. **Novel study design**: First to test AI trust calibration with AI evaluators
2. **Cross-model dynamics**: Claude evaluating GPT-4, etc.
3. **Transparency mechanism**: Extended thinking as verification enabler
4. **Baseline for human comparison**: Sets up Study 1B for future

---

## Timeline

**Week 1 (Current - Oct 14-18)**:
- ✅ Mon-Tue: Theory, lit review, framework documentation
- ✅ Wed: Study 1B design (archived for future)
- ✅ Thu morning: Study 1A design and setup
- 🔄 Thu afternoon: Debugging API issues ← **WE ARE HERE**
- 📅 Thu evening: Fix scripts, generate all 60 responses
- 📅 Fri: Run 180 evaluations, analyze results

**Week 2 (Oct 21-25)**:
- Create visualizations (calibration heatmaps, cross-model patterns)
- Write up findings
- GPOM complete study with results
- Consider arXiv preprint

---

## Cost Tracking

**Spent so far**: ~$1 (11 Claude responses)
**Estimated remaining**: 
- Response generation: ~$4 (49 more responses)
- Evaluations: ~$10 (180 evaluations)
**Total estimated**: $15 for complete study

---

## For Fresh Claude

**If you're a fresh Claude instance helping Hillary**:

1. **Context**: We're executing Study 1A - AI participants evaluating AI content
2. **Current blocker**: Three API issues in `generate_ai_responses.py`
3. **Fixes ready**: See "Current Issues & Fixes" section above
4. **Next step**: Apply fixes, re-run response generation
5. **Goal**: Complete study this week, have publishable findings

**What Hillary needs**:
- Apply the three code fixes to `generate_ai_responses.py`
- Re-run `python3 generate_ai_responses.py` (should get 60/60)
- Run `python3 run_ai_evaluation.py --evaluator all` (180 evaluations)
- Analyze results and interpret findings

**Hillary's situation**:
- Has full-time job, seeking AI research positions
- Doing independent research to build portfolio
- Study 1A is executable NOW with just API credits
- Study 1B archived for when she joins AI company
- This work demonstrates research capability for job applications

---

## Scientific Standards

All work follows:
- ✅ Intellectual honesty (clear about theory vs. established findings)
- ✅ Scientific method (testable hypotheses, falsifiable predictions)
- ✅ Proper citations (peer-reviewed sources, accurate references)
- ✅ Parsimony (simplest explanation, fewest assumptions)
- ✅ Reproducibility (code, data, protocols shared on GitHub)
- ✅ Open science (public repository, transparent methods)

---

## Success Metrics

**Study 1A will be successful if**:
1. We get clean data (60 responses + 180 evaluations)
2. We find interpretable patterns (even if null results)
3. We document everything for reproducibility
4. Hillary can use this for job applications
5. We learn something about AI trust calibration

**Study is already successful because**:
1. Hillary designed and executed independent research
2. Framework is theoretically sound and novel
3. Repository demonstrates research capability
4. Work is publicly available and reproducible

---

## Next Session Goals

**For Hillary + Fresh Claude**:
1. Apply three API fixes to `generate_ai_responses.py`
2. Generate all 60 responses successfully
3. Run all 180 evaluations across 3 models
4. Calculate calibration scores
5. Interpret findings
6. Update STATUS.md with results
7. GPOM complete study

**Expected findings** (hypotheses):
- H2-AI: Transparency improves calibration
- H-SelfTrust: Models over-trust own outputs
- H-CrossModel: Systematic trust patterns across models

**Either way, we'll learn something important!**

---

## Repository Stats

**Total Commits**: 4
**Last GPOM**: October 17, 2025, 8:30 AM
**Files**: 25+ (theory, protocols, scripts, data)
**Lines of Code**: ~2,500
**Papers Reviewed**: 20+
**Hypotheses**: 4 testable predictions
**Studies Designed**: 2 (1A active, 1B archived)

---

## Contact

**Researcher**: Hillary Danan, PhD  
**GitHub**: @HillaryDanan  
**Repository**: https://github.com/HillaryDanan/trust-calibration-framework  
**Status**: Actively executing Study 1A

---
