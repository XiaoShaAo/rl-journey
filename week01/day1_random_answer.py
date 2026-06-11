import gymnasium as gym

env = gym.make("FrozenLake-v1", is_slippery=True)

n_episodes = 1000
success_count = 0
total_steps = 0

for ep in range(n_episodes):
    state, info = env.reset()
    done = False
    step = 0
    total_reward = 0
    while not done:
        action = env.action_space.sample()
        next_state, reward, terminated, truncated, info = env.step(action)
        done = terminated or truncated
        total_reward += reward
        step += 1
        state = next_state

    total_steps += step
    if total_reward > 0:          # FrozenLake 只有走到终点才有奖励 1
        success_count += 1
        print(f"回合 {ep + 1}: ✅ 成功! 用了 {step} 步")

print("\n========== 统计结果 ==========")
print(f"总回合数: {n_episodes}")
print(f"成功次数: {success_count}")
print(f"成功率:   {success_count / n_episodes:.1%}")
print(f"平均每回合步数: {total_steps / n_episodes:.1f}")

env.close()