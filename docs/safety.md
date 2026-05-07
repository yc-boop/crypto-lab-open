# Safety Notes

本仓库用于密码学教学和实验复现，不用于未授权攻击、绕过访问控制或真实系统入侵。

## Toy implementation 与 production code

- Toy implementation 用于展示数学结构和算法流程，通常缺少侧信道防护、参数校验和工程安全细节。
- Production code 应优先使用维护良好的成熟密码学库，例如 Python 的 `cryptography`。

## 提交内容要求

请不要提交：

- 针对真实目标的攻击脚本
- 密码抓取、凭证窃取、后门、规避检测代码
- 任何鼓励未授权访问的教程或流程

可以提交：

- 数学推导
- 玩具参数下的算法演示
- CTF/靶场/本地环境中的概念解释
- 安全 API 的正确调用示例
