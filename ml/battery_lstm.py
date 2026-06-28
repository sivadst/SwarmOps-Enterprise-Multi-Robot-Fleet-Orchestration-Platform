import torch
import torch.nn as nn
import numpy as np
import os

class BatteryLSTM(nn.Module):
    def __init__(self, input_size=3, hidden_size=16, num_layers=1, output_size=1):
        super(BatteryLSTM, self).__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)
        
    def forward(self, x):
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(x.device)
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(x.device)
        
        out, _ = self.lstm(x, (h0, c0))
        out = self.fc(out[:, -1, :])
        return out

def get_battery_model(weight_path="ml/weights/battery_lstm.pth"):
    model = BatteryLSTM()
    if os.path.exists(weight_path):
        model.load_state_dict(torch.load(weight_path))
        model.eval()
    else:
        # Train dummy model
        print("Training dummy LSTM model (Demonstration Mode)...")
        os.makedirs(os.path.dirname(weight_path), exist_ok=True)
        optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
        criterion = nn.MSELoss()
        
        # Dummy data: features (SOC, Temp, Cycles), target (remaining time)
        X = torch.rand(100, 10, 3)
        y = torch.rand(100, 1)
        
        for epoch in range(10):
            outputs = model(X)
            loss = criterion(outputs, y)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
        torch.save(model.state_dict(), weight_path)
        model.eval()
        
    return model

if __name__ == "__main__":
    model = get_battery_model()
    dummy_input = torch.rand(1, 10, 3)
    print("Predicted battery life:", model(dummy_input).item())
