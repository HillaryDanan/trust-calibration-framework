# Comprehensive Literature Review: Trust Calibration in Human-AI Interaction

**Version**: 1.0  
**Last Updated**: October 15, 2025

---

## 1. Automation Trust: Foundational Research (1980s-2000s)

### 1.1 Defining Trust in Automation

**Lee, J. D., & See, K. A. (2004).** Trust in automation: Designing for appropriate reliance. *Human Factors, 46*(1), 50-80.

**Key Contributions**:
- Defined trust as "the attitude that an agent will help achieve an individual's goals in a situation characterized by uncertainty and vulnerability"
- Trust guides reliance when complexity makes complete understanding impractical
- Identified three processes influencing trust: analytic, analogical, and affective
- Proposed that context, automation characteristics, and cognitive processes affect appropriateness of trust
- Established framework for "appropriate reliance" - matching trust to system capabilities

**Relevance to Current Framework**: Foundational definition of trust in automation. Our framework extends this to generative AI where "automation" produces linguistic/reasoning outputs rather than physical actions.

---

**Parasuraman, R., & Riley, V. (1997).** Humans and automation: Use, misuse, disuse, abuse. *Human Factors, 39*(2), 230-253.

**Key Contributions**:
- Identified four patterns of automation use:
  - **Use**: Appropriate voluntary activation/disengagement
  - **Misuse**: Over-reliance leading to monitoring failures
  - **Disuse**: Under-utilization due to distrust
  - **Abuse**: Inappropriate design/implementation by developers
- Demonstrated that trust, mental workload, and risk influence automation use
- Showed that monitoring of automation is affected by workload, reliability, and salience

**Relevance to Current Framework**: Establishes that both over-trust (misuse) and under-trust (disuse) are problematic. Our Trust/Verify framework aims to prevent both failure modes through dynamic calibration.

---

### 1.2 Complacency and Automation Bias

**Parasuraman, R., Molloy, R., & Singh, I. L. (1993).** Performance consequences of automation-induced "complacency." *International Journal of Aviation Psychology, 3*(1), 1-23.

**Key Finding**: Highly reliable automation leads to complacency - operators allocate less attention to monitoring, increasing failure to detect automation errors.

**Relevance**: Supports our prediction that high historical accuracy can lead to over-trust.

---

**Parasuraman, R., & Manzey, D. H. (2010).** Complacency and bias in human use of automation: An attentional integration. *Human Factors, 52*(3), 381-410.

**Integrated Model**: Proposes that complacency results from attentional resource allocation away from automated tasks, especially under high workload.

**Relevance**: Verification requires attentional resources. When cognitive load is high, users may shift from Verify to Trust mode (our H4 on verification cost).

---

## 2. AI Interpretability and Explainability (2015-2020)

### 2.1 Defining Interpretability

**Lipton, Z. C. (2018).** The mythos of model interpretability. *Communications of the ACM, 61*(10), 36-43.

**Key Contributions**:
- Argues that "interpretability" is underspecified - serves multiple objectives
- Distinguishes **transparency** (understanding mechanisms) from **post-hoc explanations**
- Identifies three levels of transparency:
  - Simulatability (can a person mentally simulate the model?)
  - Decomposability (can parts be explained individually?)
  - Algorithmic transparency (can the algorithm be understood?)
- Questions assumption that "linear models are interpretable, deep networks are not"

**Relevance to Current Framework**: 
- Supports distinction between transparency (access to reasoning) and trust
- Our framework argues transparency enables **verification**, which is one specific purpose of interpretability
- Challenges notion that interpretability alone builds trust - must clarify what interpretability is FOR

---

**Doshi-Velez, F., & Kim, B. (2017).** Towards a rigorous science of interpretable machine learning. *arXiv preprint arXiv:1702.08608*.

**Key Contributions**:
- Defines interpretability as "ability to explain or present in understandable terms to a human"
- Proposes taxonomy of evaluation:
  - **Application-grounded**: Real users, real tasks
  - **Human-grounded**: Simple tasks with lay users
  - **Functionally-grounded**: Proxy tasks, no humans
- Argues interpretability is needed when:
  - Incomplete problem specification
  - Safety-critical applications
  - Auxiliary criteria (fairness, causality) matter
  - Scientific understanding is goal

**Relevance to Current Framework**:
- Clarifies WHEN interpretability is needed - aligns with our "high stakes" factor
- Supports argument that interpretability enables verification of auxiliary criteria
- Provides evaluation framework we can adapt for testing H2 (transparency manipulation)

