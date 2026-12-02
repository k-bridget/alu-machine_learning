
-- Display the maximum temperature for each state, ordered alphabetically.
SELECT state, MAX(value) AS max_temp
FROM temperatures
GROUP BY state
ORDER BY state ASC;

