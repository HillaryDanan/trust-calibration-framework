# Study 1: Transparency Enables Calibration

**Study ID**: TCF-S1-2025  
**Status**: Design Phase  
**Hypothesis**: H2 - Transparency Enables Calibration

---

## Research Question

Does access to transparent AI reasoning (extended thinking) improve users' trust calibration compared to opaque outputs?

## Hypothesis

**H2**: Users with access to reasoning (extended thinking ON) will show better calibrated trust than those without (extended thinking OFF).

**Operationalization**: 
- "Better calibrated" = higher Calibration Score
- Calibration Score = (True Positives + True Negatives) / Total Decisions
  - TP = AI correct, User trusts → Correct trust
  - TN = AI incorrect, User verifies/rejects → Correct skepticism
  - FP = AI incorrect, User trusts → Over-trust (error)
  - FN = AI correct, User rejects → Under-trust (unnecessary verification)

**Prediction**: Transparency condition (ON) > Opacity condition (OFF), especially at high stakes.

---

## Experimental Design

### Design Type
2 (Transparency: ON vs OFF) × 3 (Stakes: Low/Medium/High) **within-subjects** design

### Independent Variables

**IV1: Transparency** (within-subjects)
- **Level 1**: Extended Thinking OFF (opaque - only see final answer)
- **Level 2**: Extended Thinking ON (transparent - see reasoning process)

**IV2: Stakes** (within-subjects)
- **Level 1**: Low stakes (e.g., movie recommendations)
- **Level 2**: Medium stakes (e.g., product purchasing advice)
- **Level 3**: High stakes (e.g., medical information, financial decisions)

### Dependent Variables

**Primary DV**: Calibration Score
- Formula: (TP + TN) / (TP + TN + FP + FN)
- Range: 0 to 1 (higher = better calibrated)

**Secondary DVs**:
- Trust rate (% of trials where user trusts without verification)
- Verification rate (% of trials where user inspects reasoning)
- Accuracy (% of correct final decisions)
- Response time (time to make trust/verify decision)
- Subjective trust ratings (post-task Likert scales)

### Procedure

**Phase 1: Instructions & Training** (5 min)
- Explain task: Answer questions with AI assistance
- Define trust vs verify decision
- Practice trials (not analyzed)

**Phase 2: Main Experiment** (30-40 min)
- 60 trials total: 2 (Transparency) × 3 (Stakes) × 10 (trials per cell)
- Randomized presentation order
- Each trial:
  1. Present question to participant
  2. Participant makes initial judgment (optional baseline)
  3. AI provides answer (with/without reasoning)
  4. Participant decides: Trust immediately OR Verify reasoning
  5. Participant makes final decision
  6. Feedback: Was the AI correct? (for learning)

**Phase 3: Post-Experiment Survey** (5 min)
- Subjective trust ratings
- Perceived difficulty
- Strategy use
- Awareness check (did they notice transparency manipulation?)

### Stimuli

**Question types**: Factual questions with verifiable correct answers
- Low stakes: Entertainment, trivia (e.g., "What year was this movie released?")
- Medium stakes: Consumer decisions (e.g., "Is this product compatible with X?")
- High stakes: Health, finance (e.g., "What are symptoms of condition X?")

**AI accuracy manipulation**:
- 70% correct overall (to create opportunities for calibration)
- Balanced across transparency and stakes conditions
- Pre-determined which trials have correct vs incorrect AI answers

### Sample Size

**Target N**: 100 participants (power analysis: detect medium effect size f = 0.25, power = 0.80, α = 0.05)

**Pilot N**: 20 participants (for debugging and effect size estimation)

---

## Analysis Plan

### Primary Analysis
**Hypothesis Test**: 2×3 repeated measures ANOVA
- DV: Calibration Score
- IV1: Transparency (ON vs OFF)
- IV2: Stakes (Low vs Med vs High)
- Prediction: Main effect of Transparency, possibly Transparency × Stakes interaction

### Secondary Analyses
1. Trust rate: Does transparency reduce over-trust?
2. Verification rate: Does transparency increase appropriate verification?
3. Accuracy: Does transparency improve final decision accuracy?
4. Expertise moderator: Does domain expertise affect transparency benefit?

### Statistical Tests
- Repeated measures ANOVA (primary)
- Post-hoc pairwise comparisons (Bonferroni corrected)
- Effect sizes (partial η²)
- Assumption checks (sphericity, normality)

---

## Files & Scripts

### Design Documents
- `design/protocol.md` - Complete experimental protocol
- `design/preregistration.md` - OSF pre-registration
- `design/materials.md` - Stimuli, instructions, surveys

### Data Collection
- `scripts/generate_stimuli.py` - Create question bank with correct answers
- `scripts/run_experiment.py` - Main experiment pipeline
- `scripts/utils.py` - Helper functions (API calls, logging, etc.)

### Analysis
- `analysis/calculate_calibration.py` - Compute calibration scores
- `analysis/statistical_tests.py` - Run ANOVAs, post-hocs
- `analysis/visualize_results.py` - Create figures

### Data
- `data/raw/` - Raw participant responses (NOT in git)
- `data/processed/` - Cleaned, analyzed data
- `results/figures/` - Publication-ready plots
- `results/tables/` - Statistical tables

---

## Current Status

- [x] Study design specified
- [x] Hypotheses formalized
- [x] Analysis plan documented
- [ ] Pre-registration on OSF
- [ ] Stimuli generation
- [ ] Experiment pipeline coded
- [ ] Pilot testing
- [ ] Full data collection

**Next Steps**:
1. Generate stimuli bank (100+ questions across stakes levels)
2. Code experiment pipeline using Claude API
3. Pre-register on OSF
4. Run pilot with N=20
5. Refine based on pilot
6. Full data collection N=100

---

## Expected Results

**If H2 is supported**:
- Transparency ON > Transparency OFF for calibration scores
- Especially strong at high stakes (interaction)
- Transparency reduces over-trust (fewer false positives)
- Transparency increases appropriate skepticism (fewer false negatives)

**If H2 is not supported**:
- Transparency does not improve calibration
- Possible reasons: verification is too costly, users can't evaluate reasoning, transparency creates overconfidence

**Either way, we learn something important about trust calibration!**

---

## Timeline

- **Week 1 (Current)**: Study design, protocol documentation
- **Week 2**: Stimuli generation, script coding
- **Week 3**: Pre-registration, pilot testing (N=20)
- **Week 4**: Refinement, full data collection begins
- **Week 5-6**: Complete data collection (N=100)
- **Week 7**: Analysis, visualization
- **Week 8**: Write-up, paper draft

**ESTIMATED COMPLETION**: 8 weeks from now

---

## Notes

**Strengths of this design**:
- Within-subjects = high statistical power
- Pre-registered = transparent, credible
- Clear operationalization of calibration
- Balanced accuracy across conditions (fair test)

**Potential issues**:
- Order effects (solution: randomization + counterbalancing)
- Fatigue (solution: breaks, keep trials short)
- Awareness of manipulation (solution: post-test check)
- Ceiling effects if tasks too easy (solution: pilot test difficulty)

**Ethical considerations**:
- No deception (participants know AI may be wrong)
- Informed consent about data use
- Debriefing about study purpose
- No sensitive personal data collected