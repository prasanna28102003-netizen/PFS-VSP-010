USE DA10;
SHOW TABLES;

CREATE TABLE EMPLOYEES(
EMP_ID INT,
EMP_NAME VARCHAR(50) NOT NULL,
SALARY DECIMAL(10,2)
);

DESC EMPLOYEES;
INSERT INTO EMPLOYEES(EMP_ID,SALARY)VALUES(110,60000); --- > INVALID
INSERT INTO EMPLOYEES(EMP_ID,EMP_NAME,SALARY) VALUES(101,'MAR',10000);
INSERT INTO EMPLOYEES(EMP_ID,EMP_NAME,SALARY) VALUES(210,'PRASHU',20000);


CREATE TABLE STUDENTS(
STUDENT_ID INT UNIQUE,
EMAIL VARCHAR(100),
NAME VARCHAR(30));

INSERT INTO STUDENTS VALUES(101,'PRASHU@CODEGNAN','PRASHU');
INSERT INTO STUDENTS VALUES(102,'MAR@CODEGNAN','MAR');
INSERT INTO STUDENTS(EMAIL,NAME) VALUES('PRASHU@CODEGNAN','PRASHU');
SELECT*FROM STUDENTS;
INSERT INTO STUDENTS(EMAIL,NAME) VALUES('CHINNU@CODEGNAN','CHINNU');

create table products(
product_id int primary key,
product_name varchar(50),
price decimal(10,2)
);
insert into products values(1,'laptop',650000);
insert into products values(1,'tv',350000);
insert into products(product_name,price)values('headphones',40000);

create tables students1(
sid int,
sname varchar(30),
marks int,
semail varchar(30),
primary key(Sid,semail)
);

insert into students(sid,semail,sname,marks) values(111,'sunny@codegnan','sunny',70);
insert into students(sid,semail,sname,marks) values(111,'bunny@codegnan','bunny',80);
select*from students1;
insert into students(sid,semail,sname,marks) values(222,'sunny@codegnan','sunny',90);
insert into students(sid,semail,sname,marks) values(111,'sunny@codegnan','sunny',70);


create table customers(
customer_id int primary key,
customer_name varchar(30),
city varchar(50) default 'hyd');
insert into customers values(105,'ramu','vizag');
select*from customers;
insert into customers(customer_id,customer_name) values(102,'chinnu');

CREATE TABLE EXAMS(
STUDENT_ID INT,
MARKS INT CHECK(MARKS BETWEEN 0 AND 100)
);

INSERT INTO EXAMS VALUES(101,90);
INSERT INTO EXAMS VALUES(103,200);

drop database da10;
create database da10;
use da10;

------ parent table
create table departments(
dept_id int primary ket,
dept_name varchar(50)
);

----- child table
create table employees(
emp_id int primary key,
emp_name varchar(30),
dept_id int,
foreign key(dept_id) references departments(dept_id));
insert into departments values(1,'hr'),(2,'admin'),(3,'sales'),(4,'it');
insert into employees values(101,'prashu',3),(103,'devi',1);

delete from departments where dept_id=3;
delete from employees where dept_id=1;
delete from employees where dept_id=2;