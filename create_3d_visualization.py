#!/usr/bin/env python3
"""
3D Visualization of Living Room-Kitchen Space
Based on architectural specifications
"""

import plotly.graph_objects as go
import numpy as np

# Dimensions in meters
WALL_1_LENGTH = 4.62  # Upper left wall with window and French door
WALL_2_LENGTH = 3.02  # Wall right of French door with 75cm door
DOOR_WIDTH = 0.75
RECESS_WIDTH = 1.64  # Dining area recess
RECESS_DEPTH = 1.90
WALL_3_LENGTH = 7.33  # Wall left of French door with two windows
WINDOW_WIDTH = 1.25
ISLAND_LENGTH = 3.70  # Kitchen island
ISLAND_WIDTH = 1.0
KITCHEN_WALL_LENGTH = 4.5
ROOM_HEIGHT = 2.7
WALL_THICKNESS = 0.2

def create_wall_vertical(x, y, z, length, height, thickness=0.2, color='#D3D3D3', opacity=0.9):
    """Create a vertical wall (along Y axis)"""
    return go.Mesh3d(
        x=[x, x+thickness, x+thickness, x, x, x+thickness, x+thickness, x],
        y=[y, y, y+length, y+length, y, y, y+length, y+length],
        z=[z, z, z, z, z+height, z+height, z+height, z+height],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color=color,
        opacity=opacity,
        name='Wall',
        showlegend=False
    )

def create_wall_horizontal(x, y, z, length, height, thickness=0.2, color='#D3D3D3', opacity=0.9):
    """Create a horizontal wall (along X axis)"""
    return go.Mesh3d(
        x=[x, x+length, x+length, x, x, x+length, x+length, x],
        y=[y, y, y+thickness, y+thickness, y, y, y+thickness, y+thickness],
        z=[z, z, z, z, z+height, z+height, z+height, z+height],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color=color,
        opacity=opacity,
        name='Wall',
        showlegend=False
    )

def create_window_opening(x, y, z, width, height, wall_thickness=0.2):
    """Create a window opening in a wall"""
    return go.Mesh3d(
        x=[x, x+wall_thickness, x+wall_thickness, x, x, x+wall_thickness, x+wall_thickness, x],
        y=[y-width/2, y-width/2, y+width/2, y+width/2, y-width/2, y-width/2, y+width/2, y+width/2],
        z=[z, z, z, z, z+height, z+height, z+height, z+height],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color='#87CEEB',
        opacity=0.4,
        name='Window',
        showlegend=False
    )

def create_door_opening(x, y, z, width, height, wall_thickness=0.2):
    """Create a door opening"""
    return go.Mesh3d(
        x=[x, x+wall_thickness, x+wall_thickness, x, x, x+wall_thickness, x+wall_thickness, x],
        y=[y-width/2, y-width/2, y+width/2, y+width/2, y-width/2, y-width/2, y+width/2, y+width/2],
        z=[z, z, z, z, z+height, z+height, z+height, z+height],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color='#8B4513',
        opacity=0.5,
        name='Door',
        showlegend=False
    )

def create_kitchen_island(x, y, z, length, width, height=0.9):
    """Create kitchen island with counter"""
    return go.Mesh3d(
        x=[x, x+length, x+length, x, x, x+length, x+length, x],
        y=[y, y, y+width, y+width, y, y, y+width, y+width],
        z=[z, z, z, z, z+height, z+height, z+height, z+height],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color='#8B7355',
        opacity=0.95,
        name='Kitchen Island',
        showlegend=True
    )

def create_stove(x, y, z, size=0.6):
    """Create stove on island"""
    return go.Mesh3d(
        x=[x, x+size, x+size, x, x, x+size, x+size, x],
        y=[y, y, y+size, y+size, y, y, y+size, y+size],
        z=[z, z, z, z, z+0.1, z+0.1, z+0.1, z+0.1],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color='#2C2C2C',
        opacity=0.9,
        name='Stove',
        showlegend=True
    )

def create_kitchen_cabinet(x, y, z, length, width, height=0.9):
    """Create kitchen cabinet"""
    return go.Mesh3d(
        x=[x, x+length, x+length, x, x, x+length, x+length, x],
        y=[y, y, y+width, y+width, y, y, y+width, y+width],
        z=[z, z, z, z, z+height, z+height, z+height, z+height],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color='#4A4A4A',
        opacity=0.95,
        name='Kitchen Cabinet',
        showlegend=True
    )

def create_stone_counter(x, y, z, length, width, height=0.9):
    """Create stone counter with sink"""
    return go.Mesh3d(
        x=[x, x+length, x+length, x, x, x+length, x+length, x],
        y=[y, y, y+width, y+width, y, y, y+width, y+width],
        z=[z, z, z, z, z+height, z+height, z+height, z+height],
        i=[0, 0, 0, 0, 4, 4, 7, 7],
        j=[1, 2, 3, 1, 5, 6, 4, 5],
        k=[2, 3, 0, 3, 6, 7, 5, 6],
        color='#C0C0C0',
        opacity=0.95,
        name='Stone Counter with Sink',
        showlegend=True
    )

