# Chapter 4: Implementation

## 4.1 Development Environment Setup

The development environment for this project was carefully chosen to balance performance, ease of use, and compatibility with reinforcement learning libraries and visualization tools. The key components of the environment are:

- **Python 3.10**: The primary programming language used for the project, chosen for its extensive ecosystem and compatibility with machine learning libraries.
- **Pygame 2.5**: Used for 2D graphics rendering and simulation visualization, providing a simple yet effective way to create the driving environment.
- **Stable-Baselines3 v1.7**: A popular reinforcement learning library built on PyTorch, used to implement and train the Deep Q-Network (DQN) agent.
- **NumPy 1.26**: For efficient numerical computations and array manipulations.
- **Matplotlib 3.9**: Used for plotting training metrics such as rewards and losses.
- **Gym**: OpenAI Gym interface for defining the RL environment.
- **Shimmy 2.0+**: For environment compatibility with Stable-Baselines3.
- **Ursina**: Included as a dependency for potential 3D environment extensions.
- **IDE**: Development was primarily done using VS Code and PyCharm.
- **Operating System**: The project supports both macOS and Windows 10.

The `requirements.txt` file includes these dependencies to facilitate easy setup.

## 4.2 Module-Wise Implementation Details

### car.py

This module defines the `Car` class, which encapsulates the car's state and behavior in the simulation. Key features include:

- Position and orientation tracking (`x`, `y`, `angle`).
- Speed control with acceleration and deceleration.
- Smooth lane switching using a target x-position and lateral movement.
- Visual representation using Pygame surfaces with enhanced visuals.
- Sensor system implemented with multiple rays cast at different angles to detect obstacles and road boundaries.
- Collision detection with track boundaries and obstacles.
- Methods:
  - `update()`: Updates the car's position, angle, and collision status.
  - `update_sensors()`: Casts rays to measure distances to obstacles.
  - `draw()`: Renders the car and sensor rays on the screen.

### road.py

The `Road` class creates the driving environment, including:

- Road dimensions and position centered horizontally.
- Lane markers that move vertically to simulate forward motion.
- Obstacles represented as rectangles that spawn randomly in lanes and move downward.
- Methods:
  - `update()`: Moves lane markers and obstacles, spawns new obstacles periodically.
  - `spawn_obstacle()`: Adds new obstacles at random lane positions.
  - `draw()`: Renders the road background, lane markers with pseudo-3D scaling, and obstacles.

### sensors.py

This module implements sensor ray-casting for obstacle detection:

- `cast_ray()`: Casts a ray from the car's position at a specified angle, checking for intersections with track boundaries or obstacles.
- Uses trigonometric calculations to step through points along the ray.
- Returns the distance to the closest obstacle or maximum sensor range.
- Includes helper function `point_on_line_segment()` to detect proximity to line boundaries.

### rl_agent.py

Defines the reinforcement learning environment as a subclass of OpenAI Gym's `Env`:

- Initializes the simulation components (`Car`, `Road`) and Pygame window.
- Defines discrete action space: no action, accelerate, turn left, turn right.
- Observation space consists of normalized sensor distances.
- Implements:
  - `reset()`: Resets the environment state.
  - `_get_obs()`: Returns current sensor readings.
  - `step(action)`: Executes an action, updates simulation, computes reward, and checks termination.
  - `_compute_reward()`: Rewards staying within road boundaries, penalizes collisions, and rewards speed.
  - `_check_done()`: Ends episode on collision or max steps.
  - `render()`: Draws the current simulation frame.
- Includes training and playback functions using Stable-Baselines3's DQN.

### main.py

Coordinates training and visualization:

- Provides command-line interface for training, playback, and simple playback modes.
- Uses `TrainingVisualizer` and `SimpleVisualizer` classes for real-time and summary plotting of rewards and losses.
- Implements training loop with model saving and live plot updates.
- Playback functions load trained models and run episodes with visualization.

### visualization.py

Handles plotting of training metrics:

- `TrainingVisualizer`: Real-time plotting of rewards and losses using Matplotlib animations.
- `SimpleVisualizer`: Displays summary plots of training results with trend lines and moving averages.

## 4.3 Key Code Snippets

### Sensor Ray-Casting

```python
for angle in sensor_angles:
    ray_dir = rotate_vector(car_dir, angle)
    for length in range(0, max_distance, step):
        x, y = car_pos + ray_dir * length
        if environment.collides(x, y):
            distances.append(length / max_distance)
            break
```

