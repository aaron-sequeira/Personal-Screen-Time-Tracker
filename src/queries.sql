
-- 1. Display all records
SELECT *
FROM screen_time;


-- 2. Display records in date order
SELECT *
FROM screen_time
ORDER BY date;


-- 3. Find days with more than 600 minutes of screen time
SELECT date, screen_time_min
FROM screen_time
WHERE screen_time_min > 600;


-- 4. Calculate average screen time
SELECT AVG(screen_time_min) AS average_screen_time
FROM screen_time;


-- 5. Count weekday and weekend records
SELECT day_type, COUNT(*) AS total_days
FROM screen_time
GROUP BY day_type;


-- 6. Find the highest screen-time day
SELECT date, screen_time_min
FROM screen_time
ORDER BY screen_time_min DESC
LIMIT 1;


-- 7. Compare average screen time by day type
SELECT day_type, AVG(screen_time_min) AS average_screen_time
FROM screen_time
GROUP BY day_type;
