import os
import re
import time
import math
import random
import json
import sys
if os.name == "nt":
    import msvcrt
else:
    import termios
    import tty

print(r"""    ___            __                    ___     ____
   /   |   _____  / /_   _____  ____    /   |   /  _/
  / /| |  / ___/ / __/  / ___/ / __ \  / /| |   / /  
 / ___ | (__  ) / /_   / /    / /_/ / / ___ | _/ /   
/_/  |_|/____/  \__/  /_/     \____/ /_/  |_|/___/      
███████████████████████████████████████▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒░▒░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░▒▒▒▒▒░░░░░
█████████████████████████████████████▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░▒▒▒░░░
████████████████████████████████████▓▓▓▓▓▓▓▓▓▒▓▒▒▒░░▒░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░▒▒░░░░
███████████████████████████████████▓▓▓▓▓▓▓▓▒▓░▒▒▒░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
██████████████████████████████████▓▓▓▓▓▓▓▓▒▒▒▒░▒▒▒░░░▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░▒▒▒▒▒▒▒▒
█████████████████████████████████▓▓▓▓▓▓▒▓▓▒▒▒░░░▒░░▒▒▒▒▒░▒▒▒▒▒░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░░░░░
███████████████████████████████▓▓▓▓▓▓▓▒▒▒▒▒░░░░▒░░▒▒▒▒▒▒▒▒▒▒░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░░░
██████████████████████████████▓▓▓▓▓▓▓▓▒▒▒▒▒░░░▒░░▒▒▒▒▒▒▒▒▒░░░░░░▒▒▒▒▒▒▒▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░░
██████████████████████████████▓▓▓▓▓▓▓▒░░▒░░░░░░▒▒▒▒▒▒▒▒▒▒░░░░░▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░
██████████████████████████████▓▓▓▓▓▓▒▒▒▒░░░░░▒▒▒▒▒▒▒▒▒▒▒░░░░░▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░
█████████████████████████████▓▓▓▓▓▒▒░░▒░░░░░░▒▒▒▒▒▒▒▒▒▒░░░░░░▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░░
███████████████████████████▓▓▓▓▓▓▒▒▒▒░░░░░░░▒▒▒▒▒▒▒▒▒▒░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░░░░░
██████████████████████████▓▓▓▓▓▒▒▒▒▒░░░░░░░░▒░▒▒▒▒▒▒░░░░░░░░▒▒▒▒▒░░░▒▒▒▒▒▒▒▒▒▒▒▒░░░░░░░░░░░░░░░░░░░▒
████████████████████████▓▓▓▓▓▓▒▒▒▒▒▒░░░░░▒▒░▒▒▒▒▒░░░░░░░░░░░▒░░░░░░░░░░▒░░░░░░░░░▒▒▒▒░░░░▒▒░▒▒▒▒▒▒▒▒
██████████████████████▓▓▓▒▒▒▒▒▒▒▒▒░░░▒░░░░▒▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒░░░▒▒░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
██████████████████▓▓▓▓▓▓▒▒▒░▒▒░░░░░░░░░▒▒░▒░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░▒▒▒
████████████████▓▓▓▓▓▓▓▒▒▒▒▒░░░░░░░▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒░░░░▒▒
█████████████▓▓▓▓▓▓▓▒▒▒▒▒▒░░░░░▒▒▒▒▒▒▒░░░░░░░░░░░░▒▒░▒▒▒▒▒░▒▒░▒▒▒▒▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒░░░░▒▒
██████████▓▓▓▓▒▒▒▒▒▒▒░▒▒░░▒▒▒▒▒▒▓▓▓░░░░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒░▒░░▒▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒░░░▒▒▒▒
███████▓▓▒▒▒▒▒░░▒▒▒▒▒▒░▒▒▒▒▒▒▓▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓▓▓▓▓▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒░░░▒▒▒▒
████▓▓▓▓▒▒▒▒▒▒░░░▒▒▒▒▒▒▒▒▒▒▒▓▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒░▒▒▒▓▒▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒░▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒░░░░▒▒▒▒▒▓
█▓▓▓▓▓▓▒▒▒▒░░░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒░░░░▒░▒▒▒▒▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒░░░░░▒░▒▒▒▓▓
▓▓▓▒▓▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░▒▒▒▒▒▒▓▒▓▓▓▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒░░▒░░▒░▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░░▒▒▒▒▒▒▓▓▓▓
▓▓▓▓▒▒▒░░▒▒▒▒▒▒▓▓▓▒▒▓▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒░▒▒░░░▒▒░░░░░▒▒▒░▒░░░░░░▒▒▒░▒▓▓▓▓▓▓
▓▓▓▓▓▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓███▓███████████████████▓█▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒░░░▒░░░░░░░░░░░░░░░░░▒░▒▒▓▓▓▓▓▓▓▓
▒▒▓▓▒▒▓▓▓▓▓▓▓▓▓██████████████████████████████████████▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒░░░░░▒▒▒▒▒▒▒░▒░░░░░▒▓▓▓▓▓▓▓▓▓▓▓
▓▓██▓█▓▓▓████████████████████████████████████████████████▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒▒▒░░░░░░░▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓
████████████████████████████████████████████████████████████▓▓▓▓▓▓▓▓▓▓▓▒▓▓▓▓▓▓▓▓▓▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
██████████████████████████████████████████████████████████████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓███
██████████████████████████████████████████████████████████████████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█▓██████""")

