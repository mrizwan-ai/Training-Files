-- LIMIT : The LIMIT clause restricts the number of rows returned by a query.
-- Below rows return the first 15 rows 
select * from patient  
limit 15;


-- DISTINCT: Used to retrieve unique values from a column or combination of columns, eliminating duplicate rows from the result.
-- retrives the unique gender and age from the patient data
SELECT DISTINCT gender, age
FROM patient;

