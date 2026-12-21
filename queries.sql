-- queries.sql  |  Database: devices.db  |  Table: devices
-- Each query answers a question lab staff might ask.

-- Q1: Which devices need repair, and who has them?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- Q2: How many devices of each type do we have?
SELECT device_type, COUNT(*) AS total
FROM devices
GROUP BY device_type
ORDER BY total DESC, device_type;

-- Q3: How many devices are in each status (Active, Repair, Spare)?
SELECT status, COUNT(*) AS total
FROM devices
GROUP BY status
ORDER BY total DESC, status;
