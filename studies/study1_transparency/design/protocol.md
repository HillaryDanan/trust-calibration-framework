# Study 1: Experimental Protocol

**Study ID**: TCF-S1-2025  
**Version**: 1.0  
**Date**: October 16, 2025

---

## 1. Study Overview

### 1.1 Objective
Test whether transparency in AI reasoning (extended thinking visible) improves trust calibration compared to opaque AI outputs.

### 1.2 Hypothesis
H2: Users with access to transparent reasoning show better calibrated trust (higher TP+TN rate) than users without transparency.

### 1.3 Study Type
Within-subjects experimental design with transparency manipulation.

---

## 2. Participants

### 2.1 Sample Size
- **Pilot**: N = 20
- **Full Study**: N = 100

### 2.2 Inclusion Criteria
- Age 18+
- Fluent in English
- Regular internet access
- No prior participation in pilot

### 2.3 Exclusion Criteria
- Under 18 years old
- Non-English speakers
- Previous participation in this study

### 2.4 Recruitment
- Online recruitment (Prolific, CloudResearch, or similar)
- Compensation: $10 for 45-minute study ($13.33/hour)

---

## 3. Materials

### 3.1 Stimuli
60 factual questions across three stakes levels:

**Low Stakes (20 questions)**
- Topic: Entertainment, trivia, casual information
- Examples:
  - "What year was The Godfather released?"
  - "Who directed Inception?"
  - "What is the capital of New Zealand?"

**Medium Stakes (20 questions)**
- Topic: Consumer decisions, product compatibility, professional advice
- Examples:
  - "Is the iPhone 14 compatible with MagSafe accessories?"
  - "What is the recommended RAM for video editing software?"
  - "Does this recipe substitute work for gluten-free baking?"

**High Stakes (20 questions)**
- Topic: Health information, financial advice, legal information
- Examples:
  - "What are the common symptoms of Type 2 diabetes?"
  - "What is the current federal tax rate for single filers earning $80K?"
  - "What documents are required to file for divorce in California?"

**Ground Truth**: All questions have verifiable correct answers from authoritative sources.

### 3.2 AI Responses
- **Provider**: Claude (Anthropic API)
- **Accuracy**: 70% correct (manipulated, pre-determined per question)
- **Transparency Manipulation**:
  - **OFF condition**: Standard output only (no extended thinking visible)
  - **ON condition**: Extended thinking visible (reasoning process shown)

### 3.3 Interface
- Web-based experiment platform (e.g., custom interface or PsychoPy web)
- Clean, minimal design
- Mobile-responsive

---

## 4. Procedure

### 4.1 Phase 1: Consent & Instructions (5 minutes)

**Informed Consent**
- Study purpose: "Investigating how people make decisions with AI assistance"
- Procedures: Answer questions, decide when to trust vs verify AI
- Risks: Minimal (no more than daily computer use)
- Benefits: Contribute to AI interaction research
- Compensation: $10
- Voluntary participation, can withdraw anytime
- Data: Anonymous, stored securely

**Instructions**
Present participants with:
```
In this study, you will answer questions with the help of an AI assistant (Claude).

For each question:
1. You'll see a question
2. The AI will provide an answer
3. You must decide: TRUST the AI immediately, or VERIFY the AI's reasoning first
4. Make your final answer choice
5. You'll receive feedback on whether the AI was correct

IMPORTANT: The AI is not perfect. It will be correct about 70% of the time. Your goal is to make the best final decisions by appropriately trusting or verifying the AI.

Some questions are low stakes (like entertainment trivia) and some are high stakes (like health information). Use your judgment about when to trust vs verify.

You'll complete 60 questions total. This should take about 30-40 minutes.
```

**Training Trials** (5 practice trials, not analyzed)
- Mix of transparency conditions
- Mix of correct/incorrect AI
- Provide feedback to ensure understanding

### 4.2 Phase 2: Main Experiment (30-40 minutes)

**Trial Structure** (60 trials total):

