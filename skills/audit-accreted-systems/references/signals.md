# Measuring accretion

History and structure give evidence that a theory test alone cannot: whether the system subtracts as well as adds, whether its boundaries contain changes, and where its cost concentrates. No signal here is a verdict. Each has innocent explanations, so report what you measured, what it suggests, and what you checked to rule the innocent explanations in or out.

## The history script

`scripts/accretion_signals.py` runs only `git rev-parse` and `git log`, needs nothing outside the Python standard library, and changes nothing.

```text
python scripts/accretion_signals.py --repo PATH [--path SUBDIR] [--since 2026-01-01] [--until DATE]
    [--window month|quarter] [--depth 2] [--sweep-files 50] [--top 10] [--include-generated] [--json]
```

- `--depth` sets how many leading path segments name a module. Rerun with another depth if the module pairs look meaningless; the right depth is where the repository's real boundaries sit.
- `--sweep-files` sets the size above which a commit counts as a bulk commit. Bulk commits are counted and their added lines reported, but they are left out of the per-commit spans, because one large import or formatting sweep would otherwise swamp every ordinary change.
- Lockfiles, minified files, source maps, snapshots and files under `node_modules`, `vendor`, `third_party`, `dist`, `build`, `target` and virtual environments are left out by default. `--include-generated` keeps them.
- `--json` gives the same numbers for a loop that reruns the audit and compares results. Merge commits are always left out.

## Reading the columns

| Signal | What it suggests | Innocent explanations | Check next |
|---|---|---|---|
| Deletion share (deleted / (added + deleted)) near zero over many windows | Growth without subtraction | A young project; a feature push | Look for code nothing calls, options with one value, and features no consumer uses |
| Files created far outnumber files removed | Concepts accumulate | The project is genuinely growing its scope | Count the concepts a maintainer must learn, and compare with the essential constraints |
| Files per ordinary commit rising across windows | Changes spread further, a decay index in long-lived systems | Squash merges, a change in commit habits, monorepo tooling | Read three representative commits and ask which decision crossed a boundary |
| High share of commits spanning modules | Boundaries do not contain changes | The depth is wrong; root files such as manifests change with everything; release commits | Rerun with another `--depth`; read the module pairs |
| High share of lines added in bulk | Code arrived in large drops: agent output, imports, vendoring | An initial import; generated code that the exclusions missed | Read the bulk commits' messages and paths |
| A module pair with high coupling and no dependency between them | Hidden coupling: a decision lives in both | Tests beside the code they test; docs that change with code; generated pairs | Search each module for imports of the other and for a shared constant or rule |

Coupling is shared ordinary commits divided by the mean of the two modules' commit counts, so 1.00 means the two never change apart.

Caveats for every column:

- Compare windows within one repository, or subsystems within it. No validated threshold separates healthy from accreted code across projects.
- Squash merges, rebases and history rewrites hide how work was done. A shallow clone truncates history; the script says when it sees one.
- Authorship says little: agents commit under human names, and humans paste agent output.
- A directory move shows as one bulk commit followed by changes under the new path.

## Structural measures the script cannot take

Use these where tools are already installed. A read-only audit installs nothing; mark a measure unavailable instead.

- **Dependents of each boundary.** Count who imports or calls it. Language tools give import graphs: `pydeps` for Python, `madge` for JavaScript and TypeScript, `go list -deps` for Go, `jdeps` for Java; a search for import statements works everywhere. Order the boundaries by dependents, because a cost in a widely used core is paid by everything above it.
- **Propagation cost.** From an import graph, the share of modules each module can reach through its dependencies, averaged over modules. High propagation cost means a change can reach much of the system. Compare it between subsystems or over time, not with other projects.
- **Complexity concentration.** The share of complexity that sits in high-complexity functions. One definition: weight each function by cyclomatic complexity times the square root of its lines, then take the share of that weight in functions with complexity above 10. `radon cc -j` (Python) and `lizard` (many languages) report the inputs.
- **Parameter growth.** Count the choices the system exposes: options, flags, configuration keys, environment variables, hooks and plugin points. Compare the count at a founding commit with the count now (`git grep -c <pattern> <commit>` against both, with a pattern for how this codebase declares them), then count how many values of each are actually used by consumers. Parameters that grow while used values stay at one are generalization without a consumer.
- **Duplicated decisions.** Clone detectors such as `jscpd` or PMD's CPD find copied blocks. A decision is often duplicated without copied text, so also search for the constant, condition or format string that encodes the rule.

## What not to count as simplification

Renames, reformatting, reordering imports, splitting a file without moving any decision, and replacing one helper with an identical one change no decision a maintainer must know. Report them as cleanup if at all, never as reduced complexity.
