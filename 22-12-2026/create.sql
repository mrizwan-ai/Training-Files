-- SQL COMMAND TO CREATE A TABLE 
create table PATIENT(
patient_id INTEGER  PRIMARY KEY GENERATED ALWAYS AS IDENTITY ,
patient_fname VARCHAR(15), 
patient_lname VARCHAR(15),  
phone_number BIGINT,
age INTEGER,
gender VARCHAR(10),
place TEXT,
is_returning_patient BOOL default FALSE,
registration_date DATE 
);