import gymnasium as gym

env = gym.make("FrozenLake-v1", is_slippery=False, render_mode="ansi")

n_episodes = 100
for ep in range(n_episodes):
    state, info = env.reset()
    print(f"\n===== 回合 {ep + 1} =====")
    done = False
    step = 0
    total_reward = 0
    while not done:
        action = env.action_space.sample()   # 随机选动作：0左 1下 2右 3上
        next_state, reward, terminated, truncated, info = env.step(action)
        done = terminated or truncated
        total_reward += reward
        step += 1
        print(f"step {step}: 状态 {state} --动作 {action}--> 状态 {next_state}, 奖励 {reward}, 结束 {done}")
        print(env.render())
        state = next_state
    print(f"回合结束，共 {step} 步，总奖励 {total_reward}")

env.close()