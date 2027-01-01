SELECT jobs.company,  interviews.round, interviews.interview_date
FROM jobs
JOIN interviews ON jobs.id = interviews.job_id;

SELECT jobs.company,  interviews.round, interviews.interview_date
FROM jobs
JOIN interviews ON jobs.id = interviews.job_id
WHERE jobs.company = 'Tech Corp'
ORDER BY interviews.interview_date;

SELECT interviews.id, jobs.company,  interviews.round, interviews.interview_date
FROM jobs
JOIN interviews ON jobs.id = interviews.job_id
WHERE interviews.interview_date > '2026-12-04';

SELECT jobs.company, interviews.round, interviews.interview_date
FROM jobs
LEFT JOIN interviews ON jobs.id = interviews.job_id
ORDER BY jobs.id;



SELECT jobs.company, jobs.role
FROM jobs
LEFT JOIN interviews ON jobs.id = interviews.job_id
WHERE interviews.job_id IS NULL
ORDER BY jobs.id;