def create_dining_table(x, y, z, diameter=1.2, height=0.75):
    """Create round dining table"""
    theta = np.linspace(0, 2*np.pi, 40)
    radius = diameter / 2
    
    # Create table top (cylinder)
    x_top = np.tile(x + radius * np.cos(theta), 2)
    y_top = np.tile(y + radius * np.sin(theta), 2)
    z_top = np.concatenate([np.full(40, z+height), np.full(40, z+height-0.05)])
    
    # Create table base
    x_base = np.tile(x + 0.1 * np.cos(theta), 2)
    y_base = np.tile(y + 0.1 * np.sin(theta), 2)
    z_base = np.concatenate([np.full(40, z+height-0.05), np.full(40, z)])
    
    # Combine
    x_all = np.concatenate([x_top, x_base])
    y_all = np.concatenate([y_top, y_base])
    z_all = np.concatenate([z_top, z_base])
    
    return go.Mesh3d(
        x=x_all,
        y=y_all,
        z=z_all,
        color='#D4AF37',
        opacity=0.9,
        name='Round Dining Table',
        showlegend=True
    )

def create_floor(x_min, x_max, y_min, y_max, z=0):
    """Create floor"""
    return go.Mesh3d(
        x=[x_min, x_max, x_max, x_min],
        y=[y_min, y_min, y_max, y_max],
        z=[z, z, z, z],
        color='#F5F5F5',
        opacity=0.8,
        name='Floor',
        showlegend=False
    )

