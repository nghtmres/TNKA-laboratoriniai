"""Implement the three attention steps. The rest of the GPT is provided."""
import math
import torch
from torch import nn

class CausalAttention(nn.Module):
    def __init__(self, dim, heads):
        super().__init__()
        assert dim % heads == 0
        self.heads = heads
        self.d = dim // heads
        self.qkv = nn.Linear(dim, 3 * dim)
        self.out = nn.Linear(dim, dim)

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = [a.reshape(b, t, self.heads, self.d).transpose(1, 2) for a in self.qkv(x).chunk(3, -1)]
        # TODO 1: calculate scaled QK scores, shape [batch, heads, time, time].
        scores = (q @ k.transpose(-2, -1)) / math.sqrt(self.d)
        # TODO 2: apply a causal future mask BEFORE softmax over the last axis.
        mask = torch.triu(torch.ones((t, t), device=x.device, dtype=torch.bool), diagonal=1)
        scores = scores.masked_fill(mask, float('-inf'))
        probs = torch.softmax(scores, dim=-1)
        # TODO 3: combine probabilities with V, merge heads, apply self.out.
        out = (probs @ v).transpose(1, 2).reshape(b, t, d)
        return self.out(out)