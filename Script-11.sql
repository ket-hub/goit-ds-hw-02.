SELECT title 
FROM tasks 
WHERE user_id = (
    SELECT user_id
    FROM tasks
    WHERE status_id = 1
);



UPDATE tasks SET status_id = 2 WHERE id = 1;

SELECT id, title, status_id
FROM tasks
WHERE id = 1;

SELECT id, fullname 
FROM users
WHERE id NOT IN(
    SELECT user_id
    FROM tasks
);

INSERT INTO tasks (id, title, description, status_id, user_id)
VALUES (51, 'Say hello', 'Hello world', 1, 18);

SELECT id, title
FROM tasks 
WHERE status_id <> 3;

DELETE FROM tasks WHERE id = 5;

SELECT id, title, description, status_id, user_id
FROM tasks;

SELECT id, fullname, email
FROM users 
WHERE email LIKE '%example.org';

UPDATE users 
SET fullname = 'Oscar Fusia'
WHERE id = 3;

SELECT id, fullname, email
FROM users;

SELECT status_id, COUNT(*) AS task_count
FROM tasks
GROUP BY status_id;

SELECT tasks.id, tasks.title, users.email
FROM tasks
LEFT JOIN users
    ON tasks.email = users.email
WHERE users.email LIKE '%@example.com';

SELECT id, title, description
FROM tasks 
WHERE description IS NULL
   OR description = '';

SELECT users.id, users.fullname, tasks.title, tasks.status_id
FROM users
INNER JOIN tasks
    ON users.id = tasks.user_id
WHERE tasks.status_id = 2;

SELECT users.id, users.fullname, COUNT(tasks.id) AS task_count
FROM users
LEFT JOIN tasks
    ON users.id = tasks.user_id
GROUP BY users.id, users.fullname;
    


 




