def calculate_machining_cost(length, width, depth, stepdown, feed_rate, hourly_rate=50.0, material_cost_per_kg=5.0, density=2.7):
    """
    Calculates estimated machining time and overall job cost.
    density in g/cm^3 (default 2.7 for Aluminum)
    """
    if feed_rate <= 0 or stepdown <= 0:
        return 0.0, 0.0, 0.0

    num_passes = int(depth / stepdown) if stepdown > 0 else 1
    
    # Total cutting length per pass (approx perimeter facing)
    distance_per_pass = 2 * (length + width)
    total_cutting_distance_mm = distance_per_pass * num_passes
    
    # Machining time in minutes (feed_rate is in mm/min)
    cutting_time_min = total_cutting_distance_mm / feed_rate
    
    # Add 20% overhead for rapid moves and tool positioning
    total_time_min = cutting_time_min * 1.2
    total_time_hours = total_time_min / 60.0
    
    # Machine run cost
    machine_cost = total_time_hours * hourly_rate
    
    # Raw material mass calculation (Volume in cm^3 * Density in g/cm^3)
    volume_cm3 = (length * width * depth) / 1000.0
    mass_kg = (volume_cm3 * density) / 1000.0
    raw_material_cost = mass_kg * material_cost_per_kg
    
    total_cost = machine_cost + raw_material_cost
    
    return round(total_time_min, 2), round(raw_material_cost, 2), round(total_cost, 2)