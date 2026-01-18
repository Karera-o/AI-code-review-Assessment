def average_valid_measurements(values: list[int | float | None]) -> float:
    """
    Calculate the average of valid numerical measurements, ignoring None values.
    
    Args:
        values: List of measurements where each value can be:
            - int or float (valid measurement)
            - None (missing/invalid measurement to ignore)
            
    Returns:
        float: Average of all valid (non-None) numerical measurements
        
    Raises:
        TypeError: If values is not a list
        ValueError: If values list is empty or contains no valid measurements
        ValueError: If values contain non-numeric, non-None types that cannot be converted to float
    """
    if not isinstance(values, list):
        raise TypeError("values must be a list")
    
    if not values:
        raise ValueError("Values list cannot be empty")
    
    total = 0.0
    valid_measurement_count = 0
    
    for value in values:
        if value is not None:
            try:
                numeric_value = float(value)
                total += numeric_value
                valid_measurement_count += 1
            except (ValueError, TypeError) as e:
                raise ValueError(f"Cannot convert value {value!r} to float: {e}")
    
    if valid_measurement_count == 0:
        raise ValueError("No valid measurements found (all values are None)")
    
    return total / valid_measurement_count
