-- Create second_table and insert values.

CREATE TABLE IF NOT EXISTS second_table(
	id INT
	name VARCHAR(256)
	score INT
);

INSERT INTO second_table (int, name, score)
VALUES ((1, "Bob", 14), (2, "Roy", 3), (3, "John", 10), (4, "Bryan", 8));

SELECT score, name
FROM second_table
WHERE score >= 10
ORDER BY score DESC;

