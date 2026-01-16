-- total row check
SELECT COUNT(*) FROM sales_transactions;

-- Data range check
SELECT MIN(transaction_date),Max(transaction_date) FROM sales_transactions;


-- monthly sales trend
SELECT DATE_TRUNC('month',transaction_date)AS month,
SUM(total_amount)AS total_sales
FROM sales_transactions
GROUP BY month
ORDER BY month;

-- Top 5 Branches by Sales
SELECT branch_id,SUM(total_amount)AS total_sales
FROM sales_transactions
GROUP BY branch_id
ORDER BY total_sales DESC LIMIT 5;

-- Top 10 Products
SELECT p.product_name,SUM(s.total_amount)AS sales
FROM sales_transactions s
JOIN products p ON s.product_id=p.product_id
GROUP BY p.product_name
ORDER BY sales DESC LIMIT 10;

--Payment-wise sales contribution
SELECT p.payment_method,
SUM(s.total_amount)AS total_sales
FROM sales_transactions s
JOIN payments p ON s.payment_id = p.payment_id
GROUP BY payment_method
ORDER BY total_sales;


-- Average bill value
SELECT 
SUM(total_amount)/COUNT(transaction_id) AS avg_bill_value
FROM sales_transactions;

select * from employees;

-- Best Performing Employees
SELECT e.employee_name,SUM(s.total_amount)AS sales
FROM sales_transactions s
JOIN employees e ON s.employee_id=e.employee_id
GROUP BY employee_name
ORDER BY sales DESC;