users_file = "users.txt"
users = {"EliVo24": "2409", "test": "test123"}

if os.path.exists(users_file):
    with open(users_file, "r", encoding="utf-8") as file:
        for line in file:
            if ":" in line:
                u, p = line.rstrip("\n").split(":", 1)
                users[u] = p

model_banners = {
    "/1": r"""    ___         __             ___    ____  ___    ____ 
   /   |  _____/ /__________  /   |  /  _/ <  /   / __ \
  / /| | / ___/ __/ ___/ __ \/ /| |  / /   / /   / / / /
 / ___ |(__  ) /_/ /  / /_/ / ___ |_/ /   / /  _/ /_/ / 
/_/  |_/____/\__/_/   \____/_/  |_/___/  /_/  (_)____/
                    AstroAI 1.0""",
    "/1b": r"""    ___         __             ___    ____  ___    ____      __         __       
   /   |  _____/ /__________  /   |  /  _/ <  /   / __ \    / /_  ___  / /_____ _
  / /| | / ___/ __/ ___/ __ \/ /| |  / /   / /   / / / /   / __ \/ _ \/ __/ __ `/
 / ___ |(__  ) /_/ /  / /_/ / ___ |_/ /   / /  _/ /_/ /   / /_/ /  __/ /_/ /_/ / 
/_/  |_/____/\__/_/   \____/_/  |_/___/  /_/  (_)____/   /_.___/\___/\__/\__,_/
                             AstroAI 1.0 beta"""
}
class AstroNet:
    def __init__(self, name, weights_path, corpus_path, always_breed=False, emb_dim=16, hidden_dim=32):
        self.name = name
        self.weights_path = weights_path
        self.corpus_path = corpus_path
        self.always_breed = always_breed
        self.emb_dim = emb_dim
        self.hidden_dim = hidden_dim
        self.vocab = []
        self.word2idx = {}
        self.E = []
        self.W1, self.b1 = [], []
        self.W2, self.b2 = [], []
        self.W3, self.b3 = [], []

    def build_vocab(self, tokens):
        unique = list(dict.fromkeys(tokens))
        if unique == self.vocab and self.E:
            return
        self.vocab = unique
        self.word2idx = {w: i for i, w in enumerate(unique)}
        V = len(unique)
        in_dim = self.emb_dim * 2
        self.E = [[random.uniform(-0.1, 0.1) for _ in range(self.emb_dim)] for _ in range(V)]
        self.W1 = [[random.uniform(-0.1, 0.1) for _ in range(in_dim)] for _ in range(self.hidden_dim)]
        self.b1 = [0.0] * self.hidden_dim
        self.W2 = [[random.uniform(-0.1, 0.1) for _ in range(self.hidden_dim)] for _ in range(self.hidden_dim)]
        self.b2 = [0.0] * self.hidden_dim
        self.W3 = [[random.uniform(-0.1, 0.1) for _ in range(self.hidden_dim)] for _ in range(V)]
        self.b3 = [0.0] * V

    def get_genome(self):
        return {
            "E": [row[:] for row in self.E],
            "W1": [row[:] for row in self.W1], "b1": self.b1[:],
            "W2": [row[:] for row in self.W2], "b2": self.b2[:],
            "W3": [row[:] for row in self.W3], "b3": self.b3[:]
        }

    def set_genome(self, g):
        self.E = [row[:] for row in g["E"]]
        self.W1 = [row[:] for row in g["W1"]]
        self.b1 = g["b1"][:]
        self.W2 = [row[:] for row in g["W2"]]
        self.b2 = g["b2"][:]
        self.W3 = [row[:] for row in g["W3"]]
        self.b3 = g["b3"][:]

    def breed(self, p1, p2):
        child = {}
        for k in ["E", "W1", "W2", "W3"]:
            child[k] = [p1[k][i][:] if random.random() < 0.5 else p2[k][i][:] for i in range(len(p1[k]))]
        for k in ["b1", "b2", "b3"]:
            child[k] = [p1[k][i] if random.random() < 0.5 else p2[k][i] for i in range(len(p1[k]))]
        return child

    def mutate(self, rate=0.08, strength=0.05):
        for layer in [self.E, self.W1, self.W2, self.W3]:
            for row in layer:
                for j in range(len(row)):
                    if random.random() < rate:
                        row[j] += random.uniform(-strength, strength)
        for bias in [self.b1, self.b2, self.b3]:
            for j in range(len(bias)):
                if random.random() < rate:
                    bias[j] += random.uniform(-strength, strength)

    def forward(self, i1, i2):
        x = self.E[i1] + self.E[i2]
        h1 = [math.tanh(self.b1[j] + sum(self.W1[j][k] * x[k] for k in range(len(x)))) for j in range(self.hidden_dim)]
        h2 = [math.tanh(self.b2[j] + sum(self.W2[j][k] * h1[k] for k in range(self.hidden_dim))) for j in range(self.hidden_dim)]
        logits = [self.b3[v] + sum(self.W3[v][j] * h2[j] for j in range(self.hidden_dim)) for v in range(len(self.vocab))]
        max_l = max(logits)
        exps = [math.exp(l - max_l) for l in logits]
        sum_e = sum(exps)
        probs = [e / sum_e for e in exps]
        return x, h1, h2, probs
    def train(self, tokens, epochs=50, lr=0.05):
        if len(tokens) < 3:
            print(f"Not enough tokens for {self.name} (need at least 3). Use /learn <text>.")
            return
        self.build_vocab(tokens)
        V = len(self.vocab)
        pairs = [(self.word2idx[tokens[i]], self.word2idx[tokens[i+1]], self.word2idx[tokens[i+2]]) for i in range(len(tokens) - 2)]
        total_pairs = len(pairs)
        step_print = max(1, total_pairs // 10)
        neg_samples = min(50, V - 1)
        best_loss = float("inf")
        stagnant_epochs = 0
        pool = []
        pool_size = 4

        mode_str = "Continuous Breeding" if self.always_breed else "Stagnation Breeding"
        print(f"Training {self.name} [{mode_str}] on {total_pairs} sequences...")
        try:
            for ep in range(1, epochs + 1):
                bred_tag = ""
                if self.always_breed and len(pool) >= 2:
                    p1, p2 = random.sample(pool, 2)
                    self.set_genome(self.breed(p1[1], p2[1]))
                    self.mutate(rate=0.05, strength=0.03)
                    bred_tag = " [BRED]"

                current_lr = lr * (1.0 - (ep - 1) / (epochs * 1.1))
                total_loss = 0.0
                for idx, (i1, i2, target) in enumerate(pairs):
                    if idx % step_print == 0:
                        print(f"\rEpoch {ep}/{epochs} [{int(idx / total_pairs * 100)}%]", end="", flush=True)

                    x = self.E[i1] + self.E[i2]
                    h1 = [math.tanh(self.b1[j] + sum(self.W1[j][k] * x[k] for k in range(len(x)))) for j in range(self.hidden_dim)]
                    h2 = [math.tanh(self.b2[j] + sum(self.W2[j][k] * h1[k] for k in range(self.hidden_dim))) for j in range(self.hidden_dim)]

                    sampled = [target] + random.sample(range(V), neg_samples)
                    logits = [self.b3[v] + sum(self.W3[v][j] * h2[j] for j in range(self.hidden_dim)) for v in sampled]
                    max_l = max(logits)
                    exps = [math.exp(l - max_l) for l in logits]
                    sum_e = sum(exps)
                    probs = [e / sum_e for e in exps]

                    total_loss -= math.log(max(probs[0], 1e-9))

                    dh2 = [0.0] * self.hidden_dim
                    for s_i, v in enumerate(sampled):
                        dl = probs[s_i] - (1.0 if s_i == 0 else 0.0)
                        self.b3[v] -= current_lr * dl
                        w3_v = self.W3[v]
                        for j in range(self.hidden_dim):
                            dh2[j] += dl * w3_v[j]
                            w3_v[j] -= current_lr * dl * h2[j]

                    dh1 = [0.0] * self.hidden_dim
                    for j in range(self.hidden_dim):
                        dtanh2 = dh2[j] * (1.0 - h2[j] ** 2)
                        self.b2[j] -= current_lr * dtanh2
                        w2_j = self.W2[j]
                        for k in range(self.hidden_dim):
                            dh1[k] += dtanh2 * w2_j[k]
                            w2_j[k] -= current_lr * dtanh2 * h1[k]

                    dx = [0.0] * len(x)
                    for j in range(self.hidden_dim):
                        dtanh1 = dh1[j] * (1.0 - h1[j] ** 2)
                        self.b1[j] -= current_lr * dtanh1
                        w1_j = self.W1[j]
                        for k in range(len(x)):
                            dx[k] += dtanh1 * w1_j[k]
                            w1_j[k] -= current_lr * dtanh1 * x[k]

                    for k in range(self.emb_dim):
                        self.E[i1][k] -= current_lr * dx[k]
                        self.E[i2][k] -= current_lr * dx[k + self.emb_dim]

                avg_loss = total_loss / total_pairs
                status_tag = bred_tag

                if len(pool) < pool_size or avg_loss < pool[-1][0]:
                    pool.append((avg_loss, self.get_genome()))
                    pool.sort(key=lambda item: item[0])
                    pool = pool[:pool_size]

                if avg_loss < best_loss:
                    best_loss = avg_loss
                    self.save()
                    stagnant_epochs = 0
                    status_tag += f" [BEST SAVED | Pool: {len(pool)}/{pool_size}]"
                else:
                    stagnant_epochs += 1
                    if not self.always_breed and stagnant_epochs >= 4:
                        if len(pool) >= 2:
                            p1, p2 = random.sample(pool, 2)
                            self.set_genome(self.breed(p1[1], p2[1]))
                            self.mutate(rate=0.12, strength=0.08)
                            status_tag += " [BRED & MUTATED!]"
                        else:
                            self.mutate(rate=0.12, strength=0.08)
                            status_tag += " [DEEP MUTATED!]"
                        stagnant_epochs = 0

                print(f"\rEpoch {ep}/{epochs} [100%] | Loss: {avg_loss:.4f}{status_tag}")
        except KeyboardInterrupt:
            print("\nTraining paused by user.")
        self.load()
        print(f"Training finished! Best Loss restored: {best_loss:.4f}")

    def generate(self, seed_tokens, min_len=12, max_len=40, temp=0.7):
        if not self.vocab or not self.E:
            return f"[Model {self.name} is not trained yet. Type /cmd{self.name} and use /learn and /train]"
        clean_seeds = [t for t in seed_tokens if not t.isspace()]
        w1 = clean_seeds[-2] if len(clean_seeds) >= 2 and clean_seeds[-2] in self.word2idx else random.choice(self.vocab)
        w2 = clean_seeds[-1] if len(clean_seeds) >= 1 and clean_seeds[-1] in self.word2idx else random.choice(self.vocab)
        out = []
        for step in range(max_len):
            _, _, _, probs = self.forward(self.word2idx[w1], self.word2idx[w2])
            scaled = [p ** (1.0 / temp) for p in probs]
            s = sum(scaled)
            scaled = [p / s for p in scaled]
            nxt = random.choices(self.vocab, weights=scaled, k=1)[0]
            out.append(nxt)
            w1, w2 = w2, nxt
            if step >= min_len and nxt in [".", "?", "!"]:
                break
        text = " ".join(out)
        text = re.sub(r"\s+([,.!?;:])", r"\1", text)
        if text and text[-1] not in [".", "?", "!"]:
            text += "."
        return text

    def save(self):
        data = {"vocab": self.vocab, "E": self.E, "W1": self.W1, "b1": self.b1, "W2": self.W2, "b2": self.b2, "W3": self.W3, "b3": self.b3}
        with open(self.weights_path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def load(self):
        if os.path.exists(self.weights_path):
            with open(self.weights_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if "W3" not in data:
                return False
            self.vocab = data["vocab"]
            self.word2idx = {w: i for i, w in enumerate(self.vocab)}
            self.E, self.W1, self.b1 = data["E"], data["W1"], data["b1"]
            self.W2, self.b2, self.W3, self.b3 = data["W2"], data["b2"], data["W3"], data["b3"]
            return True
        return False

net_1 = AstroNet("/1", "weights_1.json", "corpus.txt", always_breed=True)
net_1.load()

net_1b = AstroNet("/1b", "weights_1b.json", "corpus.txt", always_breed=False)
net_1b.load()


models_map = {"/1": net_1, "/1b": net_1b}
def run_model_cmd(net, fallback_tokens_file):
    print(f"\n--- AstroAI {net.name} Command Line ---")
    print("Commands: /learn <text>, /train <epochs>, /stats, /clear, /help, /back")
    while True:
        c = input(f"[CMD{net.name}] > ").strip()
        c_low = c.lower()

        if c_low in ["/back", "exit"]:
            print("Returning to System CMD...\n")
            break
        elif c_low == "/help":
            print(f"Available commands for {net.name}:")
            print("  /learn <text>    - add text to training corpus")
            print("  /train <epochs>  - train neural network (e.g. /train 50)")
            print("  /stats           - show model vocabulary size")
            print("  /clear           - clear model training corpus")
            print("  /back            - return to System CMD")
        elif c_low == "/stats":
            print(f"--- {net.name} Stats ---")
            print(f"Trained vocab:   {len(net.vocab)} tokens")
            print(f"Always breed:    {net.always_breed}")
        elif c_low.startswith("/learn "):
            arg = c[7:].strip()
            if arg:
                with open(net.corpus_path, "a", encoding="utf-8") as f:
                    f.write(arg + " ")
                print(f"[{net.name}] Added to {net.corpus_path}!")
            else:
                print("Usage: /learn <text>")
        elif c_low.startswith("/train"):
            parts = c.split()
            ep = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 50
            source = net.corpus_path if os.path.exists(net.corpus_path) and os.path.getsize(net.corpus_path) > 0 else fallback_tokens_file
            if os.path.exists(source):
                with open(source, "r", encoding="utf-8") as f:
                    raw_text = f.read()
                all_tokens = [t for t in re.findall(r"[a-zA-Z]+|[0-9]+|[^\w\s]|[^\x00-\x7F]", raw_text) if not t.isspace()]
                print(f"Training {net.name} from: {source}")
                net.train(all_tokens, epochs=ep)
            else:
                print("No training data found. Use /learn <text> first.")
        elif c_low == "/clear":
            if os.path.exists(net.corpus_path):
                open(net.corpus_path, "w", encoding="utf-8").close()
                print(f"[{net.name}] {net.corpus_path} cleared.")
            else:
                print("Nothing to clear.")
        else:
            print("Unknown command. Type /help for list of commands.")

def run_cmd(file_path, existing_items, current_user):
    print("\n--- AstroAI System Command Line ---")
    print("Commands: /1, /1b, /tokens.txt, /users.txt, /stats, /delete <token>, /clear <tokens|users>, /help, /back")
    while True:
        c = input("[CMD] > ").strip()
        c_low = c.lower()

        if c_low in ["/back", "exit"]:
            print("Returning to chat...\n")
            break
        elif c_low in models_map:
            run_model_cmd(models_map[c_low], file_path)
        elif c_low == "/help":
            print("Available commands:")
            print("  /1                     - open /1 model command line")
            print("  /1b                    - open /1b model command line")
            print("  /tokens.txt            - show saved tokens")
            print("  /users.txt             - show registered users (admin only)")
            print("  /stats                 - show system statistics")
            print("  /delete <token>        - remove a specific token")
            print("  /clear <tokens|users>  - clear tokens or registered users")
            print("  /back                  - return to chat")
        elif c_low == "/stats":
            print("--- System Stats ---")
            print(f"Logged in as:  {current_user}")
            print(f"Total users:   {len(users)}")
            print(f"Unique tokens: {len(existing_items)}")
            print(f"/1 Vocab:      {len(net_1.vocab)} trained tokens")
            print(f"/1b Vocab:     {len(net_1b.vocab)} trained tokens")
        elif c_low.startswith("/delete "):
            target = c[8:]
            if target in existing_items:
                existing_items.remove(target)
                with open(file_path, "w", encoding="utf-8") as f:
                    for item in existing_items:
                        f.write(item + "\n")
                print(f"Token '{target}' deleted.")
            else:
                print(f"Token '{target}' not found.")
        elif c_low == "/tokens.txt":
            if os.path.exists(file_path):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                print("--- tokens.txt ---")
                print(content[:1000] + ("\n... (truncated)" if len(content) > 1000 else ""))
                print(f"Total unique tokens: {len(existing_items)}")
            else:
                print("tokens.txt does not exist yet.")
        elif c_low == "/users.txt":
            if current_user != "EliVo24":
                print("Access denied! Admin privileges required.")
            elif os.path.exists(users_file):
                with open(users_file, "r", encoding="utf-8") as f:
                    content = f.read()
                print("--- users.txt ---")
                print(content if content else "(file is empty)")
            else:
                print("users.txt does not exist yet.")
        elif c_low == "/clear":
            print("Specify what to clear: /clear tokens or /clear users")
        elif c_low == "/clear tokens":
            if os.path.exists(file_path):
                open(file_path, "w", encoding="utf-8").close()
                existing_items.clear()
                print("tokens.txt has been cleared.")
            else:
                print("Nothing to clear.")
        elif c_low == "/clear users":
            if current_user != "EliVo24":
                print("Access denied! Admin privileges required.")
            elif os.path.exists(users_file):
                open(users_file, "w", encoding="utf-8").close()
                users.clear()
                users.update({"EliVo24": "2409", "test": "test123"})
                print("users.txt has been cleared.")
            else:
                print("Nothing to clear.")
        else:
            print("Unknown command. Type /help for list of commands.")

def input_password(prompt="Please enter your password: "):
    if not sys.stdin.isatty():
        return input(prompt)

    print(prompt, end="", flush=True)
    chars = []

    if os.name == "nt":
        while True:
            ch = msvcrt.getwch()
            if ch in ("\r", "\n"):
                print()
                break
            if ch == "\x03":
                raise KeyboardInterrupt
            if ch == "\b":
                if chars:
                    chars.pop()
                    print("\b \b", end="", flush=True)
            else:
                chars.append(ch)
                print("*", end="", flush=True)
    else:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            while True:
                ch = sys.stdin.read(1)
                if ch in ("\r", "\n"):
                    print()
                    break
                if ch == "\x03":
                    raise KeyboardInterrupt
                if ch in ("\x7f", "\b"):
                    if chars:
                        chars.pop()
                        sys.stdout.write("\b \b")
                        sys.stdout.flush()
                else:
                    chars.append(ch)
                    sys.stdout.write("*")
                    sys.stdout.flush()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    return "".join(chars)

while True:
    print("\nfor logIN type 1 for SignUP type 2 (or 'exit' to quit)")
    ls = input("> ").strip().lower()

    if ls == "exit":
        break

    logged_in_user = None

    if ls == "1":
        username = input("Please enter your username: ")
        password = input_password("Please enter your password: ")

        if username in users and users[username] == password:
            logged_in_user = username
        else:
            print("login failed, please try again")

    elif ls == "2":
        newusername = input("Please enter your username: ")
        newpassword = input_password("Please enter your password: ")

        if newusername in users:
            print("Username already exists! Please try again.")
        else:
            with open(users_file, "a", encoding="utf-8") as file:
                file.write(f"{newusername}:{newpassword}\n")
            users[newusername] = newpassword
            print("Account created!")
            logged_in_user = newusername

    if logged_in_user:
        print("successfully logged in")
        print("")
        print(f"Welcome {logged_in_user}")

        while True:
            print(f"Available models: {', '.join(model_banners.keys())}")
            model = input("Select model > ").strip()
            if model in model_banners:
                print(f"Loading model {model}...")
                time.sleep(1.2)
                print(model_banners[model])
                break
            else:
                print("Invalid model, please try again.")

        print("(commands: /cmd, /model, /logout, /exit)")

        file_path = "tokens.txt"
        existing_items = set()
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as file:
                existing_items = {line.rstrip("\n") for line in file}

        exit_program = False

        while True:
            prompt = input(f"[{model}] > ")
            stripped = prompt.strip()
            cmd = stripped.lower()

            if cmd == "/exit":
                exit_program = True
                break

            if cmd == "/logout":
                print(f"Logged out from {logged_in_user}.")
                break

            if cmd == "/cmd":
                run_cmd(file_path, existing_items, logged_in_user)
                continue

            if cmd in model_banners:
                model = cmd
                print(f"Loading model {model}...")
                time.sleep(1.2)
                print(model_banners[model])
                continue

            if cmd == "/model":
                while True:
                    print(f"Available models: {', '.join(model_banners.keys())}")
                    new_model = input("Select model > ").strip()
                    if new_model in model_banners:
                        model = new_model
                        print(f"Loading model {model}...")
                        time.sleep(1.2)
                        print(model_banners[model])
                        break
                    else:
                        print("Invalid model, please try again.")
                continue

            tokeny = re.findall(r"[a-zA-Z]+|[0-9]+|[^\w\s]|\s+|[^\x00-\x7F]", prompt)
            pocet_tokenu = len(tokeny)

            print(f"charakters:   {len(prompt)}")
            print(f"words:        {len(prompt.split())}")
            print(f"tokens:       {pocet_tokenu}")
            print(f"Token list:   {tokeny}")

            active_net = models_map[model]
            with open(active_net.corpus_path, "a", encoding="utf-8") as cf:
                cf.write(prompt + " ")

            odpoved = active_net.generate(tokeny)
            print(f"AstroAI {model}:  {odpoved}")

            with open(file_path, "a", encoding="utf-8") as file:
                for item in tokeny:
                    if item not in existing_items:
                        file.write(item + "\n")
                        existing_items.add(item)

        if exit_program:
            break
