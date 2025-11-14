from ursina import *
from car_3d import Car3D
from road_3d import Road3D

def test_lane_switching():
    """Test script to verify lane switching functionality"""
    app = Ursina()

    # Create road and car
    road = Road3D()
    car = Car3D()
    car.parent = app  # Set parent for road access

    # Add sky and lighting
    sky = Sky()
    sun = DirectionalLight()
    sun.look_at(Vec3(1, -1, 1))

    print("=== Lane Switching Test ===")
    print(f"Road lane positions: {road.lane_positions}")
    print("Controls:")
    print("  W - Accelerate")
    print("  S - Decelerate")
    print("  A - Switch lane left")
    print("  D - Switch lane right")
    print("  ESC - Quit")
    print("==========================")

    def update():
        # Update road and car
        road.update(car_speed=car.speed, car_z=car.z)
        car.update()

        # Display current position and target
        if hasattr(car, 'target_x'):
            print(f"Car position: {car.x".2f"}, Target: {car.target_x".2f"}, Speed: {car.speed".2f"}")

    def input(key):
        if key == 'escape':
            application.quit()

    app.run()

if __name__ == "__main__":
    test_lane_switching()
