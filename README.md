# Trust Calibration Framework

A research framework for understanding dynamic trust calibration in human-AI interaction, with specific focus on Large Language Models (LLMs).

## Overview

This repository presents a conceptual framework for understanding how humans make decisions about when to trust AI outputs versus when to verify underlying reasoning. As AI systems become increasingly sophisticated, particularly in complex domains requiring judgment and reasoning, appropriate calibration of trust becomes critical for effective human-AI collaboration.

## Core Research Question

**How do humans optimally calibrate between trusting AI outputs and verifying AI reasoning processes, and what factors influence this calibration?**

## Theoretical Foundation

The framework proposes a two-mode decision model:

- **Trust Mode**: Accepting AI output without verification (low cognitive cost, accepts risk of errors)
- **Verify Mode**: Inspecting reasoning process or sources before acceptance (moderate cognitive cost, requires transparency)

Optimal strategy selection depends on dynamic calibration across eight contextual factors (see [Theoretical Framework](docs/theory/theoretical_framework.md)).

## Key Contributions

1. **Parsimonious two-mode framework** extending automation trust literature (Lee & See, 2004; Parasuraman & Riley, 1997) to generative AI systems
2. **Focus on transparency as enabling condition** for verification, building on interpretability research (Lipton, 2018; Doshi-Velez & Kim, 2017)
3. **Eight-factor calibration model** with testable predictions for human-AI interaction
4. **Application to LLM-specific features** like extended thinking/chain-of-thought reasoning

## Repository Structure

```
trust-calibration-framework/
├── README.md                               # This file
├── docs/
│   ├── theory/
│   │   ├── theoretical_framework.md        # Core conceptual framework
│   │   └── calibration_factors.md          # Detailed factor descriptions
│   └── literature/
│       └── literature_review.md            # Comprehensive lit review
├── studies/
│   ├── README.md                           # Study overview
│   ├── pilot/                              # Pilot study materials
│   └── study1/                             # Study 1: Transparency manipulation
├── data/                                   # Data storage (not tracked)
├── analysis/                               # Analysis scripts
└── assets/                                 # Figures, diagrams, etc.
```

## Getting Started

### Prerequisites

- Python 3.12+
- API access to LLMs for empirical studies (Claude, GPT-4, Gemini)

### Installation

```bash
# Clone the repository
git clone https://github.com/HillaryDanan/trust-calibration-framework.git
cd trust-calibration-framework

# Install dependencies
pip install -r requirements.txt
```

### Reading the Framework

1. Start with [Theoretical Framework](docs/theory/theoretical_framework.md) for the core conceptual model
2. Review [Literature Review](docs/literature/literature_review.md) for research context
3. See [Studies README](studies/README.md) for empirical work

## Theoretical Framework Summary

### Core Constructs

**Trust (T)**: Accepting model output without verification
- Low cognitive cost
- Risk: Propagating errors
- Appropriate when: Low stakes, high historical accuracy

**Verification (V)**: Inspecting reasoning process or sources before acceptance
- Moderate cognitive cost
- Requires: Transparent reasoning (e.g., extended thinking, citations)
- Appropriate when: Moderate-high stakes, reasoning available

### Calibration Factors

Eight primary factors influence optimal trust calibration:

1. **Stakes (S)**: Consequence magnitude of incorrect output
2. **Historical Accuracy (HA)**: Model's track record in specific domain
3. **Transparency (TR)**: Availability of reasoning process for inspection
4. **Verification Cost (VC)**: Cognitive/time resources required to verify
5. **Domain Expertise (DE)**: User's ability to evaluate correctness
6. **Reversibility (R)**: Can the decision be undone?
7. **Time Constraints (TC)**: Available time for verification
8. **Verification Feasibility (VF)**: Can reasoning be checked against external sources?

### Testable Predictions

**H1: Stakes × Historical Accuracy Interaction**
- Prediction: Verification rate increases more sharply with stakes when historical accuracy is low

**H2: Transparency Enables Calibration**
- Prediction: Users with access to reasoning show better calibrated trust (verification triggered for actual errors, trust for actual correct outputs)

**H3: Expertise Moderates Verification Effectiveness**
- Prediction: Verification only improves outcomes when user expertise exceeds threshold

**H4: Verification Cost Creates Miscalibration**
- Prediction: As verification cost increases, users trust despite high stakes

## Current Status

**Phase**: Theory development and literature review ✅  
**Next**: Pilot study design for H2 (transparency manipulation)

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Citation

If you use this framework in your research, please cite:

```bibtex
@misc{danan2025trust,
  title={Trust Calibration Framework: Dynamic Decision-Making in Human-AI Interaction},
  author={Danan, Hillary},
  year={2025},
  publisher={GitHub},
  url={https://github.com/HillaryDanan/trust-calibration-framework}
}
```

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## Contact

**Hillary Danan, PhD**  
GitHub: [@HillaryDanan](https://github.com/HillaryDanan)

## Acknowledgments

This framework builds on foundational work in automation trust (Lee & See, 2004; Parasuraman & Riley, 1997), AI interpretability (Lipton, 2018; Doshi-Velez & Kim, 2017), and recent research on appropriate reliance in human-AI collaboration (Okamura & Yamada, 2020; Steyvers & Kumar, 2023).

---

**Last Updated**: October 15, 2025