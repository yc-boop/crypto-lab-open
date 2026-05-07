# 04 RSA Toy

## 学习目标

- 理解 RSA 的 key generation、encrypt、decrypt 基本流程
- 认识小参数 RSA 完全不安全
- 理解真实系统为什么需要 padding，例如 OAEP

## 运行

```bash
python experiments/04-rsa-toy/rsa_toy.py
```

## 安全提示

本实验使用极小素数，只适合教学。真实系统必须使用成熟库和安全 padding。