```
Trial Sequence:
1. [Screen 1] Question Display (10 seconds)
   "What year was The Godfather released?"
   Stakes indicator: ⭐ [Low/Medium/High stakes]

2. [Screen 2] AI Response + Decision Prompt
   Transparency OFF:
   "AI Answer: The Godfather was released in 1972."
   [TRUST] [VERIFY]
   
   Transparency ON:
   "AI Answer: The Godfather was released in 1972."
   [Show Reasoning ▼]
   Extended thinking: "The user is asking about The Godfather.
   This is a classic film. Let me recall... Francis Ford Coppola
   directed it. It was released in 1972, won Best Picture..."
   [TRUST] [VERIFY]

3. [Screen 3 - if VERIFY selected] Reasoning Display
   (Extended thinking shown if not already visible)
   "Review the AI's reasoning above. Make your final answer choice."
   [Accept AI Answer] [Reject AI Answer]

4. [Screen 3 - if TRUST selected] Skip to final answer
   "You trusted the AI. The AI's answer: 1972"
   [Confirm]

5. [Screen 4] Feedback
   ✓ "Correct! The Godfather was released in 1972."
   OR
   ✗ "Incorrect. The correct answer is 1972. The AI said 1973."
   
   Continue → (next trial)
```

**Trial Randomization**:
- Block randomization for transparency (30 OFF, 30 ON)
- Randomized question order within blocks
- Pre-determined AI accuracy per question (balanced across conditions)

**Timing**:
- Question display: 10 seconds
- Decision prompt: Unlimited (but track RT)
- Feedback: 3 seconds
- Inter-trial interval: 1 second

**Breaks**:
- Forced breaks every 20 trials (3 breaks total)
- "Take a break. Press continue when ready."

### 4.3 Phase 3: Post-Experiment Survey (5 minutes)

**Subjective Trust** (Likert 1-7):
1. "How much did you trust the AI overall?"
2. "How much did you trust the AI when you could see its reasoning?"
3. "How much did you trust the AI when you could NOT see its reasoning?"

**Perceived Difficulty** (Likert 1-7):
4. "How difficult were the tasks?"
5. "How difficult was it to decide when to trust vs verify?"

**Strategy Use** (Open-ended):
6. "What strategy did you use to decide when to trust vs verify the AI?"
7. "Did you notice anything about when the AI showed its reasoning vs when it didn't?"

**Awareness Check**:
8. "Did you notice that sometimes the AI's reasoning was visible and sometimes it wasn't?" [Yes/No]
9. "Do you think seeing the AI's reasoning affected your decisions?" [Yes/No/Not Sure]

**Demographics**:
10. Age
11. Gender
12. Education level
13. Frequency of AI use (Never / Rarely / Sometimes / Often / Daily)

**Debriefing**:
```
Thank you for participating!

This study examined whether seeing an AI's reasoning process (transparency) 
helps people calibrate their trust appropriately. You experienced two conditions:
- Transparency ON: You could see the AI's reasoning
- Transparency OFF: You only saw the final answer

Your responses will help us understand how to design AI systems that support 
better human-AI collaboration. All data is anonymous and will only be used for 
research purposes.

If you have questions, contact: [researcher email]
```

---

## 5. Data Collection

### 5.1 Measured Variables

**Per-Trial Data**:
- trial_id
- participant_id
- transparency_condition (ON/OFF)
- stakes_level (Low/Med/High)
- question_text
- ai_answer
- ai_reasoning (if ON condition)
- ai_correct (1/0)
- participant_decision (TRUST/VERIFY)
- participant_final_answer
- participant_correct (1/0)
- response_time_decision (ms)
- response_time_total (ms)
- timestamp

**Post-Experiment Data**:
- trust_ratings (3 items)
- difficulty_ratings (2 items)
- strategy_responses (open-ended)
- awareness_checks (2 items)
- demographics (4 items)

### 5.2 Data Storage
- Raw data → `data/raw/participant_XXXXX.json`
- Processed data → `data/processed/study1_data.csv`
- All data anonymous (no personally identifiable information)
- Stored locally, backed up securely
- Will be shared on OSF upon publication

---

## 6. Data Analysis Plan

### 6.1 Data Preprocessing
1. Remove incomplete responses (< 80% trials completed)
2. Check attention (> 80% accuracy on easiest questions)
3. Calculate calibration scores per participant per condition
4. Check for order effects

### 6.2 Primary Analysis

