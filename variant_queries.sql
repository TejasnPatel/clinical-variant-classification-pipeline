-- Count variants by gene
SELECT gene, COUNT(*) 
FROM variants
GROUP BY gene;

-- Pathogenic variants only
SELECT *
FROM variants
WHERE classification = 'Pathogenic';