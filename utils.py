import matplotlib.pyplot as plt

def plot_toolpath(length, width, tool_dia):
    """
    Generates a 2D preview plot of the stock boundary and facing toolpath.
    """
    fig, ax = plt.subplots(figsize=(6, 4))
    
    # Draw stock boundary rectangle
    stock = plt.Rectangle((0, 0), length, width, fill=True, color='#e0e0e0', label='Stock Material')
    ax.add_patch(stock)
    
    # Draw toolpath perimeter boundary
    x_coords = [-tool_dia, length + tool_dia, length + tool_dia, -tool_dia, -tool_dia]
    y_coords = [-tool_dia, -tool_dia, width, width, -tool_dia]
    
    ax.plot(x_coords, y_coords, color='#ff4b4b', linestyle='--', linewidth=2, label='Tool Center Path')
    
    # Chart styling
    ax.set_aspect('equal')
    ax.set_title("2D Toolpath Boundary Preview", fontsize=12)
    ax.set_xlabel("X Axis (mm)")
    ax.set_ylabel("Y Axis (mm)")
    ax.legend(loc="upper right")
    ax.grid(True, linestyle=':', alpha=0.6)
    
    return fig