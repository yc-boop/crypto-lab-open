# Crypto Lab Open

一个面向学习、教学和实验复现的开源密码学实验仓库。

> ⚠️ 本仓库仅用于教学和研究实验。除明确标注为生产可用的库调用示例外，所有 toy implementation 都不应直接用于真实安全系统。

## 目标

- 用可运行代码解释核心密码学概念
- 给每个实验配套背景说明、任务目标和思考题
- 区分“教学实现”和“工程实践”
- 帮助初学者从古典密码、哈希、对称加密、公钥密码逐步过渡到椭圆曲线和零知识证明入门

## 实验目录

| 编号 | 主题 | 内容 |
|---|---|---|
| 01 | Classical Ciphers | Caesar、Vigenere 等古典密码 |
| 02 | Hash Functions | SHA-256 调用、雪崩效应演示 |
| 03 | Symmetric AES | AES-GCM 安全调用示例 |
| 04 | RSA Toy | 小整数 RSA 教学实现 |
| 05 | Elliptic Curve Toy | 有限域椭圆曲线点运算 |
| 06 | Zero Knowledge Toy | Schnorr 协议思想演示 |

## 快速开始

```bash
git clone https://github.com/your-name/crypto-lab-open.git
cd crypto-lab-open
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
pytest
```

运行单个实验：

```bash
python experiments/01-classical-ciphers/caesar.py
python experiments/02-hash-functions/avalanche.py
python experiments/03-symmetric-aes/aes_gcm_demo.py
```

## 推荐仓库结构

```text
crypto-lab-open/
├── README.md
├── LICENSE
├── requirements.txt
├── docs/
│   ├── safety.md
│   └── contribution-guide.md
├── experiments/
│   ├── 01-classical-ciphers/
│   ├── 02-hash-functions/
│   ├── 03-symmetric-aes/
│   ├── 04-rsa-toy/
│   ├── 05-elliptic-curve-toy/
│   └── 06-zero-knowledge-toy/
└── tests/
```

## 安全边界

本项目不包含：

- 针对真实系统的攻击脚本
- 密码窃取、绕过认证或漏洞利用代码
- 用于规避检测、隐藏行为或未授权访问的内容

本项目鼓励：

- 可验证的数学推导
- 受控环境中的教学实验
- 使用成熟库完成真实加密任务
- 清晰标注“不适合生产环境”的示例

## 贡献

欢迎提交新的实验、修正文档、增加测试或改进讲义。提交前请阅读 `docs/contribution-guide.md`。

## License

MIT