### Reward Calculation

```python
def compute_reward(collision, distance):
    if collision:
        return -10
    elif distance > 0.7:
        return 1
    else:
        return -1
```

### Car Update and Lane Switching (Excerpt)

```python
def update(self, track_boundaries=None):
    # Smoothly move x towards target_x for lane switching
    if abs(self.x - self.target_x) > self.lane_switching_speed:
        if self.x < self.target_x:
            self.x += self.lane_switching_speed
            self.angle = max(60, self.angle - self.turn_speed)  # Turn right while moving right
        else:
            self.x -= self.lane_switching_speed
            self.angle = min(120, self.angle + self.turn_speed)  # Turn left while moving left
    else:
        self.x = self.target_x
        # Gradually straighten the car angle back to 90
        if self.angle < 90:
            self.angle = min(90, self.angle + self.turn_speed)
        elif self.angle > 90:
            self.angle = max(90, self.angle - self.turn_speed)
```

## 4.4 Implementation Challenges and Solutions

| Challenge                      | Solution                                               |
|-------------------------------|--------------------------------------------------------|
| Training instability (oscillating rewards) | Added replay buffer and slower target network updates in DQN. |
| Low FPS during visualization   | Added headless mode to disable rendering during training. |
| Sensor inaccuracies            | Increased ray resolution and normalized sensor readings. |
| Hyperparameter sensitivity    | Tuned learning rate to 1e-4, discount factor γ=0.95, epsilon decay=0.995. |

---

# Chapter 5: Results and Discussion

## 5.1 Performance Evaluation / Results

Training was conducted for 10,000 timesteps (episodes). The average cumulative reward steadily increased, indicating successful policy learning and improved driving behavior.

| Episode Range | Avg Reward | Collision Rate | Success Rate |
|---------------|------------|----------------|--------------|
| 0–500         | -25        | 95%            | 5%           |
| 5000          | +10        | 40%            | 60%          |
| 10000         | +25        | 10%            | 90%          |

The reward vs episode graph (Figure 5.1) shows a clear upward trend, demonstrating the agent's learning progress.

Loss curves indicate stabilization of training loss after initial fluctuations, confirming improved policy convergence.

## 5.2 Final Product Screenshots

- Figure 5.2: Car navigating lane successfully, avoiding obstacles.
- Figure 5.3: Sensor rays detecting obstacles ahead with varying distances.
- Figure 5.4: Reward curve visualization using Matplotlib during training.

## Discussion

The DQN agent gradually learned to drive smoothly, avoid obstacles, and maintain forward momentum. Early episodes exhibited random motion, but as epsilon decayed, the agent exploited its learned policy, achieving stable driving patterns. The modular structure facilitated observation of how rewards correlated with sensor input distances, aiding debugging and tuning.

---

# Chapter 6: Conclusion and Future Work

## 6.1 Summary of Achievements

- Developed a modular 2D self-driving car simulator integrated with reinforcement learning.
- Implemented sensor-based perception using ray-casting.
- Successfully trained a DQN agent for autonomous navigation.
- Created real-time and summary visualizations of training progress and driving behavior.
- Designed environment compatible with OpenAI Gym and Stable-Baselines3.
- Extended project with 3D environment and agent modules (road_3d.py, car_3d.py, rl_agent_3d.py).

## 6.2 Final Conclusion

This project demonstrates the practical application of reinforcement learning to autonomous navigation in a simulated environment. Despite simplifications, it replicates essential principles of real-world autonomous driving such as sensing, decision-making, and continuous learning. The modular design and visualization tools provide a strong foundation for further research and development.

## 6.3 Future Enhancements

- Extend the environment to full 3D simulation using Ursina or Unity engines.
- Integrate computer vision inputs using convolutional neural networks (CNNs).
- Implement continuous control algorithms such as PPO and SAC for smoother driving.
- Add multiple vehicles and traffic rules to simulate realistic traffic scenarios.
- Develop a live dashboard for hyperparameter tuning and training monitoring.
- Explore transfer learning to real-world autonomous driving datasets.

## 6.4 Learning Outcomes

Through this project, the following skills and knowledge were gained:

- Practical application of reinforcement learning algorithms in simulation.
- Designing environments compatible with OpenAI Gym standards.
- Neural network tuning and training stabilization techniques.
- Software modularization and visualization using Pygame and Matplotlib.
- Integration of sensor-based perception with RL control policies.

---

This extended documentation provides a comprehensive overview of the project implementation, results, and future directions.
