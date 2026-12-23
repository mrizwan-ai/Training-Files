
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
```



## Output Screenshot 

![QUERY 1](ER_Diagram.png)
## Brief Explanation
To retrieve employee details along with their department names, I joined three tables because the required information was present across separate tables. The department_employee table acts as a linking table between the department and employee tables.

2. Calculate the average salary for each department.
3. Find the highest-paid employee in each department.
4. Calculate the number of employees in each department.
5. Identify departments with more than five employees.
6. Retrieve employees earning above the average salary using a subquery.