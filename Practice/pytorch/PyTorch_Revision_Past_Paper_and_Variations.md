# PyTorch Revision for 4084: concepts, the past-paper task, and variations

Time: about 45 minutes. Everything here was run and checked (28 checks passed, file `torch_revision.py`).
Where PyTorch appears: the 2024 exam, Task 3 (12 marks), and the instructor's checklist. The 2021, 2022 and 2023 papers have no PyTorch, so the 2024 task and its variations are what to master.

---

## 1. The big picture in 60 seconds

**Analogy: a panel of judges learning to guess a number.**
- **Data (X)**: facts about each sample (10 facts per student, for example).
- **Model**: a panel of judges. `nn.Linear(10, 5)` = 5 judges, each reading all 10 facts. The next layer's judges read the previous judges' scores. The last judge gives the answer.
- **ReLU**: a judge who only speaks up when the score is positive (negatives become 0). **Sigmoid**: squashes the final score into 0 to 1.
- **Loss**: the quiz score for how wrong the panel is (MSE = average of squared mistakes).
- **Optimiser**: the study strategy that adjusts the judges a little after each quiz. `lr` = size of each adjustment.
- **Epoch**: one full revision session over all the data.

## 2. The 7-step recipe (the exam is always this)
1. Seed: `torch.manual_seed(0)` (same random numbers every run).
2. Make data: `X`, `y` with matching shapes.
3. Define the model (`nn.Module` class or `nn.Sequential`).
4. Choose loss and optimiser.
5. Loop: **zero, forward, loss, backward, step**.
6. Record `loss.item()` each epoch.
7. Plot the losses (title, xlabel, ylabel).

Chant the loop: **zero_grad, forward, loss, backward, step.**

---

## 3. The past-paper task: 2024 Task 3 (12 marks), complete answer

Task: class `SimpleNN` extending `nn.Module`: input 10 features, hidden 5 with ReLU, hidden 3 with ReLU, output 1 with Sigmoid. (3a) create model, MSELoss, SGD lr 0.01 (4). (3b) 100 samples x 10 features with `torch.randn`, target 100 values (2). (3c) train 20 epochs and record loss (3). (3d) plot the loss (3).

```python
import torch, torch.nn as nn, torch.optim as optim
import matplotlib.pyplot as plt

class SimpleNN(nn.Module):
    def __init__(self):
        super().__init__()                 # FIRST line, always
        self.fc1 = nn.Linear(10, 5)        # 10 in, 5 out
        self.fc2 = nn.Linear(5, 3)         # 5 in (= previous out), 3 out
        self.fc3 = nn.Linear(3, 1)
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = torch.sigmoid(self.fc3(x))
        return x

# 3a
model = SimpleNN()
criterion = nn.MSELoss()
optimizer = optim.SGD(model.parameters(), lr=0.01)

# 3b
data = torch.randn(100, 10)
target = torch.randn(100, 1)               # (100, 1) matches the output shape

# 3c
losses = []
for epoch in range(20):
    optimizer.zero_grad()
    output = model(data)
    loss = criterion(output, target)
    loss.backward()
    optimizer.step()
    losses.append(loss.item())

# 3d
plt.figure()
plt.plot(range(1, 21), losses, marker="o")
plt.title("Training Loss Over Epochs")
plt.xlabel("Epoch")
plt.ylabel("Loss (MSE)")
plt.show()
```
What it printed when I ran it: the loss went from 1.1955 to 1.1912. It barely moves because the targets are random noise (nothing to learn). That is normal, and not a bug. The marks are for the correct structure.

**Marks checklist:** class extends nn.Module [1], super().__init__() [1], correct layer sizes [1], forward with relu, relu, sigmoid [1], MSELoss [1], SGD with lr 0.01 and model.parameters() [1], randn shapes [2], 20-epoch loop with all five steps [2], losses recorded [1], plot with labels [3].

---

## 4. The instructor's version: regression with a learnable target
The checklist says: seed first, data `y = X @ w + b + noise`, check shapes, loss and optimiser, loop, plot.

