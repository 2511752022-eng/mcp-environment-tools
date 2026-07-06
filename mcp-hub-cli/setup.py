from setuptools import setup

setup(
    name="mcp-hub",
    version="1.0.0",
    description="MCP 插件的 Git-based 包管理器 — 一条命令全自动安装/管理",
    py_modules=["mcp_hub"],
    entry_points={
        "console_scripts": [
            "mcp-hub=mcp_hub:main",
        ],
    },
    install_requires=[
        "pyyaml>=6.0",
    ],
    python_requires=">=3.10",
)