def main():
    fig = go.Figure()
    
    # Coordinate system: X (left-right), Y (front-back), Z (up)
    # Origin at bottom-left-back corner
    
    # Floor
    floor_x_min, floor_x_max = -1, 10
    floor_y_min, floor_y_max = -1, 10
    fig.add_trace(create_floor(floor_x_min, floor_x_max, floor_y_min, floor_y_max))
    
    # Layout based on description:
    # Upper left: Wall 1 (4.62m) with window and French door
    # This wall runs along Y axis (front to back)
    wall1_x = 0
    wall1_y_start = 0
    wall1_length = WALL_1_LENGTH
    
    # Window in wall 1 (positioned in upper part)
    window1_y = wall1_y_start + 1.5
    window1_z = 0.9
    window1_height = 1.2
    
    # French door (right side of wall 1, near the end)
    french_door_y = wall1_y_start + WALL_1_LENGTH - 1.2
    french_door_width = 1.0
    french_door_height = 2.1
    french_door_z = 0
    
    # Wall 2: Right of French door (3.02m) with 75cm door at bottom
    wall2_x = 0
    wall2_y_start = wall1_y_start + WALL_1_LENGTH
    wall2_length = WALL_2_LENGTH
    
    # Door in wall 2 (75cm, at bottom part)
    door2_y = wall2_y_start + 0.2
    door2_width = DOOR_WIDTH
    door2_height = 2.1
    door2_z = 0
    
    # Recess: 1.64m x 1.90m for dining area (extends inward from wall 2)
    recess_x = wall2_x + WALL_THICKNESS
    recess_y = wall2_y_start
    recess_width = RECESS_WIDTH
    recess_depth = RECESS_DEPTH
    
    # Dining table in recess (centered)
    table_x = recess_x + recess_width / 2
    table_y = recess_y + recess_depth / 2
    
    # Wall 3: Left of French door (7.33m) with two windows
    # This extends to the left (negative Y direction)
    wall3_x = 0
    wall3_y_start = wall1_y_start - WALL_3_LENGTH
    wall3_length = WALL_3_LENGTH
    
    # Two windows in wall 3 (1.25m each)
    window3_1_y = wall3_y_start + 2.0
    window3_1_z = 0.9
    window3_1_height = 1.2
    
    window3_2_y = wall3_y_start + 4.5
    window3_2_z = 0.9
    window3_2_height = 1.2
    
    # Kitchen island: 3.70m x 1m, near second window (from above)
    # Positioned parallel to wall 3, offset inward
    island_x = 1.5  # Offset from wall
    island_y = window3_2_y + 0.5  # Near second window
    island_length = ISLAND_LENGTH
    island_width = ISLAND_WIDTH
    
    # Stove on left side of island
    stove_x = island_x
    stove_y = island_y + island_width / 2 - 0.3
    
    # Kitchen wall: 4.5m, below island, with cabinets and sink
    kitchen_wall_x = 0
    kitchen_wall_y = island_y - 2.5  # Below island
    kitchen_wall_length = KITCHEN_WALL_LENGTH
    
    # Kitchen cabinets (wall-to-wall, 4.5m total)
    # Left section
    left_cabinet_x = kitchen_wall_x + WALL_THICKNESS
    left_cabinet_y = kitchen_wall_y
    left_cabinet_length = (KITCHEN_WALL_LENGTH - 1.2) / 2  # Leave space for sink
    left_cabinet_width = 0.6
    
    # Right section
    right_cabinet_x = left_cabinet_x + left_cabinet_length + 1.2
    right_cabinet_y = kitchen_wall_y
    right_cabinet_length = left_cabinet_length
    
    # Stone counter with sink (in middle, 1.2m)
    sink_x = left_cabinet_x + left_cabinet_length
    sink_y = kitchen_wall_y
    sink_length = 1.2
    sink_width = 0.6
    
    # Add all elements
    # Walls
    fig.add_trace(create_wall_vertical(wall1_x, wall1_y_start, 0, wall1_length, ROOM_HEIGHT))
    fig.add_trace(create_wall_vertical(wall2_x, wall2_y_start, 0, wall2_length, ROOM_HEIGHT))
    fig.add_trace(create_wall_vertical(wall3_x, wall3_y_start, 0, wall3_length, ROOM_HEIGHT))
    fig.add_trace(create_wall_vertical(kitchen_wall_x, kitchen_wall_y, 0, kitchen_wall_length, ROOM_HEIGHT))
    
    # Windows
    fig.add_trace(create_window_opening(wall1_x, window1_y, window1_z, WINDOW_WIDTH, window1_height))
    fig.add_trace(create_window_opening(wall3_x, window3_1_y, window3_1_z, WINDOW_WIDTH, window3_1_height))
    fig.add_trace(create_window_opening(wall3_x, window3_2_y, window3_2_z, WINDOW_WIDTH, window3_2_height))
    
    # French door
    fig.add_trace(create_door_opening(wall1_x, french_door_y, french_door_z, french_door_width, french_door_height))
    
    # Door in wall 2
    fig.add_trace(create_door_opening(wall2_x, door2_y, door2_z, door2_width, door2_height))
    
    # Kitchen island
    fig.add_trace(create_kitchen_island(island_x, island_y, 0, island_length, island_width))
    
    # Stove on island
    fig.add_trace(create_stove(stove_x, stove_y, 0.9))
    
    # Kitchen cabinets
    fig.add_trace(create_kitchen_cabinet(left_cabinet_x, left_cabinet_y, 0, left_cabinet_length, left_cabinet_width))
    fig.add_trace(create_kitchen_cabinet(right_cabinet_x, right_cabinet_y, 0, right_cabinet_length, left_cabinet_width))
    
    # Stone counter with sink
    fig.add_trace(create_stone_counter(sink_x, sink_y, 0, sink_length, sink_width))
    
    # Dining table
    fig.add_trace(create_dining_table(table_x, table_y, 0))
    
    # Set layout
    fig.update_layout(
        title={
            'text': 'הדמיה תלת מימדית - חלל סלון מטבח<br>3D Visualization - Living Room-Kitchen Space',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18}
        },
        scene=dict(
            xaxis=dict(title='X (מטר)', range=[-1, 10], showgrid=True, gridcolor='lightgray'),
            yaxis=dict(title='Y (מטר)', range=[-8, 8], showgrid=True, gridcolor='lightgray'),
            zaxis=dict(title='Z (מטר)', range=[0, 3.5], showgrid=True, gridcolor='lightgray'),
            aspectmode='manual',
            aspectratio=dict(x=1, y=1, z=0.4),
            camera=dict(
                eye=dict(x=2.5, y=2.5, z=1.8),
                center=dict(x=2, y=2, z=0),
                up=dict(x=0, y=0, z=1)
            ),
            bgcolor='white'
        ),
        width=1400,
        height=900,
        legend=dict(x=0.02, y=0.98, bgcolor='rgba(255,255,255,0.8)')
    )
    
    # Save as HTML
    fig.write_html('/workspace/3d_visualization.html')
    print("✅ הדמיה תלת מימדית נוצרה בהצלחה!")
    print("✅ 3D visualization created successfully!")
    print("📁 File saved: 3d_visualization.html")
    print("\n📋 Layout Summary:")
    print(f"   • Wall 1 (upper left): {WALL_1_LENGTH}m with window and French door")
    print(f"   • Wall 2 (right of French door): {WALL_2_LENGTH}m with {DOOR_WIDTH}m door")
    print(f"   • Recess: {RECESS_WIDTH}m × {RECESS_DEPTH}m for dining area")
    print(f"   • Wall 3 (left of French door): {WALL_3_LENGTH}m with two {WINDOW_WIDTH}m windows")
    print(f"   • Kitchen island: {ISLAND_LENGTH}m × {ISLAND_WIDTH}m with stove")
    print(f"   • Kitchen wall: {KITCHEN_WALL_LENGTH}m with cabinets and stone sink")
    
    # Try to save as image
    try:
        fig.write_image('/workspace/3d_visualization.png', width=1400, height=900)
        print("📸 Image saved: 3d_visualization.png")
    except Exception as e:
        print(f"💡 Open 3d_visualization.html in a browser to view the interactive 3D model")

if __name__ == '__main__':
    main()
