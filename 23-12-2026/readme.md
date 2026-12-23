
# Practical Assignment

To better understand the the database structure and table relationships we can generate the ER diagram from DBeaver. Below is attached diagram for the database employees

![ER Diagram](ER_Diagram.png)

1. Retrieve employee details along with their department names.
## Query : 

```sql
select d.id,d.dept_name,de.employee_id , e.first_name,e.last_name from department d 
inner join department_employee de 
on d.id=de.department_id
inner join employee e
on e.id=de.employee_id
WHERE de.to_date = '9999-01-01';

```



## Output Screenshot 

![QUERY 1](Q1.png)
## Brief Explanation
To retrieve employee details along with their department names, I joined three tables because the required information was present across separate tables. The department_employee table acts as a linking table between the department and employee tables.

2. Calculate the average salary for each department.

## Query : 

```sql

select d.dept_name, AVG(s.amount) as Avg_salary  from department_employee de
inner join salary s 
on s.employee_id=de.employee_id 
inner join department d 
on de.department_id=d.id
where de.to_date = '9999-01-01'
and s.to_date = '9999-01-01'
group by d.dept_name 



```
## Output Screenshot 

![QUERY 2](Q2.png)
## Brief Explanation
To calculate the average salary for each department. I had first utilized inner join of three tables . Using join we get the complete data to filter/grouped on. This data was then grouped based on the department name and an aggregate function AVG() was used find the average.

3. Find the highest-paid employee in each department.

## Query : 

```sql

```



## Output Screenshot 

![QUERY 3](Q3.png)
## Brief Explanation


4. Calculate the number of employees in each department.

## Query : 

```sql
select  d.dept_name,count(de.employee_id) as total_employees from department d 
inner join department_employee de 
on de.department_id= d.id
where de.to_date = '9999-01-01'
group by (dept_name )

```

## Output Screenshot 

![QUERY 4](Q4.png)
## Brief Explanation
To find the number of employees in each department we would need to perform inner join of the table department_employee and department data. Then we would need to group the the data by department , followed by which we would need to perform count operation. 

5. Identify departments with more than five employees.
## Query : 

```sql
select  d.dept_name,count(de.employee_id) as total_employees from department d 
inner join department_employee de 
on de.department_id= d.id
WHERE de.to_date = '9999-01-01'
group by (dept_name )
having count(de.employee_id)>5
```



## Output Screenshot 

![QUERY 5](Q5.png)
## Brief Explanation

This query follows the similar process of the earlier query . The major difference is that we are using the clause HAVING to filter the grouped data. Here we want to filter based on the grouped data to show retreive the department with more than 5 employees

6. Retrieve employees earning above the average salary using a subquery.

## Query : 

```sql
select e.first_name ,e.last_name ,s.amount from employee e
inner join salary s 
on e.id=s.employee_id
where s.to_date  = '9999-01-01' and s.amount > (select avg(s.amount) from salary s where s.to_date  = '9999-01-01')


```
## Output Screenshot 

![QUERY 6](Q6.png)

## Brief Explanation
To retrieve the employees earning above the average salary we would first need to join the employee and the salary table. This query then uses subquery in which the inner query find the avg salary and the outer query compares all the employee salary with the average salary returned by the inner query. 



***In all the queries the row to_date = '9999-01-01' was used the latest/current records. The tables contain historical records too, so this condition avoids including old salaries or previous department assignments in the analysis. An employee can have multiple salary revisions and may have worked in different departments over time. The to_date = '9999-01-01' identifies the latest/current record, so that only we can consider the employee's current salary and department. ***