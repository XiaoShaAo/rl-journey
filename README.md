
# RL Journey

强化学习 12 周学习记录。目标：从表格型 Q-learning 到 PPO，最终结合 LLM + RL（DPO/GRPO）。

## 进度

### Week 01: MDP 与 Q-learning

**Day 1 (2026-06-11): 环境搭建 + 随机策略 baseline**

- 跑通 Gymnasium FrozenLake-v1，理解 agent-环境交互循环
- `env.step(action)` 返回五元组：`(next_state, reward, terminated, truncated, info)`
- 随机策略 100 回合成功率：
  - `is_slippery=False`: 1.6%
  - `is_slippery=True`: 1.8%
- 思考题：稀疏奖励（只有终点 reward=1）为什么让学习变难？

## 仓库结构

- `week01/` — 表格型 Q-learning（FrozenLake）
