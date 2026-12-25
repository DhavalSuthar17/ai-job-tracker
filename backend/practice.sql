SELECT * FROM jobs WHERE company = 'Tech Corp';
UPDATE jobs SET status = 'Interview Scheduled' WHERE company = 'Tech Corp';

INSERT INTO jobs (company, role, status)
VALUES ('Google', 'SWE', 'Applied');

DELETE FROM jobs WHERE id = 4;

SELECT * FROM jobs ORDER BY id;