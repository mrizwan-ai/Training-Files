-- To sort the data, we use the command ORDER BY
-- Sort the patient data by AGE
select patient_id, patient_fname , age, gender 
from patient 
order by AGE
-- the above columns sorts by age in ascending order by default

-- Filtering and sorting the data together
-- Use of ORDER BY AND WHERE
-- sort the patient data in descending order of the age for all male patients

select * 
from patient 
where gender like 'Male'
order by age desc 