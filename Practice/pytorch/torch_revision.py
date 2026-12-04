"""PyTorch revision: every claim in the document is checked here. Run: python3 torch_revision.py"""
import warnings
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import torch, torch.nn as nn, torch.optim as optim
n = 0
def check(name, cond, show=None):
    global n; assert cond, "FAIL: " + name; n += 1
    print("PASS ", name, ("-> " + str(show)) if show is not None else "")

# ===== 1. The 2024 exam task, exactly =====
class SimpleNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(10, 5)
        self.fc2 = nn.Linear(5, 3)
        self.fc3 = nn.Linear(3, 1)
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = torch.sigmoid(self.fc3(x))
        return x

torch.manual_seed(42)
model = SimpleNN()
criterion = nn.MSELoss()
optimizer = optim.SGD(model.parameters(), lr=0.01)
data = torch.randn(100, 10)
target = torch.randn(100, 1)
losses = []
for epoch in range(20):
    optimizer.zero_grad()
    output = model(data)
    loss = criterion(output, target)
    loss.backward()
    optimizer.step()
    losses.append(loss.item())
plt.figure(); plt.plot(range(1, 21), losses, marker="o"); plt.title("Training Loss Over Epochs")
plt.xlabel("Epoch"); plt.ylabel("Loss (MSE)"); plt.savefig("loss.png"); plt.close()
check("2024 task: 20 losses recorded", len(losses) == 20)
check("2024 task: loss goes down (a little, targets are random)", losses[-1] < losses[0], (round(losses[0], 4), round(losses[-1], 4)))
check("output shape (100,1)", model(data).shape == (100, 1))
out = model(data)
check("sigmoid keeps outputs between 0 and 1", float(out.min()) > 0 and float(out.max()) < 1)

# ===== 2. Read-the-code questions =====
nparams = sum(p.numel() for p in SimpleNN().parameters())
check("parameter count of 10-5-3-1 = 77 (55 + 18 + 4)", nparams == 77 and 10*5+5 == 55 and 5*3+3 == 18 and 3*1+1 == 4, nparams)
check("Linear(8,4)+Linear(4,1) = 41 params", sum(p.numel() for p in nn.Sequential(nn.Linear(8,4), nn.ReLU(), nn.Linear(4,1)).parameters()) == 41)
check("torch.randn(100,10).shape", torch.randn(100, 10).shape == torch.Size([100, 10]) and tuple(torch.randn(100,10).shape) == (100, 10))
check("ReLU turns negatives into 0", torch.relu(torch.tensor([-2., 0., 3.])).tolist() == [0., 0., 3.])
check("sigmoid(0) = 0.5", float(torch.sigmoid(torch.tensor(0.))) == 0.5)
check("MSE by hand = mean of squared differences",
      abs(float(nn.MSELoss()(torch.tensor([1., 2.]), torch.tensor([0., 4.]))) - 2.5) < 1e-9)   # ((1)^2 + (2)^2)/2

# shape mismatch error
class Bad(nn.Module):
    def __init__(self):
        super().__init__(); self.a = nn.Linear(10, 5); self.b = nn.Linear(4, 3)
    def forward(self, x): return self.b(self.a(x))
try:
    Bad()(torch.randn(100, 10)); msg = ""
except RuntimeError as e:
    msg = str(e)
check("layer mismatch gives 'cannot be multiplied' error", "cannot be multiplied" in msg, msg[:60])

# forgetting super().__init__()
class NoSuper(nn.Module):
    def __init__(self):
        self.fc = nn.Linear(2, 1)
try:
    NoSuper(); msg2 = ""
except AttributeError as e:
    msg2 = str(e)
check("forgetting super().__init__() raises AttributeError", "cannot assign module before Module.__init__() call" in msg2)

# forgetting zero_grad: gradients pile up
m = nn.Linear(1, 1); x = torch.tensor([[1.]]); t = torch.tensor([[0.]])
loss = nn.MSELoss()(m(x), t); loss.backward(); g1 = m.weight.grad.clone()
loss = nn.MSELoss()(m(x), t); loss.backward(); g2 = m.weight.grad.clone()
check("without zero_grad the gradient doubles", torch.allclose(g2, 2 * g1))
m.zero_grad(); check("zero_grad clears (sets to 0/None)", m.weight.grad is None or float(m.weight.grad.abs().sum()) == 0)

# shape trap: target (100,) vs output (100,1) broadcasts
torch.manual_seed(0)
out = torch.rand(100, 1); tgt = torch.randn(100, 1)
right = nn.MSELoss()(out, tgt)
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    wrong = nn.MSELoss()(out, tgt.squeeze())
check("target shape (100,) gives a different (wrong) loss plus a warning",
      abs(float(right) - float(wrong)) > 1e-3 and len(w) > 0, (round(float(right), 3), round(float(wrong), 3)))
check("unsqueeze(1) fixes (100,) -> (100,1)", tgt.squeeze().unsqueeze(1).shape == (100, 1))

