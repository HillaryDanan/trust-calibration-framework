Trust Calibration Framework - Project Status
Last Updated: October 16, 2025
Current Phase: Study 1 Development

Project Phases
✅ Phase 1: Theory Development (COMPLETE)

 Framework conceptualization
 Literature review (verified citations)
 Eight-factor model specification
 Testable hypotheses (H1-H4)
 Repository structure
 GPOM'd to GitHub

🔄 Phase 2: Study 1 - Transparency Manipulation (IN PROGRESS)
Hypothesis Testing: H2 - Transparency Enables Calibration
Study Design

 Protocol document complete
 Pre-registration on OSF
 IRB/ethics approval (if needed)
 Stimuli generation
 Experiment pipeline

Implementation

 Stimuli generation script
 Data collection pipeline (Claude API)
 Participant interface (if human study)
 Automated testing scripts

Analysis

 Calibration score calculation
 Statistical analysis pipeline
 Data visualization scripts
 Results interpretation

Documentation

 Study 1 README
 Complete protocol documentation
 Analysis documentation

⏳ Phase 3: Pilot Study (PLANNED)

 Small N pilot (N=20-30)
 Test procedures
 Refine measures
 Debug pipeline

⏳ Phase 4: Study 1 Full Data Collection (PLANNED)

 Power analysis for sample size
 Participant recruitment
 Data collection
 Quality checks

⏳ Phase 5: Analysis & Write-Up (PLANNED)

 Full statistical analysis
 Results visualization
 Discussion/interpretation
 Paper draft

⏳ Phase 6: Dissemination (PLANNED)

 arXiv preprint
 Conference submission
 Journal submission
 GitHub release with data/code


Current Focus: Study 1 Setup
What we're building:
Study 1 tests H2: Users with access to transparent reasoning (extended thinking ON) show better calibrated trust than users without (extended thinking OFF).
Design:

2 (Transparency: ON vs OFF) × 3 (Stakes: Low/Med/High) within-subjects
Tasks: Answer questions with Claude's assistance
DV: Calibration score = (TP + TN) / Total decisions
Expected: Transparency condition shows higher calibration, especially at high stakes

Next Actions:

Create study 1 directory structure
Write complete protocol document
Build stimuli generation pipeline
Create data collection scripts
Develop analysis pipeline