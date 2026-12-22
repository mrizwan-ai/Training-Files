-- to filter the tabular data we use the keyword WHERE . This can be used with SELECT, UPDATE and DELETE

-- filter using comparision operator (<,=,>)
-- filter patients whose age is greater than 30
select * from patient 
where age > 30

-- filter based on string condition
-- filter female patients from the table
select * from patient 
where gender='Female'

-- filter based on multiple conditions
-- filter female patients who are less 25 years old
select * from patient 
where gender='Female' and age<25





