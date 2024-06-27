SELECT
    SUM(vehicle_sale.price - vehicle_purchace.price) as revenue,
    make
FROM
    vehicle_sale
LEFT JOIN
    vehicle_purchace USING(vehicle_id)
JOIN
    vehicles USING(vehicle_id)
JOIN
    make USING(make_id)
GROUP BY make
ORDER BY revenue DESC;