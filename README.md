# mcp-environment-tools

中文 Windows 开发环境三件套，来自实战经验。

## 工具

### 1. fix-env — 中文 Windows 开发环境一键修复

```powershell
powershell -ExecutionPolicy Bypass -File fix-env/fix-env.ps1 -FixAll
```

8 个检测模块全自动修复：
| 模块 | 问题 | 修复方式 |
|------|------|---------|
| 中文用户名 | Go/Node/Rust cache 乱码 | HOME → `C:\claude-data` |
| 环境变量 | HOME/USERPROFILE 不一致 | 自动对齐 |
| PATH | 中文路径导致子进程乱码 | 8.3 短路径替换 |
| Git SSH | 无密钥/无 config | 自动生成 + HTTPS fallback |
| PowerShell | 编码/执行策略 | UTF-8 Profile + RemoteSigned |
| Node/Rust/Go cache | 中文路径溢出 | 迁移到英文路径 |
| 系统区域 | UTF-8 Beta 开关 | 检测 ACP，指导手动启用 |
| 工具链 | 编译器缺失 | 报告 + 下载链接 |

### 2. mcp-hub — MCP 插件包管理器

```bash
# 安装
pip install -e mcp-hub-cli/

# 一条命令装任何 MCP server
mcp-hub install https://github.com/user/mcp-server.git
mcp-hub install git@github.com:user/mcp-server.git --name my-server --timeout 900

# 管理
mcp-hub list
mcp-hub remove server-name
mcp-hub update --all
```

自动执行：git clone → 检测 Go/Node/Cargo/Python → 编译 → 复制产物到 `~/.mcp-hub/bin/` → 写入 Hermes config → 验证二进制。

### 3. true-3d-kg — 真3D知识图谱生成器

```bash
# 演示
python true-3d-kg/generate_3d_kg.py

# 从 JSON 生成
python true-3d-kg/generate_3d_kg.py --input graph.json --output graph.html --z-dimension weight
```

- Three.js ES modules（CDN，自包含 HTML）
- 三维力导向布局（x/y/z 全维度）
- CSS2DRenderer 标签 + hover 发光
- 圆柱边（粗细=权重）
- z 轴可选绑定 time/weight/none
- 布局参数可调：spring/repulsion/gravity/damping

## 源码

这三个工具来自 Claude Code + Hermes Agent 实战中遇到的真实痛点：
1. codebase-memory-mcp (Go) 在中文 Windows 下 `os.UserCacheDir()` 乱码
2. Three.js 可视化的假 3D 陷阱（z=0.0）
3. MCP 插件安装的零摩擦自动化

详见 [blog] 或直接看每个目录的源码。
