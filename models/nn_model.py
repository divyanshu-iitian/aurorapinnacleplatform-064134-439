import torch
import torch.nn as nn
import torch.optim as optim

class NeuralNetwork(nn.Module):
    """
    A simple neural network model for demonstration purposes.
    """

    def __init__(self, input_size, hidden_size, output_size):
        """
        Initializes the neural network with the given parameters.

        Args:
        input_size (int): Number of input features.
        hidden_size (int): Number of hidden units in the hidden layer.
        output_size (int): Number of output classes.
        """
        super(NeuralNetwork, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_size, output_size)
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x):
        """
        Defines the forward pass of the neural network.

        Args:
        x (torch.Tensor): Input tensor.

        Returns:
        torch.Tensor: Output tensor after applying the neural network layers.
        """
        out = self.fc1(x)
        out = self.relu(out)
        out = self.fc2(out)
        out = self.softmax(out)
        return out

def train_model(model, train_loader, epochs, learning_rate):
    """
    Trains the neural network model using the given data loader.

    Args:
    model (NeuralNetwork): The neural network model to train.
    train_loader (torch.utils.data.DataLoader): The data loader for training data.
    epochs (int): Number of epochs to train the model.
    learning_rate (float): The learning rate for the optimizer.
    """
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)

    for epoch in range(epochs):
        model.train()
        for data, target in train_loader:
            optimizer.zero_grad()
            output = model(data)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}")

def test_model(model, test_loader):
    """
    Evaluates the neural network model using the given data loader.

    Args:
    model (NeuralNetwork): The neural network model to evaluate.
    test_loader (torch.utils.data.DataLoader): The data loader for test data.
    """
    model.eval()
    with torch.no_grad():
        correct = 0
        total = 0
        for data, target in test_loader:
            outputs = model(data)
            _, predicted = torch.max(outputs.data, 1)
            total += target.size(0)
            correct += (predicted == target).sum().item()

        accuracy = 100 * correct / total
        print(f"Accuracy on the test set: {accuracy:.2f}%")