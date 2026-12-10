# Contextual Knowledge and Semantic Qualification
Source: Hogan et al., Knowledge Graphs, sections 3.1–3.3, chapter 4 and sections 7.1–7.1.3. OBM adaptation.

## Decision procedure
- Separate vocabulary meaning (semantic schema), required representation (validating schema), and patterns observed in data (emergent schema). An observed pattern is not automatically a mandatory rule. The existing closed-fields contract remains authoritative for serialization.
- For each concept define referent, identity criteria, context and lifecycle. Distinguish type, instance, role and record. Equal labels do not establish identity; different identifiers do not establish distinct entities. Require evidence before merging identities.
- For each material relation state direction, meaning, participants, applicability and whether inverse or transitive inference is justified. Do not infer ownership from custody, payment from invoicing, or authority from access.
- Qualify claims by time, jurisdiction, contract, source or organizational context when material. If a relationship has its own lifecycle or multiple participants, consider a relationship object only if the existing schema permits it; otherwise document the semantics in the evidence sidecar.
- Distinguish asserted, observed, inferred, proposed, disputed and unknown claims. A missing edge is not a negative fact. A rule that implies B from A does not imply A from B.
- Preserve conflicting source claims and their scopes. Record the inference premises and rule; do not promote statistical associations to logical entailments.

## Qualification
Review syntactic validity, semantic accuracy, timeliness and fitness for intended business questions separately. Check whether the graph answers each question through meaningful relations, not merely connected nodes. A valid graph can still contain a wrong but plausible relationship. Require source review for consequential claims. Use existing IDs and closed fields; do not add RDF, OWL, SHACL or graph database dependencies merely to express these distinctions.
