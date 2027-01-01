SELECT status, COUNT(*) AS jobs
FROM jobs
GROUP BY status
ORDER BY jobs DESC;



SELECT jobs.company, COUNT(interviews.id) AS interviews
FROM jobs
LEFT JOIN interviews ON jobs.id = interviews.job_id
GROUP BY jobs.id
ORDER BY interviews DESC;