---

## 3. Large Language Model Trust (2023-2025)

### 3.1 System-Level Trustworthiness

**Huang, Y., et al. (2024).** TrustLLM: Trustworthiness in large language models. *Proceedings of ICML 2024*.

**Key Contributions**:
- Comprehensive evaluation of 16 mainstream LLMs across 8 dimensions:
  - Truthfulness, Safety, Fairness, Robustness, Privacy, Machine Ethics, Transparency, Accountability
- Used 30+ datasets to benchmark trustworthiness
- Found that open-source models can match proprietary models in trustworthiness
- Emphasized importance of transparency in trustworthy technologies

**Relevance to Current Framework**:
- Focuses on **system-level trustworthiness** (is the LLM trustworthy?)
- Our framework focuses on **user-level trust calibration** (when should users trust?)
- Complementary perspectives: system should be trustworthy, users should calibrate appropriately

---

**Benda, N. C., Novak, L. L., Reale, C., & Ancker, J. S. (2021).** Trust in AI: Why we should be designing for APPROPRIATE reliance. *Journal of the American Medical Informatics Association, 29*(1), 207-212.

**Key Argument**: 
- Goal should be "appropriate reliance" not just "trust"
- Appropriate reliance = trust calibrated to AI capabilities
- Medical context: over-trust can harm patients, under-trust wastes AI potential

**Relevance**: Directly supports our framework's focus on calibration rather than binary trust.

---

### 3.2 Deskilling and Over-Reliance

**Healthcare LLM Study (2024).** Large language models and user trust: Consequence of self-referential learning loop and the deskilling of health care professionals. *PMC*.

**Key Findings**:
- Over-reliance on LLMs can lead to skill degradation in professionals
- Temporal dynamics: Trust increases over time, skills decrease
- Self-referential learning loop: LLMs trained on AI-generated content may degrade
- Risk of "user deskilling zone" where both AI and human performance decline

**Relevance**: 
- Highlights temporal dimension not captured in our static framework
- Suggests trust calibration must account for skill maintenance
- Supports need for strategic verification even when trust seems appropriate

---

## 4. Appropriate Reliance and Trust Calibration (2020-2025)

### 4.1 Measuring Trust Calibration

**Okamura, K., & Yamada, S. (2020).** Adaptive trust calibration for human-AI collaboration. *PLOS ONE, 15*(2), e0229132.

**Key Contributions**:
- Proposed framework for detecting inappropriate trust calibration by monitoring reliance behavior
- Introduced "trust calibration cues" (TCCs) to prompt users to recalibrate
- Demonstrated that behavioral measures can detect over-trust and under-trust
- Formula for detecting miscalibration based on:
  - User's reliance behavior
  - System reliability (P_auto)
  - User's manual performance (P_man)

**Relevance to Current Framework**:
- Demonstrates trust calibration can be measured **behaviorally**, not just via surveys
- Provides methodology we can adapt for testing our hypotheses
- Shows that interventions can improve calibration

---

**Wischnewski, M., et al. (2023).** Measuring and understanding trust calibrations for automated systems: A survey of the state-of-the-art. *Proceedings of CHI 2023*.

**Key Contributions**:
- Reviewed 1000+ papers, identified 96 relevant publications on trust calibration
- Extracted four dimensions of trust calibration interventions:
  1. System transparency
  2. Feedback on performance
  3. Training on system capabilities
  4. Adaptive interfaces
- Found that interventions are domain-specific and context-dependent

**Relevance**: 
- Confirms that trust calibration is active research area
- Our framework contributes parsimonious model to this literature
- Supports transparency as key intervention dimension

---

### 4.2 Cognitive Biases in AI Reliance

**CHI 2023 Study:** Knowing about knowing: An illusion of human competence can hinder appropriate reliance on AI systems. *Proceedings of CHI 2023*.

**Key Findings**:
- Dunning-Kruger Effect affects AI reliance
- Overconfident users (who overestimate their performance) under-rely on AI
- Tutorial intervention partially mitigated effect, but limited improvement
- Self-assessment calibration is critical for appropriate reliance

**Relevance to Current Framework**:
- Validates our **Domain Expertise** factor
- Shows that *perceived* expertise ≠ *actual* expertise
- Suggests need for self-assessment calibration alongside trust calibration

---

**Ma, S., et al. (2024).** "Are you really sure?" Understanding the effects of human self-confidence calibration in AI-assisted decision making. *Proceedings of CHI 2024*.

