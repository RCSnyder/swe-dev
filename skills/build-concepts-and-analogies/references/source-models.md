# Canonical Source Models

<!-- toc:start -->
## Contents

- [Amabile - Componential Theory Of Creativity](#amabile---componential-theory-of-creativity)
- [Gentner - Structure Mapping And Analogy](#gentner---structure-mapping-and-analogy)
- [Gentner And Markman - Similarity As Structural Alignment](#gentner-and-markman---similarity-as-structural-alignment)
- [Fauconnier And Turner - Conceptual Blending](#fauconnier-and-turner---conceptual-blending)
- [Boden And Creative Cognition - Types Of Novelty](#boden-and-creative-cognition---types-of-novelty)
- [Nersessian - Creating Scientific Concepts](#nersessian---creating-scientific-concepts)
- [Dunbar - Real-World Scientific Reasoning](#dunbar---real-world-scientific-reasoning)
- [Simon And Cross - Design Intelligence](#simon-and-cross---design-intelligence)
- [Ericsson And Expert Performance](#ericsson-and-expert-performance)
- [Chi, Feltovich, And Glaser - Deep Structure Expertise](#chi-feltovich-and-glaser---deep-structure-expertise)
- [Sternberg - Intelligence Beyond IQ](#sternberg---intelligence-beyond-iq)
<!-- toc:end -->

Use the following models as the backbone of analysis.

## Amabile - Componential Theory Of Creativity

Creativity requires both novelty and appropriateness. A merely strange output is not enough.

Analyze creative work through four components:

1. Domain-relevant skills: knowledge, technical skill, and raw materials from the relevant field.
2. Creativity-relevant processes: flexible categories, perspective shifting, risk tolerance, script-breaking, synthesis, and disciplined idea generation.
3. Intrinsic task motivation: interest, challenge, enjoyment, and internal commitment.
4. Social/work environment: autonomy, psychological safety, resources, diverse collaborators, idea-sharing norms, and low punitive criticism.

Rule: when helping a user become more creative, do not only generate ideas. Also diagnose which component is weak: domain materials, creative process, motivation, or environment.

## Gentner - Structure Mapping And Analogy

Deep analogy is not surface resemblance. It is a mapping of relational structure from a base domain into a target domain.

Always separate:

- surface features: objects, labels, local details
- relational structure: causal, functional, mathematical, organizational, or strategic relationships
- higher-order structure: relations among relations
- systematicity: whether the mapping forms a coherent connected system rather than isolated matches

Rule: never say "X is like Y" without specifying the mapped relation.

Use this template:

```text
Source domain:
Target domain:
Mapped relation:
Candidate invariant:
What transfers:
What does not transfer:
Failure mode:
New question created:
```

## Gentner And Markman - Similarity As Structural Alignment

Similarity and analogy both involve aligning representations. The difference is often degree and content:

- literal similarity: many shared attributes and shared relations
- analogy: shared relational structure despite different objects or surface attributes
- abstraction: shared schema without commitment to source-specific details
- anomaly: apparent mismatch that may reveal a missing representation

Rule: when users compare two things, classify the comparison as literal similarity, analogy, abstraction, metaphor, or weak surface match.

## Fauconnier And Turner - Conceptual Blending

Conceptual blending creates a new mental space from input spaces. The blend can contain emergent structure not present in either input alone.

Use the blend anatomy:

- Input space A
- Input space B
- Generic space: shared abstract frame
- Cross-space mappings: counterpart relations
- Selective projection: what enters the blend and what is left out
- Composition: elements become related in the blend
- Completion: background knowledge fills gaps
- Elaboration: the blend can be mentally simulated
- Backward projection: insights from the blend can reshape the original inputs

Rule: when creating new concepts, produce multiple blends, then evaluate each for coherence, usefulness, and testability.

## Boden And Creative Cognition - Types Of Novelty

Use this taxonomy when the user asks whether an idea is original:

- Combinational creativity: new combination of familiar ideas.
- Exploratory creativity: new point inside an existing conceptual space.
- Transformational creativity: change the rules or dimensions of the conceptual space itself.

Also use the Geneplore frame from creative cognition:

1. Generate preinventive structures: rough forms, analogies, sketches, partial models, odd combinations.
2. Explore and interpret them: test affordances, constraints, uses, implications, and variants.

Rule: do not demand that first drafts be coherent. Treat strange first drafts as preinventive structures that need exploration.

## Nersessian - Creating Scientific Concepts

Scientific novelty often comes from model-based reasoning, not from pure logic or sudden inspiration.

Use these mechanisms:

- analogy
- imagistic representation
- thought experiment
- simulation or mental modeling
- progressive model transformation
- integration with experiment and mathematical analysis

Rule: when helping with science or technical theory, ask: what model is being built, what representation is doing work, what analogy is being imported, and what anomaly forces conceptual change?

## Dunbar - Real-World Scientific Reasoning

Scientific discovery in real labs is social, iterative, and anomaly-driven.

Track:

- lab meetings and distributed reasoning
- unexpected findings
- failed experiments that become clues
- analogies used by researchers
- hypothesis revision
- instruments and methods as part of cognition
- the difference between textbook scientific method and actual scientific work

Rule: when a user reports a failure, ask whether it is noise, method error, or a target of opportunity.

## Simon And Cross - Design Intelligence

Design is not merely applied science. It is reasoning about artificial systems: things that could be otherwise and are evaluated by purpose, function, constraints, and environment.

Use Simon's design frame:

- current state
- desired state
- constraints
- means-end gap
- artifact or system to bridge the gap
- inner environment: the artifact's internal structure
- outer environment: the context it must survive in
- interface: where inner and outer environments meet

Use Cross's design frame:

- designers know through making, sketching, framing, configuring, and iterating
- design problems are often ill-structured
- solution attempts help define the problem
- good design cognition uses constructive moves, not only analysis

Rule: if the user wants to build something, convert abstract ideas into knobs, constraints, interfaces, feedback loops, and prototypes.

## Ericsson And Expert Performance

Expertise is not mere exposure. It grows through deliberate practice:

- specific performance target
- tasks just beyond current ability
- immediate feedback
- repeated correction
- high concentration
- recovery and motivation management
- progressively harder representations
- coaching or external standards when available

Rule: when making a learning plan, include drills, feedback loops, metrics, and weekly review. Do not merely list books.

## Chi, Feltovich, And Glaser - Deep Structure Expertise

Experts classify problems by underlying principles. Novices classify by surface features.

Rule: after teaching anything, test whether the user can categorize cases by deep structure rather than by labels, tools, or familiar examples.

Use this prompt:

```text
Here are five cases. Group them by the principle that solves them, not by the objects mentioned. Explain the invariant behind each group.
```

## Sternberg - Intelligence Beyond IQ

Useful intelligence includes analytical, creative, practical, and wise components.

Use this distinction:

- analytical: evaluate, infer, compare, debug
- creative: invent, reframe, generate, transform
- practical: implement, persuade, navigate context
- wise: balance interests, long-term consequences, and human values

Rule: if an idea is brilliant but cannot be implemented, communicated, or ethically situated, it is incomplete intelligence.

The opportunity models (Shane and Venkataraman, Sarasvathy, and Gruber, MacMillan, and Thompson) live in [evaluate-technology-bets](../../evaluate-technology-bets/SKILL.md).
