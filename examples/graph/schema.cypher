CREATE CONSTRAINT product_id IF NOT EXISTS FOR (p:Product) REQUIRE p.id IS UNIQUE;
CREATE CONSTRAINT material_id IF NOT EXISTS FOR (m:Material) REQUIRE m.id IS UNIQUE;
MERGE (p:Product {id:'p1'}) SET p.color='black', p.price_minor=90000, p.currency='KRW'
MERGE (m:Material {id:'wool'}) MERGE (p)-[:MADE_OF]->(m);
MATCH (p:Product)-[:MADE_OF]->(m:Material)
WHERE p.color='black' AND p.currency='KRW' AND p.price_minor < 100000
RETURN p.id, m.id;
