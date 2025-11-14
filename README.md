# Self-Driving Car Simulator

This project is a self-driving car simulator built in Python using Pygame. It is designed to be developed in multiple phases:

## Phases

### Phase 1: Simple Driving Simulator
- Top-down 2D car using Pygame
- Rectangular track
- Basic car physics: forward, left/right turning
- Road boundaries drawn

### Phase 2: Add Sensors + State Representation
- Ray-based sensors to detect walls
- Distances returned as state vector input to agent

### Phase 3: Add RL Agent
- Deep Q-Learning (DQN) agent using Stable-Baselines3 or PyTorch
- Training with reward rules
- Save and reload trained models

### Phase 4: Polish as a Game
- Menu and reset buttons
- Score display
- Training and playback modes

## Requirements

- Python 3.x
- Pygame
- Numpy
- Stable-Baselines3 or PyTorch (for RL)
- Matplotlib (for training visualization)

## Running Phase 1

Install dependencies:

```
pip install -r requirements.txt
```

Run the simulator:

```
python rl_self_driving_car_simulator/main.py
```

Use arrow keys to control the car.

## Future Work

- Implement sensors and state representation
- Add reinforcement learning agent
- Add UI and game polish
