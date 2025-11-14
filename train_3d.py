import argparse
from stable_baselines3 import DQN
from rl_agent_3d import CarEnv3D

def train_3d(total_timesteps=10000, save_model=True):
    """Train the 3D RL agent"""
    print("Starting 3D training...")

    env = CarEnv3D(headless=True)  # Train headless for speed

    model = DQN(
        'MlpPolicy', 
        env, 
        verbose=1,
        exploration_fraction=0.5,  # Explore for 50% of the steps
        exploration_initial_eps=1.0,
        exploration_final_eps=0.1,
    )

    episode_rewards = []
    current_episode = 0
    episode_reward = 0

    obs = env.reset()

    for step in range(total_timesteps):
        action, _states = model.predict(obs, deterministic=False)
        obs, reward, done, info = env.step(action)

        episode_reward += reward

        if done:
            current_episode += 1
            episode_rewards.append(episode_reward)

            print(f"Episode {current_episode}: Reward = {episode_reward:.2f}")

            episode_reward = 0
            obs = env.reset()

    if save_model:
        model.save("dqn_car_model_3d")
        print("Model saved as dqn_car_model_3d.zip")

    env.close()

    return episode_rewards

def main():
    """Main function with command-line interface for 3D training"""
    parser = argparse.ArgumentParser(description='3D Self-Driving Car RL Training')
    parser.add_argument('--timesteps', type=int, default=10000,
                       help='Number of timesteps for training (default: 10000)')

    args = parser.parse_args()

    print("Starting 3D training...")
    train_3d(args.timesteps)

if __name__ == "__main__":
    main()
