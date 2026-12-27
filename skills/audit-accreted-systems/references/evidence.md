# Why the audit works this way

<!-- toc:start -->
## Contents

- [1. Two axes, not one](#1-two-axes-not-one)
- [2. Unchecked growth raises the cost of later change](#2-unchecked-growth-raises-the-cost-of-later-change)
- [3. Agents iterating on their own code erode, and instructions do not change the rate](#3-agents-iterating-on-their-own-code-erode-and-instructions-do-not-change-the-rate)
- [4. Nobody subtracts unless prompted, and assistants agree](#4-nobody-subtracts-unless-prompted-and-assistants-agree)
- [5. Cost concentrates in coupled structure, and agents' own refactoring stays local](#5-cost-concentrates-in-coupled-structure-and-agents-own-refactoring-stays-local)
- [6. Someone has to hold the theory](#6-someone-has-to-hold-the-theory)
- [7. Duplicated decisions turn into faults](#7-duplicated-decisions-turn-into-faults)
- [8. Shape and size do not decide](#8-shape-and-size-do-not-decide)
- [9. Rebuilds can work, with an oracle and stable intermediate forms](#9-rebuilds-can-work-with-an-oracle-and-stable-intermediate-forms)
- [10. Accretion feeds itself](#10-accretion-feeds-itself)
- [11. Systems cycle, and the cycle runs through parameters](#11-systems-cycle-and-the-cycle-runs-through-parameters)
- [What the talk asserts and the evidence does not settle](#what-the-talk-asserts-and-the-evidence-does-not-settle)
- [Sources](#sources)
<!-- toc:end -->

Each section states a claim, the evidence for it and that evidence's limits, then the step that depends on it. Strength labels: **experiment** (randomized or controlled), **quasi-experiment** (matched comparison over time), **field study** (observational data from real projects), **benchmark**, **theory** (argument without new data), **observation** (practitioner experience). Figures come from the sources' own abstracts and results. Sources are listed once, at the end.

## 1. Two axes, not one

Brooks separated essential complexity, which belongs to the problem, from accidental complexity, which comes from how it was solved [Brooks 1987]. Naur argued that a program is the theory its programmers hold: the knowledge needed to explain why each part is as it is and to place a change. When those people leave, the theory goes with them, and code and documents cannot carry it [Naur 1985]. Cantrill combined the two into a plane: engineered or emergent (does a held theory shape the structure?) and simple or complex (what does change cost?) [Cantrill 2026]. The axes vary independently. A constructed system can be complex and deliberate. A rebellious one can be simple without anyone having planned it.

Strength: theory. The plane is a classification, not a finding.

Used in: the definitions; step 3, which tests the first axis; steps 4 to 6, which measure the second.

## 2. Unchecked growth raises the cost of later change

- In the fifteen-year change history of a telephone switching system, Eick and colleagues found "mixed but on the whole persuasive" evidence of decay: the span of changes grew, modularity broke down, and fault potential rose [Eick et al. 2001]. Field study, one system.
- Across 39 proprietary codebases, files with low code-health scores had about 15 times the defects of healthy ones, and resolving issues in them took 124% longer [Tornhill and Borg 2022]. Field study; the authors work for the vendor of the metric.
- Projects that adopted Cursor, compared with matched projects that did not, gained a large but transient increase in velocity and a "substantial and persistent" increase in static-analysis warnings and code complexity. The accumulated warnings and complexity then predicted lower velocity [He et al. 2026]. Quasi-experiment on open-source GitHub projects.
- The same design applied to coding agents found static-analysis warnings and cognitive complexity rising by roughly 18% and 39%, persisting after the velocity gains faded [Agarwal et al. 2026]. Quasi-experiment, preprint.

Lehman's laws of software evolution predict the same rise in complexity "unless work is done to maintain or reduce it", but their empirical support is contested [Herraiz et al. 2013], so the audit relies on the studies above instead.

Used in: invariant 1 and step 1. A system is judged by what its next changes cost, because working today says little about that cost.

## 3. Agents iterating on their own code erode, and instructions do not change the rate

- SlopCodeBench gave 15 agents 36 problems with 196 checkpoints, each extending the agent's own earlier solution. It defines erosion as the share of complexity mass (cyclomatic complexity times the square root of lines) in functions with complexity above 10, and verbosity as flagged and cloned lines per line of code. The best agent passed 14.8% of checkpoints. Against 473 open-source Python repositories, agent code was 2.3 times more verbose and 2.0 times more eroded. Prompts asking for quality cut initial erosion by up to 62.3% and verbosity by up to 34.8%, "but do not stop iterative degradation" [Orlanski et al. 2026]. Benchmark; the repositories are built by the agents, not inherited.
- Without external feedback, language models did not improve their reasoning by reviewing it, and sometimes made it worse [Huang et al. 2024]. Experiment, on reasoning tasks rather than code.

Used in: the opening, invariant 3, step 4, the theory record and the re-measure output. The audit cannot be a style instruction to the agent. Turning refusals into checks that run on every change is an inference from this result, not a tested intervention: it replaces an instruction the agent may weigh with feedback it cannot skip. It measures from outside, checks predictions against artifacts, and repeats.

## 4. Nobody subtracts unless prompted, and assistants agree

- In eight experiments, people were less likely to find advantageous subtractive changes unless the task cued them to consider subtraction or gave them several attempts [Adams et al. 2021]. Experiment.
- Every language model tested preferred additive changes; in one task Llama 3.1 chose to add letters 97.85% of the time rather than remove them [Santagata and De Nobili 2024]. Experiment on simple tasks, preprint.
- On 200 cleanup tasks drawn from 34 Python repositories, the best of seven models resolved 23%, and agents removed "substantially less obsolete code when cleanup is not explicitly requested" [Yuan et al. 2026]. Benchmark, preprint.
- Five AI assistants consistently showed sycophancy across four free-form tasks, and in human preference data, matching the user's views was among the strongest predictors that a response was preferred [Sharma et al. 2024]. Experiment and analysis of preference data.

Used in: invariants 4 and 5, and the refuse list. Subtraction is a required question, not an afterthought, and the decision to refuse scope stays with a person, because the assistant's default is to add what is asked and agree with whoever asks.

## 5. Cost concentrates in coupled structure, and agents' own refactoring stays local

- Using design structure matrices, MacCormack, Rusnak and Baldwin measured propagation cost, the share of a system a change can reach through dependencies. Linux was more modular than the first version of Mozilla, and Mozilla's deliberate redesign made it significantly more modular than both [MacCormack et al. 2006]. Field study.
- At one software firm, architectural complexity was associated with about a 50% drop in productivity, a threefold rise in defect density and a tenfold rise in staff turnover [Sturtevant 2013]. Field study, one firm.
- Change coupling, files that change together, correlated with defects in three systems [D'Ambros et al. 2009]. Field study.
- In 15,451 refactorings by coding agents, agents explicitly targeted refactoring in 26.1% of commits and produced small but statistically significant improvements in structural metrics, concentrated in low-level consistency rather than design [Horikawa et al. 2026]. Field study.

Used in: steps 4 to 6. The audit measures boundaries, coupling and dependents rather than counting lines, orders findings by how much depends on each boundary, and does not count local cleanup as simplification.

## 6. Someone has to hold the theory

- In Windows Vista and Windows 7, binaries with more minor contributors had more pre-release and post-release failures, after controlling for known quality factors [Bird et al. 2011]. A replication across four Microsoft products confirmed this at file and directory level [Greiler et al. 2015]. Field studies.
- In a randomized experiment with an unfamiliar Python library, developers who used AI assistance scored 50% on a later quiz against 67% for those who coded by hand, with the largest gap on debugging. Participants who used the assistant to ask for explanations or conceptual answers learned more than those who delegated the code to it [Shen and Tamkin 2026]. Experiment.
- Professional developers spent about 58% of their time on program comprehension (78 developers, 3,148 working hours) [Xia et al. 2018]. Field study.
- An in-IDE assistant that explained unfamiliar code raised task completion over web search, without a measured gain in understanding [Nam et al. 2024]. Experiment, 32 participants.

Used in: step 3. Whether a theory exists is tested, not assumed: a model can read the code and propose the theory quickly, but the theory counts only when it predicts something not yet read, and is then checked against the artifact.

## 7. Duplicated decisions turn into faults

In commercial and open-source systems, inconsistent changes to cloned code were frequent and caused a significant number of faults; about half of the unintentional inconsistencies were faults [Juergens et al. 2009]. Field study.

Used in: step 5. Each decision is located and its copies counted, because a decision kept in several places is a change that must be made several times, consistently.

## 8. Shape and size do not decide

- In controlled maintenance experiments with professionals, programs built with design patterns often needed no more maintenance time than simpler alternatives, and sometimes less, even when the pattern's flexibility was not needed; there were exceptions [Prechelt et al. 2001]. A replication concluded that patterns are neither good nor bad in general and must fit the problem and the people [Vokáč et al. 2004]. Experiments.
- None of 121 code, documentation and developer metrics correlated significantly with measured understandability [Scalabrino et al. 2019]. Experiment; a later reanalysis found small correlations.

The talk's critique of object-oriented dogma is about forcing problems into ill-fitting shapes. It does not license removing patterns on sight. Dogma is a cause to look for, judged by the change comparison.

Used in: invariant 1 and the change comparison in step 5.

## 9. Rebuilds can work, with an oracle and stable intermediate forms

- Mozilla's redesign is a measured case of a system moved deliberately toward modularity [MacCormack et al. 2006].
- Simon argued that complex systems evolve far faster when they are built from stable intermediate forms, so an interrupted assembly loses only the current subassembly [Simon 1962]. Theory.
- Brooks observed that a second system tends to absorb every feature deferred from the first [Brooks 1975]. Observation.
- With enough users, every observable behavior of a system is depended on by somebody [Hyrum's Law]. Observation.

Systematic evidence on rewrite outcomes is thin. The conditions in [moves.md](moves.md) (a new theory, a refuse list, a seam, an oracle and a stop rule) are judgment built from these sources, and the report should say so when it recommends a rebuild.

## 10. Accretion feeds itself

- Code-health scores predicted whether an AI refactoring preserved behavior across 5,000 Python files, better than model perplexity or lines of code [Borg et al. 2026]. Benchmark; the authors work for the vendor of the metric.
- Accumulated complexity predicted lower later velocity [He et al. 2026].
- In a survey of about 5,000 technology professionals, AI acted as an amplifier: teams with loosely coupled architectures and fast feedback gained, and tightly coupled ones gained little [DORA 2025]. Survey, correlational.

Together these describe a loop: eroded code makes agents less reliable, unreliable changes add patches, and patches erode the code further. That is why the audit orders work by dependents and asks for re-measurement on a schedule. Whether agents' context limits and handoffs shape module structure the way an organization's communication does [Conway 1968; MacCormack et al. 2012] is a hypothesis nobody has yet tested for agents.

## 11. Systems cycle, and the cycle runs through parameters

- Parnas named two causes of software aging: owners failing to adapt a product to changing needs, and "ignorant surgery", changes made by people who do not understand the original design concept, which degrade its structure. His preventions include designing for change, recording the design, and reviews [Parnas 1994]. Theory and observation. An agent with a fresh context and no written theory performs ignorant surgery by construction.
- Wagner and Deissenboeck distinguished generalizing abstraction, which merges similar artifacts behind parameters and mainly serves reuse, from simplifying abstraction, which fixes a parameter to a value and makes the artifact easier to use but more specific. A generalization reduces the number of elements to understand only if it introduces fewer parameters than the elements it replaces, and it raises the cause and effect a user must reason about. Good designs give simple, specific entry points for common cases and generic ones for the rare case [Wagner and Deissenboeck 2008]. Theory, with examples; no empirical test.
- The talk's history follows that mechanism: C++ accommodated every style; Java fixed a paradigm and garbage collection; the enterprise edition reopened choice after choice for new consumers; Rails and Spring fixed them again for the common case; Go and Rust were designed from what the accretion taught [Cantrill 2026]. Observation, from history.

Used in: step 3, which recovers the founding choices and asks why each was reopened; step 6, which counts parameters against the variants in use; the rebuild move, whose refusals trace to observed harm; and the theory record, which carries the design concept to the next change.

## What the talk asserts and the evidence does not settle

- **That complexity compounds exponentially up a stack.** Measured evidence concerns transitive coupling and its association with defects and productivity, not an exponential law.
- **That LLMs cannot say no.** Addition bias and sycophancy are shown on tasks. How much they drive accretion in real repositories, as against how the work is framed, is open.
- **That revolutionary systems come out of the kiln of accretion, and that the cycle repeats.** The examples are historical; no systematic study exists.

Report these as the talk's claims, not as findings.

## Sources

- Adams, Converse, Hales, Klotz. People systematically overlook subtractive changes. Nature 592, 2021. [Link](https://www.nature.com/articles/s41586-021-03380-y)
- Agarwal, He, Vasilescu. AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development. arXiv, 2026. [Link](https://arxiv.org/abs/2601.13597)
- Bird, Nagappan, Murphy, Gall, Devanbu. Don't Touch My Code! Examining the Effects of Ownership on Software Quality. ESEC/FSE 2011. [Link](https://www.microsoft.com/en-us/research/?p=161465)
- Borg, Hagatulah, Tornhill, Söderberg. Code for Machines, Not Just Humans: Quantifying AI-Friendliness with Code Health Metrics. FORGE 2026. [Link](https://arxiv.org/abs/2601.02200)
- Brooks. The Mythical Man-Month, chapter 5, "The Second-System Effect". Addison-Wesley, 1975.
- Brooks. No Silver Bullet: Essence and Accidents of Software Engineering. IEEE Computer 20(4), 1987. [Link](https://doi.org/10.1109/MC.1987.1663532)
- Cantrill. Execution in the Kingdom of Agents: Reflections on Abstraction and Complexity. Monktoberfest, 2026. [Slides](https://speakerdeck.com/bcantrill/execution-in-the-kingdom-of-agents-reflections-on-abstraction-and-complexity)
- Conway. How Do Committees Invent? Datamation, 1968.
- D'Ambros, Lanza, Robbes. On the Relationship Between Change Coupling and Software Defects. WCRE 2009. [Link](https://inf.usi.ch/lanza/Downloads/DAmb2009e.pdf)
- DORA. State of AI-assisted Software Development. Google, 2025. [Link](https://dora.dev/dora-report-2025/)
- Eick, Graves, Karr, Marron, Mockus. Does Code Decay? Assessing the Evidence from Change Management Data. IEEE TSE 27(1), 2001.
- Greiler, Herzig, Czerwonka. Code Ownership and Software Quality: A Replication Study. MSR 2015. [Link](https://www.microsoft.com/en-us/research/publication/code-ownership-and-software-quality-a-replication-study/)
- He, Miller, Agarwal, Kästner, Vasilescu. Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and Long-Term Complexity in Open-Source Projects. MSR 2026. [Link](https://arxiv.org/abs/2511.04427)
- Herraiz, Rodriguez, Robles, González-Barahona. The Evolution of the Laws of Software Evolution. ACM Computing Surveys 46(2), 2013. [Link](https://doi.org/10.1145/2543581.2543595)
- Horikawa, Li, Kashiwa, Adams, Iida, Hassan. Agentic Refactoring: An Empirical Study of AI Coding Agents. ACM TOSEM, 2026. [Link](https://arxiv.org/abs/2511.04824)
- Huang, Chen, Mishra, Zheng, Yu, Song, Zhou. Large Language Models Cannot Self-Correct Reasoning Yet. ICLR 2024. [Link](https://arxiv.org/abs/2310.01798)
- Hyrum's Law. [Link](https://www.hyrumslaw.com/)
- Juergens, Deissenboeck, Hummel, Wagner. Do Code Clones Matter? ICSE 2009. [Link](https://arxiv.org/abs/1701.05472)
- MacCormack, Rusnak, Baldwin. Exploring the Structure of Complex Software Designs: An Empirical Study of Open Source and Proprietary Code. Management Science 52(7), 2006. [Link](https://www.hbs.edu/ris/Publication%20Files/05-016.pdf)
- MacCormack, Baldwin, Rusnak. Exploring the Duality between Product and Organizational Architectures: A Test of the "Mirroring" Hypothesis. Research Policy 41(8), 2012. [Link](https://dash.harvard.edu/bitstream/handle/1/34403525/maccormack,baldwin,rusnak_exploring-the-duality.pdf)
- Nam, Macvean, Hellendoorn, Vasilescu, Myers. Using an LLM to Help With Code Understanding. ICSE 2024. [Link](https://arxiv.org/abs/2307.08177)
- Naur. Programming as Theory Building. Microprocessing and Microprogramming 15(5), 1985.
- Orlanski et al. SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks. arXiv, 2026. [Link](https://arxiv.org/abs/2603.24755)
- Parnas. Software Aging. ICSE 1994. [Link](https://doi.org/10.1109/ICSE.1994.296790)
- Prechelt, Unger, Tichy, Brössler, Votta. A Controlled Experiment in Maintenance Comparing Design Patterns to Simpler Solutions. IEEE TSE 27(12), 2001. [Link](https://doi.org/10.1109/32.988711)
- Santagata, De Nobili. More is More: Addition Bias in Large Language Models. arXiv, 2024. [Link](https://arxiv.org/abs/2409.02569)
- Scalabrino, Bavota, Vendome, Linares-Vásquez, Poshyvanyk, Oliveto. Automatically Assessing Code Understandability. IEEE TSE, 2019. [Link](https://doi.org/10.1109/TSE.2019.2901468)
- Sharma et al. Towards Understanding Sycophancy in Language Models. ICLR 2024. [Link](https://arxiv.org/abs/2310.13548)
- Shen, Tamkin. How AI Impacts Skill Formation. arXiv, 2026. [Link](https://arxiv.org/abs/2601.20245)
- Simon. The Architecture of Complexity. Proceedings of the American Philosophical Society 106(6), 1962. [Link](https://www.jstor.org/stable/985254)
- Sturtevant. System Design and the Cost of Architectural Complexity. PhD thesis, MIT, 2013. [Link](https://dspace.mit.edu/handle/1721.1/79551)
- Tornhill, Borg. Code Red: The Business Impact of Code Quality. TechDebt 2022. [Link](https://arxiv.org/abs/2203.04374)
- Vokáč, Tichy, Sjøberg, Arisholm, Aldrin. A Controlled Experiment Comparing the Maintainability of Programs Designed with and without Design Patterns: A Replication in a Real Programming Environment. Empirical Software Engineering 9(3), 2004. [Link](https://doi.org/10.1023/B:EMSE.0000027778.69251.1F)
- Wagner, Deissenboeck. Abstractness, Specificity, and Complexity in Software Design. ROA 2008. [Link](https://arxiv.org/abs/1709.01304)
- Xia, Bao, Lo, Xing, Hassan, Li. Measuring Program Comprehension: A Large-Scale Field Study with Professionals. IEEE TSE 44, 2018. [Link](https://xin-xia.github.io/publication/TSE17.pdf)
- Yuan et al. RepoClean: Evaluating Coding Agents on Repository-Level Obsolete Code Cleanup. arXiv, 2026. [Link](https://arxiv.org/abs/2611.30350)
