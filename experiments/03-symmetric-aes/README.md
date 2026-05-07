# 03 Symmetric AES

## 学习目标

- 使用成熟库完成 AES-GCM 加密和认证
- 理解 nonce 不应在同一密钥下重复
- 理解 authenticated encryption 的价值

## 运行

```bash
python experiments/03-symmetric-aes/aes_gcm_demo.py
```

## 安全提示

这个示例使用 `cryptography` 库提供的 AESGCM。真实系统中还需要安全的密钥管理、随机数管理、错误处理和协议设计。
