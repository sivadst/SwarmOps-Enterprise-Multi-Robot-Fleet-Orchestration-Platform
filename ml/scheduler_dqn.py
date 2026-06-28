import torch
import torch.nn as nn
import os

class TaskSchedulingDQN(nn.Module):
    def __init__(self, state_size=10, action_size=5):
        super(TaskSchedulingDQN, self).__init__()
        self.fc1 = nn.Linear(state_size, 24)
        self.fc2 = nn.Linear(24, 24)
        self.fc3 = nn.Linear(24, action_size)
        
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        return self.fc3(x)

def get_dqn_model(weight_path="ml/weights/scheduler_dqn.pth"):
    model = TaskSchedulingDQN()
    if os.path.exists(weight_path):
        model.load_state_dict(torch.load(weight_path))
        model.eval()
    else:
        print("Training dummy DQN model (Demonstration Mode)...")
        os.makedirs(os.path.dirname(weight_path), exist_ok=True)
        # Random weights are fine for demonstration mode as specified
        torch.save(model.state_dict(), weight_path)
        model.eval()
    return model

if __name__ == "__main__":
    model = get_dqn_model()
    state = torch.rand(1, 10)
    print("Action Q-values:", model(state).detach().numpy())
