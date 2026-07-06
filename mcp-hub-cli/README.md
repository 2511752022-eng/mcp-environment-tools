# mcp-hub — MCP 插件包管理器

Git-based 的 MCP 插件包管理器，一条命令完成安装、编译、配置全流程。

## 命令

```bash
# 安装 MCP 插件
mcp-hub install <repo-url> [--name <name>]

# 列出已安装插件
mcp-hub list

# 卸载插件
mcp-hub remove <name>

# 更新插件
mcp-hub update [--all]
mcp-hub update <name>
```

## 全自动安装流程

1. `git clone` (SSH 失败自动 fallback HTTPS)
2. 自动检测项目类型编译 (Go / Node / Cargo / Python)
3. 复制编译产物到 `~/.mcp-hub/bin/<name>/`
4. 自动配置 Hermes config (`~/.hermes/config.yaml`)
5. 验证并输出安装报告
