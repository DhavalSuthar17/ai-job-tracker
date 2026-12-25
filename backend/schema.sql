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