**Key Findings**:
- Human self-confidence matters as much as AI confidence
- Overconfident individuals dismiss correct AI recommendations
- Underconfident individuals over-rely on erroneous AI advice
- Showing both AI and human confidence improves calibration

**Relevance**:
- Supports our Domain Expertise factor
- Suggests that optimal strategy depends on relationship between AI accuracy and human accuracy
- Users need to know BOTH "how good is the AI?" and "how good am I?"

---

### 4.3 Three Challenges for AI-Assisted Decision-Making

**Steyvers, M., & Kumar, A. (2023).** Three challenges for AI-assisted decision-making. *Perspectives on Psychological Science*.

**Three Challenges**:
1. **Complementarity**: When does human+AI exceed either alone?
2. **Mental models**: How do humans build models of AI capabilities?
3. **Design choices**: Timing of AI assistance, amount of information

**Key Findings**:
- People CAN calibrate reliance effectively with experience
- Flexible reliance strategies depend on own confidence, AI confidence, and overall AI performance
- Algorithm aversion is overstated - people adopt effective strategies when given opportunities
- Individuals can calibrate without explicit accuracy feedback (using high-confidence instances)

**Relevance to Current Framework**:
- Directly supports our claim that dynamic calibration is possible
- Shows users are more sophisticated than "trust or don't trust"
- Challenges need for constant transparency - users build mental models over time
- However, also shows importance of experience (our Historical Accuracy factor)

---

## 5. Domain-Specific Applications

### 5.1 Medical AI

**Küper, A., et al. (2025).** Psychological factors influencing appropriate reliance on AI-enabled clinical decision support systems. *Journal of Medical Internet Research*.

**Key Findings**:
- Dermatologists' reliance on AI affected by trust, self-confidence, and experience
- Need for cognition influenced reliance through trust
- Appropriate reliance requires both trust in AI and self-assessment

**Relevance**: Medical domain confirms importance of calibration factors (stakes, expertise, trust).

---

### 5.2 Automation Bias in Medical Imaging

**Gaube, S., et al. (2021).** Do as AI say: Susceptibility in deployment of clinical decision-aids. *NPJ Digital Medicine*.

**Finding**: Radiologists show automation bias - over-rely on AI even when they have conflicting information from images.

**Relevance**: Demonstrates that high-expertise users (radiologists) still exhibit over-trust, supporting need for calibration framework even for experts.

---

## 6. Gaps This Framework Addresses

### 6.1 User-Level vs. System-Level Trust

**Gap**: Most LLM trust research (TrustLLM, 2024) focuses on building trustworthy systems, not on how users should calibrate trust.

**Our Contribution**: Framework for **user-level decision-making** - when should users trust vs. verify?

### 6.2 Transparency as Enabling Condition

**Gap**: Interpretability research discusses transparency as trust-building or understanding-enabling, but less on transparency as **verification-enabling**.

**Our Contribution**: Positions transparency as necessary condition for Verify mode (without transparency, users forced into Trust/Reject binary).

### 6.3 Parsimonious Framework

**Gap**: Trust calibration literature identifies many factors but lacks unifying framework.

**Our Contribution**: Two-mode model (Trust/Verify) with eight core factors - simpler than multi-dimensional approaches while capturing key dynamics.

### 6.4 LLM-Specific Features

**Gap**: Most trust research predates LLM-specific features like extended thinking/chain-of-thought.

**Our Contribution**: Framework designed for LLM interaction where reasoning transparency can be toggled (extended thinking ON/OFF).

---

## 7. Open Questions for Empirical Research

### 7.1 Does Extended Thinking Enable Verification?

**Question**: Does access to LLM reasoning (extended thinking) actually improve users' ability to detect errors?

**Alternative Hypothesis**: Extended thinking may just increase confidence (calibration illusion) without improving accuracy.

**Test**: H2 experiment comparing calibration with/without extended thinking.

---

### 7.2 Temporal Dynamics

**Question**: How does trust calibration evolve over repeated interactions?

**Considerations**:
- Learning effects (users get better at calibration)
- Skill degradation (users get worse at manual tasks)
- Model drift (AI performance changes)

**Test**: Longitudinal study tracking calibration over weeks/months.

---

### 7.3 Cross-Model Generalization

**Question**: Does trust in Claude transfer to GPT-4? Or do users calibrate separately?

**Implications**: If users calibrate per-model, switching models resets calibration. If transfer occurs, what factors enable generalization?