```python
torch.manual_seed(0)
X = torch.randn(200, 3)
w_true = torch.tensor([2.0, -1.0, 0.5])
y = (X @ w_true + 1.0 + 0.1 * torch.randn(200)).unsqueeze(1)   # (200, 1)
print(X.shape, y.shape)                      # torch.Size([200, 3]) torch.Size([200, 1])

model = nn.Linear(3, 1)                      # one judge is enough for a straight-line rule
loss_fn = nn.MSELoss()
opt = optim.SGD(model.parameters(), lr=0.1)
hist = []
for epoch in range(200):
    opt.zero_grad()
    loss = loss_fn(model(X), y)
    loss.backward()
    opt.step()
    hist.append(loss.item())
```
Result I got: loss fell from 6.37 to 0.011, and the learned weights were [1.99, -1.0, 0.5] with bias about 1.0, essentially the true rule. This is how you SEE that training works.
Why `.unsqueeze(1)`: it turns shape `(200,)` into `(200, 1)` so it matches the model's output.

---

## 5. Read-the-code questions (answers checked by running them)

**Q1. How many learnable numbers (parameters) does `SimpleNN` have?**
A layer `Linear(a, b)` has a x b weights plus b biases. 10x5+5 = 55, 5x3+3 = 18, 3x1+1 = 4. Total **77**.

**Q2. What is the shape of `model(data)` when `data` is (100, 10)?** **(100, 1)**: one answer per sample.

**Q3. Between which values are the outputs, and why?** Strictly between 0 and 1, because the last step is sigmoid.

**Q4. What does `torch.relu(torch.tensor([-2., 0., 3.]))` give?** `[0., 0., 3.]`.

**Q5. What is `nn.MSELoss()(torch.tensor([1., 2.]), torch.tensor([0., 4.]))`?** Mistakes are 1 and -2, squares 1 and 4, mean **2.5**.

**Q6. You change the second layer to `nn.Linear(4, 3)` but the first still outputs 5. What happens?** `RuntimeError: mat1 and mat2 shapes cannot be multiplied (100x5 and 4x3)`. Fix: the OUTPUT of one layer must equal the INPUT of the next.

**Q7. You forget `super().__init__()`.** `AttributeError: cannot assign module before Module.__init__() call`.

**Q8. You forget `optimizer.zero_grad()`.** Gradients pile up each epoch (I measured the gradient doubling after two backward calls), so updates are wrong with no error message.

**Q9. You write `target = torch.randn(100)` instead of `(100, 1)`.** PyTorch broadcasts the shapes, gives a warning, and computes a different, wrong loss (I got 1.159 instead of 1.277 on the same numbers). Fix: `target.unsqueeze(1)` or create it as `(100, 1)`.

**Q10. What does `loss.item()` do?** Turns a one-number tensor into a plain Python float, so you can store and plot it.

**Q11. One SGD step by hand.** Model `y = w x`, w = 2, x = 1, true value 0, lr 0.1. Loss = w squared = 4, gradient = 2w = 4, new w = 2 - 0.1 x 4 = **1.6**. (Checked in code.) The optimiser moves the weight opposite to the gradient.

**Q12. What does `backward()` do versus `step()`?** `backward()` works out each weight's gradient (who caused how much error). `step()` actually changes the weights using those gradients.

---

## 6. Variations the examiner could ask (all tested)

**V1. Different sizes: input 8, hidden 4, output 1.**
```python
net = nn.Sequential(nn.Linear(8, 4), nn.ReLU(), nn.Linear(4, 1))
# on data of shape (50, 8) it returns (50, 1)
```
Parameter count: 8x4+4 = 36, 4x1+1 = 5, total 41.

**V2. Use Adam instead of SGD.** One line: `optimizer = optim.Adam(model.parameters(), lr=0.01)`. (Adam adapts the step size, it usually learns faster.)

**V3. 50 epochs / change the learning rate.** Change `range(20)` to `range(50)` and `lr=0.01` to another value. Bigger lr = bigger steps (can overshoot), smaller lr = slow.