# .item()
check(".item() gives a plain Python float", isinstance(loss.item(), float))

# one step by hand: w moves opposite to the gradient
m = nn.Linear(1, 1, bias=False); m.weight.data.fill_(2.0)
opt = optim.SGD(m.parameters(), lr=0.1)
loss = nn.MSELoss()(m(torch.tensor([[1.]])), torch.tensor([[0.]])); loss.backward()   # d/dw (w*1)^2 = 2w = 4
opt.step()
check("SGD step: w = 2 - 0.1*4 = 1.6", abs(float(m.weight) - 1.6) < 1e-6)

# ===== 3. Instructor's regression recipe =====
torch.manual_seed(0)
X = torch.randn(200, 3)
w_true = torch.tensor([2.0, -1.0, 0.5]); b_true = 1.0
y = (X @ w_true + b_true + 0.1 * torch.randn(200)).unsqueeze(1)
check("X (200,3) and y (200,1)", X.shape == (200, 3) and y.shape == (200, 1))
lin = nn.Linear(3, 1); lossf = nn.MSELoss(); opt = optim.SGD(lin.parameters(), lr=0.1); hist = []
for epoch in range(200):
    opt.zero_grad(); loss = lossf(lin(X), y); loss.backward(); opt.step(); hist.append(loss.item())
check("regression loss drops hugely", hist[-1] < 0.05 * hist[0], (round(hist[0], 3), round(hist[-1], 4)))
check("learned weights close to the truth (2, -1, 0.5) and bias 1",
      torch.allclose(lin.weight.detach().flatten(), w_true, atol=0.05) and abs(float(lin.bias) - 1.0) < 0.05,
      [round(v, 2) for v in lin.weight.detach().flatten().tolist()])

# with a hidden layer (Sequential)
torch.manual_seed(1)
seq = nn.Sequential(nn.Linear(3, 8), nn.ReLU(), nn.Linear(8, 1))
opt = optim.Adam(seq.parameters(), lr=0.01); h2 = []
for epoch in range(300):
    opt.zero_grad(); loss = lossf(seq(X), y); loss.backward(); opt.step(); h2.append(loss.item())
check("Sequential + Adam also learns", h2[-1] < 0.1 * h2[0], (round(h2[0], 3), round(h2[-1], 4)))

# ===== 4. Twist variations =====
# T1: different layer sizes 8 -> 4 -> 1
net = nn.Sequential(nn.Linear(8, 4), nn.ReLU(), nn.Linear(4, 1))
check("twist: 8->4->1 on (50,8) gives (50,1)", net(torch.randn(50, 8)).shape == (50, 1))

# T2: binary classification: sigmoid + BCELoss, target 0/1
torch.manual_seed(3)
Xc = torch.randn(300, 2); yc = ((Xc[:, 0] + Xc[:, 1]) > 0).float().unsqueeze(1)
clf = nn.Sequential(nn.Linear(2, 4), nn.ReLU(), nn.Linear(4, 1), nn.Sigmoid())
bce = nn.BCELoss(); opt = optim.Adam(clf.parameters(), lr=0.05)
for epoch in range(100):
    opt.zero_grad(); loss = bce(clf(Xc), yc); loss.backward(); opt.step()
acc = ((clf(Xc) > 0.5).float() == yc).float().mean().item()
check("twist: BCELoss classifier reaches > 90% accuracy", acc > 0.9, round(acc, 3))

# T3: train/test split, evaluate with no_grad
Xtr, Xte, ytr, yte = X[:150], X[150:], y[:150], y[150:]
lin2 = nn.Linear(3, 1); opt = optim.SGD(lin2.parameters(), lr=0.1)
for epoch in range(200):
    opt.zero_grad(); lossf(lin2(Xtr), ytr).backward(); opt.step()
with torch.no_grad():
    test_loss = lossf(lin2(Xte), yte).item()
check("twist: test loss is small when training worked", test_loss < 0.05, round(test_loss, 4))

# T4: track train and test loss together
tr_hist, te_hist = [], []
lin3 = nn.Linear(3, 1); opt = optim.SGD(lin3.parameters(), lr=0.1)
for epoch in range(30):
    opt.zero_grad(); l = lossf(lin3(Xtr), ytr); l.backward(); opt.step()
    tr_hist.append(l.item())
    with torch.no_grad(): te_hist.append(lossf(lin3(Xte), yte).item())
check("twist: two loss curves of equal length", len(tr_hist) == len(te_hist) == 30)

# T5: seed gives the same numbers
torch.manual_seed(7); a = torch.randn(3)
torch.manual_seed(7); b = torch.randn(3)
check("same seed -> identical random numbers", torch.equal(a, b))

# T6: predict one new sample
with torch.no_grad():
    pred = lin(torch.tensor([[1.0, 1.0, 1.0]])).item()
check("predict for [1,1,1] is about 2 - 1 + 0.5 + 1 = 2.5", abs(pred - 2.5) < 0.1, round(pred, 3))

print(f"\nALL {n} CHECKS PASSED")
