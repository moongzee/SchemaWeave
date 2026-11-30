# Synthetic shopping example
CQ01: Find black jackets under 100000 KRW suitable for a declared occasion. CQ02: Find outerwear including subclasses. CQ03: Explain a recommendation and distinguish missing material data.

Concepts: Product, Brand, Category, Material, PurchaseEvent, CustomerPreference. Product has one brand in this synthetic scope; products may use multiple materials. Price and currency belong to an offer if multiple vendors or time-dependent prices exist. PurchaseEvent retains identity, time and quantity. Category membership is distinct from subclass inclusion.

Relational: product(id, brand_id, category_id), material(id), product_material(product_id, material_id), offer(id, product_id, amount, currency, valid_from, valid_to). Property graph: Product-[:HAS_BRAND]->Brand; Product-[:MADE_OF]->Material; Product-[:IN_CATEGORY]->Category. Ontology: Jacket rdfs:subClassOf Outerwear; synthetic p1 rdf:type Jacket. A reasoner can entail p1 rdf:type Outerwear. Wool alone does not entail suitability without a justified rule. Missing color is UNKNOWN, not black or not-black.

Fixtures: p1 black jacket 90000 KRW, occasion verified; p2 black jacket 120000; p3 unknown color 80000. CQ01 expected p1 only. CQ02 includes all three jackets. CQ03 requires evidence and explicit unknown. These are proposed domain tests, not executed database tests.
