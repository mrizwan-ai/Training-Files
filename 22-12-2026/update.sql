-- SQL command to update the row in the table
-- update a single row
update patient 
set age=22
where patient_id =2;

-- update multiple rows in the table

update patient 
set age=23, gender='Male'
where patient_id =2;