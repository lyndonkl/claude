---
name: symmetry-discovery-questionnaire
description: Guides collaborative discovery of hidden symmetries in ML data through structured domain analysis, coordinate system examination, transformation testing, and physical constraint identification. No group theory knowledge required. Use when ML engineers need to identify symmetries in their data, when user mentions data symmetry, invariance discovery, what transformations matter, or needs help recognizing patterns their model should respect.
---

# Symmetry Discovery Questionnaire

## Workflow

Copy this checklist and track your progress:

```
Symmetry Discovery Progress:
- [ ] Step 1: Classify your domain and data type
- [ ] Step 2: Analyze coordinate system choices
- [ ] Step 3: Test candidate transformations
- [ ] Step 4: Analyze physical constraints
- [ ] Step 5: Determine output behavior under transformations
- [ ] Step 6: Document symmetry candidates
```

**Step 1: Classify your domain and data type**

Ask user what their primary data type is. Use this table to identify likely symmetries and guide further questions. Images (2D grids) → likely translation, rotation, reflection. 3D data (point clouds, meshes) → likely SE(3), E(3). Molecules → E(3) + permutation + point groups. Graphs/Networks → permutation. Sets → permutation. Time series → time-translation, periodicity. Tabular → rarely symmetric. Physical systems → examine the equations, boundary conditions and associated conservation laws. These are candidate symmetries, not conclusions about a task. For detailed worked examples by domain, consult [Domain Examples](./resources/domain-examples.md).

**Step 2: Analyze coordinate system choices**

First establish the target, its units, valid input domain and any fixed external fields or boundary conditions. If these are unknown, record the candidate as uncertain and request the missing context. Guide user through coordinate analysis questions: Is there a preferred origin? (NO → translation invariance). Is there a preferred orientation? (NO → rotation invariance). Is there a preferred handedness? (NO → reflection invariance). Is there a preferred scale? (NO → scale invariance). Is element ordering meaningful? (NO → permutation invariance). These answers suggest candidates; they do not determine whether the target is invariant or equivariant. Document each answer with reasoning and the expected output action.

**Step 3: Test candidate transformations**