**V4. Classification (yes/no target) instead of a number.** Output ends with Sigmoid, loss is `nn.BCELoss()`, target is 0 or 1 as floats with shape (N, 1).
```python
torch.manual_seed(3)
Xc = torch.randn(300, 2)
yc = ((Xc[:, 0] + Xc[:, 1]) > 0).float().unsqueeze(1)       # 0.0 or 1.0
clf = nn.Sequential(nn.Linear(2, 4), nn.ReLU(), nn.Linear(4, 1), nn.Sigmoid())
bce = nn.BCELoss()
opt = optim.Adam(clf.parameters(), lr=0.05)
for epoch in range(100):
    opt.zero_grad(); loss = bce(clf(Xc), yc); loss.backward(); opt.step()
acc = ((clf(Xc) > 0.5).float() == yc).float().mean().item()   # 0.997 in my run
```

**V5. Report test loss on unseen data (train/test split).**
```python
Xtr, Xte, ytr, yte = X[:150], X[150:], y[:150], y[150:]
# ... train on Xtr, ytr ...
with torch.no_grad():                                  # no gradients needed when just measuring
    test_loss = loss_fn(model(Xte), yte).item()        # 0.0147 in my run
```

**V6. Plot training and test loss together.** Record both lists each epoch, then:
```python
plt.figure()
plt.plot(train_hist, label="train")
plt.plot(test_hist, label="test")
plt.title("Loss"); plt.xlabel("Epoch"); plt.ylabel("MSE"); plt.legend()
plt.show()
```

**V7. Make the results the same every run.** `torch.manual_seed(7)` BEFORE creating data and the model (tested: same seed gives identical numbers).

**V8. Predict one new sample.**
```python
with torch.no_grad():
    pred = model(torch.tensor([[1.0, 1.0, 1.0]])).item()   # about 2.49 (rule says 2 - 1 + 0.5 + 1 = 2.5)
```

**V9. Write the same network with `nn.Sequential`** (no class needed):
```python
model = nn.Sequential(nn.Linear(10, 5), nn.ReLU(),
                      nn.Linear(5, 3), nn.ReLU(),
                      nn.Linear(3, 1), nn.Sigmoid())
```
Same network. Use the class version when the task says "define a class".

**V10. Print the loss every epoch.** `print(f"Epoch {epoch+1}/20  loss = {loss.item():.4f}")` inside the loop.

---

## 7. Short answers for "explain" questions (1 to 2 lines each)
- **Why a seed?** Random numbers become repeatable, so results can be compared and marked.
- **Why zero_grad?** PyTorch adds new gradients onto old ones; clear them each epoch.
- **What is an epoch?** One pass through all the training data.
- **What is the learning rate?** The step size of each weight update.
- **Why ReLU between layers?** Without a non-linearity the layers collapse into one straight-line model.
- **Why sigmoid at the end?** Squashes the output into 0 to 1 (a probability, useful for yes/no).
- **MSELoss vs BCELoss?** MSE for predicting numbers, BCE for 0/1 targets with a sigmoid output.
- **What does model(data) call?** `forward`. Never call `forward` directly.
- **Why does the loss barely move with random targets?** There is no pattern to learn.
- **What does `torch.no_grad()` do?** Stops gradient tracking; use it when evaluating or predicting.

## 8. Error to fix (quick table)
| Message or symptom | Cause and fix |
|---|---|
| `mat1 and mat2 shapes cannot be multiplied` | layer sizes do not chain; output of one = input of next, and `data.shape[1]` = first input size |
| `cannot assign module before Module.__init__() call` | missing `super().__init__()` |
| warning about target size, loss looks odd | target `(N,)` vs output `(N, 1)`; use `unsqueeze(1)` |
| loss not changing | random targets, or lr too small; check the target has a pattern |
| loss becomes `nan` | lr too large; reduce it |
| `loss.backward()` error about a second call | compute `loss` freshly inside every epoch |
| plot shows tensors error | store `loss.item()`, not `loss` |

## 9. Self-test (cover the answers)
1. Write the five loop lines in order. (zero_grad, model(data), criterion, backward, step)
2. Parameters of `Linear(6, 4)`? (6x4+4 = 28)
3. Output shape for `Linear(3, 1)` on (200, 3)? ((200, 1))
4. Which loss for a 0/1 target? (BCELoss, with Sigmoid output)
5. What do you change to switch from SGD to Adam? (Only the optimiser line.)
6. After `backward()` but before `step()`, have the weights changed? (No.)
