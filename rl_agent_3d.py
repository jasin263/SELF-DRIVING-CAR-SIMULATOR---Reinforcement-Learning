import gym
from gym import spaces
import numpy as np
from ursina import *
from car_3d import Car3D
from road_3d import Road3D

class CarEnv3D(gym.Env):
    def __init__(self, headless=True):
        super(CarEnv3D, self).__init__()
        self.headless = headless

        # Initialize Ursina
        if not hasattr(self, 'app'):
            self.app = Ursina(headless=headless)

        # Define action and observation space
        self.action_space = spaces.Discrete(5)  # 0: no action, 1: accelerate, 2: decelerate, 3: switch left, 4: switch right
        self.observation_space = spaces.Box(low=0, high=1, shape=(7,), dtype=np.float32)

        # Create car and road
        self.car = Car3D()
        self.road = Road3D()

        # Define lane positions
        self.lane_positions = [-self.road.road_width / 4, self.road.road_width / 4]

        # Lane switching tracking for rewards
        self.previous_lane = 0
        self.switched_this_step = False

        # Add sky
        self.sky = Sky()

        # Add a directional light for shadows
        if not self.headless:
            self.sun = DirectionalLight()
            self.sun.look_at(Vec3(1, -1, 1)) # Direction of the light
            self.sun.shadow_map_resolution = (2048, 2048) # Higher resolution for better shadows

        self.reset()

    def late_update(self):
        if not self.headless:
            camera.position = lerp(camera.position, self.car.position + Vec3(0, 20, -30), time.dt * 2)
            camera.rotation = lerp(camera.rotation, self.car.rotation + Vec3(30, 0, 0), time.dt * 2)

    def reset(self):
        # Start car in a random lane
        lane = random.choice(self.road.lane_positions)
        self.car.position = (lane, 0.5, 0)
        self.car.target_x = lane
        self.car.rotation = (0, 0, 0)
        self.car.speed = 0

        # Reset lane tracking
        self.previous_lane = self.car.get_current_lane_index()
        self.switched_this_step = False

        # Clear obstacles
        for obstacle in self.road.obstacles:
            destroy(obstacle)
        self.road.obstacles = []

        return self._get_obs()

    def step(self, action):
        self.switched_this_step = False
        self.invalid_action = False
        if action == 1:
            self.car.accelerate()
        elif action == 2:
            self.car.decelerate()
        elif action == 3:
            # Switch lane left
            current_lane = self.car.get_current_lane_index()
            print(f"RL Agent: Attempting to switch left from lane {current_lane}")
            if current_lane > 0:
                self.car.switch_to_lane(self.road.lane_positions[current_lane - 1])
                self.switched_this_step = True
                print(f"RL Agent: Switching left to position {self.road.lane_positions[current_lane - 1]}")
            else:
                self.invalid_action = True
        elif action == 4:
            # Switch lane right
            current_lane = self.car.get_current_lane_index()
            print(f"RL Agent: Attempting to switch right from lane {current_lane}")
            if current_lane < len(self.road.lane_positions) - 1:
                self.car.switch_to_lane(self.road.lane_positions[current_lane + 1])
                self.switched_this_step = True
                print(f"RL Agent: Switching right to position {self.road.lane_positions[current_lane + 1]}")
            else:
                self.invalid_action = True

        self.car.update()
        self.road.update(car_speed=self.car.speed, car_z=self.car.z)

        if hasattr(self, 'late_update'):
            self.late_update()

        # Update Ursina
        self.app.step()

        obs = self._get_obs()
        reward = self._compute_reward(action)
        done = self._check_done()

        return obs, reward, done, {}

    def _get_obs(self):
        obs_list = self.car.sensor_distances + [self.car.get_current_lane_index(), self.car.speed]
        normalization_array = np.array([self.car.max_sensor_distance] * 5 + [len(self.road.lane_positions)-1, self.car.max_speed])
        return np.array(obs_list) / normalization_array

    def _compute_reward(self, action):
        reward = 0

        # Big penalty for collision
        if self.car.intersects().hit:
            reward -= 100
            return reward # End reward calculation here

        # Penalty for going off road
        if not -self.road.road_width / 2 < self.car.x < self.road.road_width / 2:
            reward -= 10
            return reward

        # Reward for forward movement (survival)
        reward += 1

        # Bonus for successful avoidance
        front_sensors = [self.car.sensor_distances[1], self.car.sensor_distances[2], self.car.sensor_distances[3]]
        obstacle_close = any(dist < 15 for dist in front_sensors)

        if obstacle_close and self.switched_this_step:
            reward += 50

        if self.invalid_action:
            reward -= 5

        return reward

    def _check_done(self):
        if self.car.intersects().hit:
            return True
        if not -self.road.road_width / 2 < self.car.x < self.road.road_width / 2:
            return True
        return False

    def render(self, mode='human'):
        # Rendering is handled by Ursina's app.step() in the main loop
        pass

    def close(self):
        application.quit()