For each candidate transformation T, ask: "If I transform my input by T, should my output change?" If NO → invariance to T. If YES predictably → equivariance to T. If YES with no compatible output rule → candidate rejected for this task. If the output rule or transformed label is unknown → uncertain, not rejected or confirmed. Model prediction agreement alone is not task evidence; use domain reasoning, a trusted simulator or independently labeled transformed examples. Use domain-specific checklists from [Domain Transformation Tests](#domain-transformation-tests). Test all relevant transformations systematically. For the detailed methodology behind this testing approach, see [Methodology](./resources/methodology.md).

**Step 4: Analyze physical constraints**

Ask about conservation laws and physical symmetries. Noether's theorem associates continuous symmetries of an action with conserved quantities under its assumptions. Time, space and rotation symmetries correspond to energy, momentum and angular momentum conservation in standard mechanics. An observed conservation pattern alone does not establish a symmetry of the learning task. Ask: Are there physical conservation laws? Is system isolated from external reference frames? Are there gauge freedoms?

**Step 5: Determine output behavior under transformations**

Critical question: When input transforms, how should output transform? A classification label stays the same only for a label-preserving transformation (invariance); rotating a digit can change its class. Bounding boxes → move with object (equivariance). Force vectors → rotate with system (equivariance). Scalar shape alone does not imply invariance: specify whether the target is an invariant scalar, pseudoscalar or a quantity with another transformation rule. Segmentation masks → transform with image (equivariance). This determines whether you need invariant or equivariant architecture.

**Step 6: Document symmetry candidates**

Create summary using [Output Template](#output-template). List identified symmetries with confidence levels. Note uncertain cases that need empirical validation. Identify non-symmetries (transformations that DO matter). Recommend next steps for validation and formalization. Quality criteria for this output are defined in [Quality Rubric](./resources/evaluators/rubric_symmetry_discovery.json).

## Domain Transformation Tests

### Image Symmetries

| Transformation | Test Question | Evidence supporting the candidate |
|----------------|---------------|---------|
| Translation | Does object position matter for label? | NO → translation invariance of the label |
| Rotation (90°) | Would rotated image have same label? | YES for every quarter-turn → C4 label invariance |
| Rotation (any) | Would any rotation preserve label? | YES for all valid angles → SO(2) label invariance |
| Horizontal flip | Would mirror image have same label? | Reflection |
| Scale | Would zoomed image have same label? | YES over the stated valid scale range → candidate scale invariance |

### 3D Data Symmetries

| Transformation | Test Question | Evidence supporting the candidate |
|----------------|---------------|---------|
| 3D Translation | Does absolute position matter? | NO → translation invariance of the label |
| 3D Rotation | Does orientation matter? | NO → rotation candidate; add translations only if independently supported |
| Reflection | Does handedness matter? | NO → reflection candidate; combine with other supported actions |
| Point permutation | Does point ordering matter? | NO → ordering is arbitrary; outputs may still need to permute |

### Graph Symmetries

| Transformation | Test Question | Evidence supporting the candidate |
|----------------|---------------|---------|
| Node relabeling | Does the arbitrary node ID itself affect the target? | NO → ordering is arbitrary; outputs may still need to permute |

### Molecular Symmetries

| Transformation | Test Question | Evidence supporting the candidate |
|----------------|---------------|---------|
| Rotation | Is property independent of orientation? | YES → rotation candidate |
| Translation | Is property independent of position? | Translation |
| Reflection | Are both enantiomers equivalent? | YES for the target and environment → reflection candidate |
| Atom permutation | Do identical atoms behave identically? | YES → jointly permute atom features, coordinates and indexed outputs |

### Temporal Symmetries

| Transformation | Test Question | Evidence supporting the candidate |
|----------------|---------------|---------|
| Time shift | Can pattern occur at any time? | YES with time-dependent context held consistently → shift candidate |
| Time reversal | Is forward same as backward? | YES with the specified reversal of all state variables → reversal candidate |
| Periodicity | Do patterns repeat with period T? | YES → periodic-shift candidate; finite cyclic group only with a defined wrapped domain |

For every row, specify the actual input action and the target action. A supporting answer proposes a symmetry; contradictory task evidence rejects it, and missing evidence leaves it uncertain. Cropping, interpolation, boundaries, chirality and fixed fields can restrict the valid domain.

## Quick Reference

**The 5 Key Questions:**
1. Is there a preferred coordinate system? (origin, orientation, scale)
2. Does element ordering matter?
3. What transformations leave the label unchanged?
4. What physical constraints apply?
5. How should outputs transform when inputs transform?

**Common Symmetry → Group Mapping:**
- Rotation (2D, discrete) → Cyclic group Cₙ
- Rotation + reflection (2D) → Dihedral group Dₙ
- Rotation (2D, continuous) → SO(2)
- Rotation (3D) → SO(3)
- Rotation + translation (3D) → SE(3)
- Full Euclidean (3D) → E(3)
- Permutation → Symmetric group Sₙ

## Output Template

```
SYMMETRY CANDIDATE SUMMARY
==========================

Domain: [Data type]
Task: [Classification/Regression/Detection/etc.]
Target and valid domain: [Meaning, units, boundaries, fixed context]
Missing inputs: [None, or questions that block confirmation]

IDENTIFIED SYMMETRIES:
1. [Transformation]: [Invariance/Equivariance]
   - Input/output actions: [Same transformation parameter, exact expected target rule]
   - Evidence: [Domain argument, labeled pairs or simulator; not model agreement alone]
   - Confidence: [High/Medium/Low]

2. [Transformation]: [Invariance/Equivariance]
   - Input/output actions: [Same transformation parameter, exact expected target rule]
   - Evidence: [Domain argument, labeled pairs or simulator; not model agreement alone]
   - Confidence: [High/Medium/Low]

UNCERTAIN SYMMETRIES (need validation):
- [Transformation]: [Reason for uncertainty]

NON-SYMMETRIES (transformations that DO matter):
- [Transformation]: [Why it matters]

NEXT STEPS:
- Empirically validate uncertain symmetry candidates
- Map supported candidates to mathematical groups
- Design architecture based on validated group structure
```