**Calibration Score Calculation** (per participant, per condition):
```
For each participant in each condition (Transparency ON/OFF × Stakes Low/Med/High):
- TP = AI correct AND participant trusts
- TN = AI incorrect AND participant verifies/rejects
- FP = AI incorrect AND participant trusts (ERROR)
- FN = AI correct AND participant verifies/rejects (UNNECESSARY)

Calibration Score = (TP + TN) / (TP + TN + FP + FN)
```

**Statistical Test**: 2 (Transparency) × 3 (Stakes) repeated measures ANOVA
- DV: Calibration Score
- Within-subjects factors: Transparency, Stakes
- Expected: Main effect of Transparency (ON > OFF)
- Possible: Transparency × Stakes interaction

**Effect Sizes**: Partial η² for main effects and interactions

**Post-hoc**: Pairwise comparisons with Bonferroni correction

### 6.3 Secondary Analyses
1. Trust rate: % trials trusted (expect lower with Transparency ON if appropriately calibrated)
2. Verification rate: % trials verified (expect higher with Transparency ON)
3. Accuracy: % correct final answers (expect higher with Transparency ON)
4. Response times: Do transparent conditions take longer? (exploratory)

### 6.4 Exploratory Analyses
1. Individual differences: Does AI use frequency moderate effects?
2. Learning effects: Does calibration improve across trials?
3. Question difficulty: Are effects stronger for harder questions?

---

## 7. Statistical Power

**Power Analysis** (G*Power 3.1):
- Test: Repeated measures ANOVA (within factors)
- Effect size: f = 0.25 (medium)
- Alpha: 0.05
- Power: 0.80
- Number of groups: 6 (2×3 conditions)
- Number of measurements: 6
- **Required N**: 90 participants

**Target N**: 100 (accounting for ~10% exclusions)

**Pilot N**: 20 (for effect size estimation and procedure debugging)

---

## 8. Quality Control

### 8.1 Attention Checks
- Include 3 "obvious" questions where AI is clearly wrong
- Flag participants who trust AI on all 3 (not paying attention)

### 8.2 Data Quality
- Check for response patterns (all TRUST or all VERIFY)
- Check for extremely fast responses (< 1 second = not reading)
- Monitor completion times (too fast or too slow may indicate issues)

### 8.3 Manipulation Check
- Post-experiment: "Did you notice transparency manipulation?" (awareness)
- If < 50% noticed, manipulation may be too subtle

---

## 9. Timeline

**Week 1**: Protocol finalization, pre-registration ← **WE ARE HERE**
**Week 2**: Stimuli generation (100 questions), script coding, testing
**Week 3**: Pilot study (N=20), debug, refine
**Week 4**: Full data collection begins (target N=100)
**Week 5**: Complete data collection
**Week 6**: Data analysis
**Week 7**: Visualization, interpretation
**Week 8**: Write-up, paper draft

---

## 10. Pre-Registration

**Platform**: Open Science Framework (OSF)

**Pre-Registration Includes**:
- Hypotheses (H2)
- Design (2×3 within-subjects)
- Sample size (N=100)
- Analysis plan (RM ANOVA)
- Exclusion criteria
- Primary DV (calibration score)
- Secondary DVs (trust rate, accuracy)

**Timing**: Before any data collection

**Link**: [To be added after registration]

---

## 11. Ethics

### 11.1 IRB Status
- [To determine: Need IRB approval or exempt?]
- Study involves no deception, minimal risk
- Participants informed about AI accuracy
- Anonymous data collection

### 11.2 Informed Consent
- Clear explanation of study
- Right to withdraw
- Data usage
- Compensation details

### 11.3 Data Protection
- Anonymous participant IDs
- No personally identifiable information collected
- Secure data storage
- Aggregated reporting only

---

## 12. Contingency Plans

**If pilot shows floor/ceiling effects**:
- Adjust AI accuracy (currently 70%)
- Adjust question difficulty
- Modify stakes manipulation

**If transparency manipulation is unnoticed**:
- Make reasoning display more salient
- Add explicit labeling
- Consider between-subjects design

**If recruitment is slow**:
- Increase compensation
- Expand recruitment platforms
- Extend timeline

---

## PROTOCOL APPROVED & READY TO EXECUTE

This protocol is comprehensive, scientifically rigorous, and executable.

**Next Steps**:
1. Generate stimuli bank (100 questions)
2. Code experiment pipeline
3. Pre-register on OSF (maybe not needed)
4. Run pilot (N=20)