**Test**: Within-subjects design with multiple LLMs.

---

### 7.4 Optimal Verification Depth

**Question**: How much verification is "enough"? Full reasoning inspection vs. spot-checking?

**Consideration**: Verification exists on spectrum, not binary.

**Test**: Manipulate verification depth and measure cost/benefit tradeoffs.

---

## 8. Summary: How This Framework Builds on Literature

| Research Area | Key Papers | What We Build On | What We Add |
|--------------|-----------|------------------|-------------|
| Automation Trust | Lee & See (2004), Parasuraman & Riley (1997) | Dynamic, context-dependent trust; misuse/disuse patterns | Extension to linguistic/reasoning automation (LLMs) |
| Interpretability | Lipton (2018), Doshi-Velez & Kim (2017) | Transparency enables auxiliary criteria verification | Transparency as enabling condition for Verify mode |
| LLM Trust | TrustLLM (2024) | Multi-dimensional trustworthiness | User-level calibration framework (complementary) |
| Appropriate Reliance | Okamura & Yamada (2020), Steyvers & Kumar (2023) | Behavioral measurement, flexible strategies | Two-mode framework, LLM-specific features |
| Cognitive Biases | CHI 2023/2024 | Dunning-Kruger, self-confidence effects | Domain Expertise factor, verification effectiveness threshold |

---

## 9. Next Steps for Literature Integration

### 9.1 Additional Searches Needed

- **Epistemic trust literature**: How do people evaluate testimony/advice from others?
- **Metacognition research**: Self-assessment accuracy, confidence calibration
- **Decision-making under uncertainty**: How do people weight evidence?

### 9.2 Comparative Analysis

- Systematic comparison with existing trust frameworks (Lee & See, Hoff & Bashir, etc.)
- Identify which predictions are shared vs. unique to our framework

### 9.3 Theoretical Refinement

- Develop formal mathematical model once empirical data available
- Specify functional forms for factor interactions

---

## 10. References (Full Bibliography)

### Automation Trust Foundations
- Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors, 46*(1), 50-80.
- Parasuraman, R., & Riley, V. (1997). Humans and automation: Use, misuse, disuse, abuse. *Human Factors, 39*(2), 230-253.
- Parasuraman, R., Molloy, R., & Singh, I. L. (1993). Performance consequences of automation-induced "complacency." *International Journal of Aviation Psychology, 3*(1), 1-23.
- Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors, 52*(3), 381-410.

### AI Interpretability
- Lipton, Z. C. (2018). The mythos of model interpretability. *Communications of the ACM, 61*(10), 36-43.
- Doshi-Velez, F., & Kim, B. (2017). Towards a rigorous science of interpretable machine learning. *arXiv preprint arXiv:1702.08608*.

### LLM Trust and Trustworthiness
- Huang, Y., et al. (2024). TrustLLM: Trustworthiness in large language models. *Proceedings of ICML 2024*.
- Benda, N. C., Novak, L. L., Reale, C., & Ancker, J. S. (2021). Trust in AI: Why we should be designing for APPROPRIATE reliance. *Journal of the American Medical Informatics Association, 29*(1), 207-212.
- Healthcare LLM Study (2024). Large language models and user trust: Consequence of self-referential learning loop. *PMC*.

### Appropriate Reliance and Calibration
- Okamura, K., & Yamada, S. (2020). Adaptive trust calibration for human-AI collaboration. *PLOS ONE, 15*(2), e0229132.
- Steyvers, M., & Kumar, A. (2023). Three challenges for AI-assisted decision-making. *Perspectives on Psychological Science*.
- Wischnewski, M., et al. (2023). Measuring and understanding trust calibrations for automated systems. *Proceedings of CHI 2023*.

### Cognitive Factors
- CHI 2023 Study. Knowing about knowing: An illusion of human competence can hinder appropriate reliance on AI systems. *Proceedings of CHI 2023*.
- Ma, S., et al. (2024). Are you really sure? Understanding the effects of human self-confidence calibration. *Proceedings of CHI 2024*.

### Domain-Specific
- Küper, A., et al. (2025). Psychological factors influencing appropriate reliance on AI-enabled clinical decision support systems. *Journal of Medical Internet Research*.
- Dzindolet, M. T., et al. (2003). The role of trust in automation reliance. *International Journal of Human-Computer Studies, 58*(6), 697-718.

---

**Document Status**: Comprehensive review of core literature. Will be updated as new relevant research emerges.