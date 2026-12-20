-- 1. Display all traffic records
SELECT * FROM traffic;

-- 2. Count total traffic records
SELECT COUNT(*) AS total_traffic_records
FROM traffic;

-- 3. Calculate average traffic
SELECT AVG("Total") AS average_traffic
FROM traffic;

-- 4. Count traffic records by situation
SELECT "Traffic Situation",
       COUNT(*) AS total
FROM traffic
GROUP BY "Traffic Situation";

-- 5. Find maximum traffic
SELECT MAX("Total") AS maximum_traffic
FROM traffic;

-- 6. Find minimum traffic
SELECT MIN("Total") AS minimum_traffic
FROM traffic;


-- 1. Display all grievance records
SELECT * FROM grievances;

-- 2. Count total grievance records
SELECT COUNT(*) AS total_grievances
FROM grievances;

-- 3. Count grievances by category
SELECT "Category",
       COUNT(*) AS total
FROM grievances
GROUP BY "Category";

-- 4. Find the most common grievance category
SELECT "Category",
       COUNT(*) AS total
FROM grievances
GROUP BY "Category"
ORDER BY total DESC
LIMIT 1;