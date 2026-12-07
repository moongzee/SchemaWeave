<div align="center">

![SchemaWeave — From Data to Meaning](docs/assets/banner.svg)

![Development version](https://img.shields.io/badge/development-v0.6.0-0d9488) ![Status](https://img.shields.io/badge/status-experimental-orange) [![Stars](https://img.shields.io/github/stars/moongzee/SchemaWeave?style=social)](https://github.com/moongzee/SchemaWeave/stargazers)

# SchemaWeave
**From Data to Meaning.**

A domain-first data modeling and knowledge engineering skill for AI-assisted architecture.

[한국어](README.ko.md) · [Learn](docs/learning/README.md) · [Skill](SKILL.md) · [Roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md)

</div>

## Why SchemaWeave?
A schema represents data structure; a semantic model describes meaning, and an ontology can formalize domain knowledge. SchemaWeave connects these disciplines through reusable design guidance, an agent skill, synthetic exercises and executable examples. It is not a database, a standalone autonomous agent, or a complete reasoning engine.

**Design philosophy:** domain first, questions before technology, evidence before inference, validation before deployment.

## Who is it for?
Data engineers and architects reviewing schemas, knowledge engineers building graphs or ontologies, AI engineers designing retrieval and memory, and learners who want a practical progression from ERDs to knowledge graphs.

## What you get
| Area | Capability | Example |
|---|---|---|
| Relational | Identity, normalization, transactions | [SQLite schema](examples/relational/schema.sql) |
| Dimensional | Grain, facts, dimensions, SCD | [Guide](references/dimensional.md) |
| Graph | Nodes, edges, traversal and retrieval | [Cypher](examples/graph/schema.cypher) |
| Semantic | RDF, IRI, SPARQL | [Turtle](examples/semantic/catalog.ttl) |
| Ontology | OWL axioms, inference, SHACL | [Model](examples/ontology/model.ttl) |
| Agentic | Intent, constraints, memory, tools | [Memory](scripts/memory.py) |

## Architecture

![architecture](docs/assets/diagrams/architecture.svg)

The skill loads relevant references on demand. Its output is a design proposal with assumptions, alternatives, queries and validation evidence; human review remains necessary.

## Quick start
Read [SKILL.md](SKILL.md). On macOS/Linux with Git and a Codex installation supporting the user skill directory below, run:

```bash
mkdir -p "$HOME/Projects"
git clone https://github.com/moongzee/SchemaWeave.git "$HOME/Projects/SchemaWeave"
mkdir -p "$HOME/.agents/skills"
if [ ! -e "$HOME/.agents/skills/schemaweave" ] && [ ! -L "$HOME/.agents/skills/schemaweave" ]; then
  ln -s "$HOME/Projects/SchemaWeave" "$HOME/.agents/skills/schemaweave"
fi
```

If that directory is already occupied, inspect it rather than overwrite it. Confirm the supported skill search path for your Codex version in the [official skills documentation](https://developers.openai.com/codex/skills/). Start a new session if discovery does not refresh. Invoke:

```text
$schemaweave
Design a product catalog with historical offers and material taxonomy.
Define competency questions, compare relational and graph alternatives,
and produce a design record with validation cases.
```

For an existing clone, use `git -C "$HOME/Projects/SchemaWeave" pull --ff-only` after checking local changes. Other agents may read the skill and references directly; native integration is not guaranteed.

## Learning path
The first edition of the illustrated lessons is written in Korean with English technical terms. Read them sequentially or jump to a topic. Each includes a diagram, design decisions and exercises.
| Chapter | Lesson | Practice |
|---|---|---|
| 01 | [Data Modeling Foundations](docs/learning/01-foundations.md) | Conceptual models / CQ |
| 02 | [Entity-Relationship Modeling](docs/learning/er-modeling.md) | Chen / IE |
| 03 | [Identity & Relationship Design](docs/learning/identity-relationships.md) | Identity / participation |
| 04 | [ER-to-Relational Mapping](docs/learning/er-mapping.md) | Mapping rules |
| 05 | [Functional Dependency & Relational Theory](docs/learning/functional-dependency.md) | FD / closure |
| 06 | [Normalization](docs/learning/normalization.md) | 1NF–BCNF |
| 07 | [Lossless Decomposition & Model Validation](docs/learning/lossless-decomposition.md) | Lossless join |
| 08 | [Dimensional Modeling](docs/learning/02-relational.md) | Fact / dimension |
| 09 | [Graph Data Modeling](docs/learning/03-graph.md) | Cypher / traversal |
| 10 | [Semantic Data Modeling](docs/learning/04-semantic.md) | RDF / SPARQL |
| 11 | [Ontology Engineering](docs/learning/05-ontology.md) | OWL / SHACL |
| 12 | [Knowledge Graph Engineering](docs/learning/knowledge-graph.md) | Provenance / integration |
| 13 | [Agentic Memory & Knowledge Architecture](docs/learning/06-agentic.md) | Memory / tools |

[Learning index and primary references](docs/learning/README.md)

## Validate examples
Use Python 3.10+ in a disposable environment. The ontology requirements also install RDFLib. No production database is needed for the Python tests.

```bash
cd "$HOME/Projects/SchemaWeave"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ontology.txt
python scripts/validate.py
python -m unittest discover -s tests -v
```

The suite defines 24 unit tests. Missing optional dependencies can cause skips; check the output. SQLite tests do not prove PostgreSQL compatibility, Cypher requires a separate Neo4j integration run, OWL RL is not a complete DL reasoner. Full execution at this revision has not been independently verified.

## Repository layout

```text
SchemaWeave/
├── SKILL.md          # Agent workflow and reference routing
├── references/       # Design principles and technical patterns
├── docs/learning/    # Illustrated lessons and exercises
├── docs/assets/      # Original diagrams and branding
├── examples/         # Synthetic SQL, Cypher, RDF, OWL and memory fixtures
├── scripts/          # Integrity, retrieval and memory helpers
├── tests/            # Unit and semantic tests
├── templates/        # Design record and ADR
├── ROADMAP.md
└── CHANGELOG.md
```

## Roadmap and status
Development version 0.6.0 covers foundation through agentic knowledge. Next: evaluation harness, automated model generation, specialist agents and a validated framework. See [roadmap](ROADMAP.md) and [changelog](CHANGELOG.md). Version labels are development milestones, not a promise of production readiness or published release tags.

## Contributing
Report incorrect semantics, broken examples, missing tests or translation improvements through issues and pull requests. Include a minimal synthetic reproduction, rationale, primary references and expected vs actual results. See [CONTRIBUTING.md](CONTRIBUTING.md). Never submit proprietary data or credentials.

## License and attribution
A license has not yet been selected. Public visibility does not itself grant permission to redistribute or modify this project. Consult the maintainer before reuse beyond applicable rights. All examples are synthetic; no employer-specific materials are included. Documentation layout is inspired by [System Design Primer](https://github.com/donnemartin/system-design-primer), [ML for Beginners](https://github.com/microsoft/ML-For-Beginners) and [Mermaid](https://github.com/mermaid-js/mermaid), without copying their materials.
