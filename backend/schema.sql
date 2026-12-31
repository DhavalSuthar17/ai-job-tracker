CREATE TABLE jobs (id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                   company TEXT NOT NULL,
                   role TEXT NOT NULL, 
                   status TEXT NOT NULL);


INSERT INTO jobs (company, role, status)
VALUES
    ('Tech Corp','Software Engineer','Applied'),
    ('Data Inc','Data Scientist','Interview Scheduled'),
    ('AI Solutions','Machine Learning Engineer','Offer Received');

SELECT * FROM jobs;
SELECT company, role FROM jobs;
SELECT * FROM jobs WHERE status = 'Applied';

CREATE TABLE interviews (id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                         job_id INTEGER NOT NULL REFERENCES jobs(id),
                         round TEXT NOT NULL,
                         interview_date DATE NOT NULL);
INSERT INTO interviews(job_id, round, interview_date)
VALUES
    (1,'HR','2026-12-01'),
    (1,'Technical','2026-12-05'),
    (2,'coding','2026-12-10');

SELECT * FROM interviews WHERE job_id = 1;