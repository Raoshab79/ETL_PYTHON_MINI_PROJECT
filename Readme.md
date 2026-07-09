CREATE DATABASE employee_etl;
USE employee_kpi;
CREATE TABLE employees(
    id INT PRIMAR KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    old_salary DECIMAL(10,2),
    increment DECIMAL(10,2),
    new_salary DECIMAL(10,2),
    Rating INT,
    email VARCHAR(!00)
);
CREATE TABLE employee_kpi(
    total_records INT,
    valid_records INT,
    invalid_records INT,
    duplicate_records INT,
    high_performance DECIMAL(10,2),
    total_increment DECIMAL(10,2), 
    average_increment DECIMAL(10,2),
    highest_salary DECIMAL(10,2),
    lowest_salary DECIMAL(10,2)
)