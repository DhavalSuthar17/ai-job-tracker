SELECT * FROM jobs WHERE id = 1;
UPDATE jobs SET status = 'Interview Scheduled' WHERE id = 1;

INSERT INTO jobs (company, role, status)
VALUES ('Google', 'SWE', 'Applied');

SELECT * FROM jobs WHERE id = 4;
DELETE FROM jobs WHERE id = 4;

SELECT * FROM jobs ORDER BY id;