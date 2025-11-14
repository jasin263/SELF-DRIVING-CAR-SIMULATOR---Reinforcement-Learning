# Self-Driving Car Simulator - Reinforcement Learning

A comprehensive self-driving car simulator implementing reinforcement learning algorithms for autonomous navigation in both 2D and 3D environments. The project uses Deep Q-Learning (DQN) agents trained with Stable-Baselines3 to learn obstacle avoidance and lane switching behaviors.

## Features

- **2D Simulation**: Top-down driving simulator with Pygame visualization
- **3D Simulation**: Immersive 3D environment using Ursina engine
- **Reinforcement Learning**: DQN agent implementation with sensor-based perception
- **Real-time Visualization**: Live training metrics and playback results
- **Modular Architecture**: Separate components for car physics, road generation, sensors, and RL agents
- **Training & Playback**: Scripts for training models and running trained agents
- **Lane Switching**: Intelligent lane change behavior for obstacle avoidance

## Project Structure

```
rl_self_driving_car_simulator/
├── main.py                 # 2D simulation entry point
├── main_3d.py             # 3D simulation entry point
├── car.py                 # 2D car physics and rendering
├── car_3d.py             # 3D car physics and rendering
├── road.py               # 2D road generation and obstacles
├── road_3d.py           # 3D road generation and obstacles
├── rl_agent.py          # 2D RL environment and DQN agent
├── rl_agent_3d.py      # 3D RL environment and DQN agent
├── sensors.py           # Ray-casting sensor implementation
├── visualization.py     # Training metrics visualization
├── train_3d.py         # 3D training script
├── test_lane_switching_fixed.py  # Lane switching test
├── track.py            # Alternative track implementation
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── Extended_Chapter_4_5_6.md  # Detailed implementation docs
├── Self_Driving_Car_PPT_Content.md
├── Self_Driving_Car_Flow_Diagram.md
├── Self_Driving_Car_Detailed_PPT_Content.md
├── assets/             # Game assets (car images, models)
├── models/             # Saved trained models
├── dqn_car_model.zip  # 2D trained model
├── dqn_car_model_3d.zip  # 3D trained model
└── *.png               # Training result visualizations
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/jasin263/SELF-DRIVING-CAR-SIMULATOR---Reinforcement-Learning.git
   cd SELF-DRIVING-CAR-SIMULATOR---Reinforcement-Learning
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   **Note**: For Windows users, you may need to install additional dependencies:
   ```bash
   pip install shimmy>=2.0
   ```

## Usage

### 2D Simulation

#### Training the Agent
```bash
python main.py --mode train --timesteps 10000
```
This trains a DQN agent for 10,000 timesteps with real-time visualization.

#### Playback Trained Model
```bash
python main.py --mode playback --episodes 5
```
Runs 5 episodes using the trained model and shows results summary.

#### Simple Playback Mode
```bash
python main.py --mode simple
```
Interactive playback with live visualization and UI controls.

### 3D Simulation

#### Training the 3D Agent
```bash
python train_3d.py --timesteps 10000
```
Trains the 3D DQN agent (runs headless for performance).

#### Running 3D Simulation
```bash
python main_3d.py
```
Launches the 3D environment with trained agent. Set `headless=False` in `main_3d.py` to watch the simulation.

#### Testing Lane Switching
```bash
python test_lane_switching_fixed.py
```
Interactive test of lane switching mechanics (WASD controls).

## Key Components

### Car Classes
- **Car (2D)**: Handles physics, rendering, sensor updates, and lane switching
- **Car3D**: 3D equivalent with Ursina engine integration

### Road Classes
- **Road (2D)**: Generates moving road with obstacles and lane markers
- **Road3D**: 3D road with dynamic obstacle spawning

### RL Environments
- **CarEnv**: OpenAI Gym-compatible 2D environment
- **CarEnv3D**: 3D environment with continuous state space

### Sensors
- Ray-casting system for obstacle detection
- Multiple sensor angles for comprehensive perception
- Normalized distance measurements as state input

## Training Details

### Reward Structure
- **Survival**: +1 per step for staying on road
- **Speed**: +0.1 × speed bonus
- **Collision**: -20 penalty for hitting obstacles
- **Off-road**: -10 penalty for leaving road boundaries
- **Lane Switching**: +50 bonus for successful obstacle avoidance

### Hyperparameters
- **Learning Rate**: 1e-4
- **Discount Factor (γ)**: 0.95
- **Epsilon Decay**: 0.995
- **Max Steps per Episode**: 1000
- **Sensor Range**: 300 units (2D), 50 units (3D)

## Results

The trained agents demonstrate:
- Effective obstacle avoidance through lane switching
- Stable driving behavior within road boundaries
- Learning progression shown in reward/loss visualizations
- Transferable skills between 2D and 3D environments

Training results are automatically saved as PNG files with timestamps.

## Dependencies

- Python 3.10+
- Pygame 2.5+
- Stable-Baselines3 1.7+
- NumPy 1.26+
- Matplotlib 3.9+
- Gym
- Shimmy 2.0+
- Ursina (for 3D)

## Documentation

- `Extended_Chapter_4_5_6.md`: Detailed implementation guide
- PPT content files: Presentation materials
- Flow diagrams: System architecture documentation

## Future Enhancements

- Multi-vehicle traffic simulation
- Computer vision integration with CNNs
- Advanced RL algorithms (PPO, SAC)
- Real-world data integration
- Web-based visualization dashboard

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open-source. Please cite appropriately if used in research.

## Acknowledgments

Built with Stable-Baselines3, Pygame, and Ursina. Inspired by OpenAI Gym environments and autonomous driving research.
