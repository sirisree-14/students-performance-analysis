SELECT AVG(marks) FROM students;

SELECT name, marks 
FROM students 
ORDER BY marks DESC
LIMIT 1;

SELECT subject, AVG(marks) 
FROM students
GROUP BY subject;