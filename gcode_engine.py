def generate_facing_gcode(length, width, depth, stepdown, feed_rate, spindle_speed, tool_dia):
    """
    Generates G-code for a standard rectangular facing toolpath.
    """
    gcode = []
    
    # Program Header
    gcode.append("%")
    gcode.append("O1001 (FACING OPERATION)")
    gcode.append("G21 (Metric units)")
    gcode.append("G90 (Absolute positioning)")
    gcode.append(f"M03 S{spindle_speed} (Spindle ON Clockwise)")
    gcode.append("G00 Z10.0 (Safe Z height)")
    
    # Calculate passes
    num_passes = int(depth / stepdown) if stepdown > 0 else 1
    actual_stepdown = depth / num_passes
    
    current_z = 0.0
    
    # Generate toolpath layers
    for i in range(num_passes):
        current_z -= actual_stepdown
        gcode.append(f"\n(Pass {i+1} - Z Depth: {current_z:.2f}mm)")
        
        # Position tool outside work surface
        gcode.append(f"G00 X{-tool_dia} Y{-tool_dia}")
        gcode.append(f"G00 Z{current_z:.2f}")
        
        # Cutting pass along length
        gcode.append(f"G01 X{length + tool_dia} Y0 F{feed_rate}")
        gcode.append(f"G01 Y{width}")
        gcode.append(f"G01 X{-tool_dia}")
        gcode.append(f"G01 Y0")
    
    # Program Footer
    gcode.append("\n(Footer)")
    gcode.append("G00 Z20.0 (Retract Z)")
    gcode.append("M05 (Spindle Stop)")
    gcode.append("M30 (End of Program)")
    gcode.append("%")
    
    return "\n".join(gcode)