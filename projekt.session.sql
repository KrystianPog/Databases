SELECT
    vehicle_sale.vehicle_id,
    vehicle_sale.price - vehicle_purchace.price as revenue,
    make,
    model,
    production_year,
    sale_date
FROM
    vehicle_sale
LEFT JOIN
    vehicle_purchace USING(vehicle_id)
JOIN
    vehicles USING(vehicle_id)
JOIN
    model USING(model_id)
JOIN
    make USING(make_id)
ORDER BY revenue DESC, sale_date DESC;