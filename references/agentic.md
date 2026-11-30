# Agentic modeling patterns (candidate methodology)
These are general engineering patterns for evaluation, not claims about any employer's implementation.

Separate domain knowledge, user state and operational knowledge. Model explicit user preferences, hard constraints, soft preferences, goals, context, timestamps, scope, provenance and revocation. Do not treat inferred preference as explicit user fact. Resolve conflicts with recency, scope and source authority; distinguish unknown from negative. Do not retain unnecessary personal data. Separate session memory from durable memory; test correction, expiry, deletion and cross-session leakage.

Retrieval: classify intent, normalize constraints to typed vocabulary, map aliases and taxonomy, apply verified hard constraints, retrieve candidates through lexical/dense/graph channels as warranted, rank and attach source evidence. Unknown attributes must not be presented as confirmed matches. Evaluate against a baseline and ablate each component; report constraint satisfaction, retrieval recall, unsupported claims, unknown rate, latency and cost on held-out synthetic or authorized data. Separate development and independent evaluation sets.

Operational ontology: Skill, Tool, Capability, Intent, Dependency, Precondition, Postcondition, FailureState, permissions and execution status. Knowledge of a capability is not authorization or proof of execution. Confirm runtime state and tool results. Do not execute destructive actions without appropriate authorization. Version skills and rules; record evaluation evidence before promotion.
