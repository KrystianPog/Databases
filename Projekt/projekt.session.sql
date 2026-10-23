SELECT
    DATE_FORMAT(repair_time, '%Y-%m') AS repair_month,
    SUM(amount)
FROM
    repairs
JOIN
    repair_payment USING (repair_id)
GROUP BY
    DATE_FORMAT(repair_time, '%Y-%m');

