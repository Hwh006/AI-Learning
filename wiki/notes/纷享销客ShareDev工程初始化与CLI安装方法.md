---
type: note
note_type: methodology
title: 纷享销客ShareDev工程初始化与CLI安装方法
tags: [纷享销客, ShareDev, CLI安装, 工程初始化, sharedev-init, enterpriseRoot, Node.js]
sources: [wiki/sources/纷享销客-AI智能配置开发套件.md]
author: human
version: 1
status: draft
searchable: true
created: 2026-11-11
---
# 纷享销客ShareDev工程初始化与CLI安装方法

> 按帮助页提供的环境要求安装本地AI编程助手和CLI，准备租户配置后运行sharedev-init；确认初始化产物后，远端CLI操作在enterpriseRoot内执行。

## 关联 Wiki

- [[纷享销客AI智能配置开发套件]]
- [[纷享销客-AI智能配置开发套件]]
- [[纷享销客ShareDev需求分类与技能链编排机制]]

## 适用场景与问题

准备按纷享销客帮助页使用ShareDev配置、APL或PWC技能时，按本方法检查工作区、CLI、初始化包和远端操作目录。页面示例有固定版本和下载地址，本文按2026-10-20页面状态记录，没有独立验证其当前可用性。[纷享销客AI智能配置开发套件原文，第 65 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:65>)

## 安装前准备

1. 选择本地AI编程助手。帮助页列出WorkBuddy、Trae SOLO Desktop、Codex和Claude Code，并指出工具适合场景不同；按当前团队环境选择，不必安装全部工具。[纷享销客AI智能配置开发套件原文，第 67 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:67>)
2. 检查CLI环境要求：页面标注Node.js至少22.0.0，npm至少8、pnpm至少8或Yarn至少2。版本值以该帮助页为准，安装前应核对当前CLI文档。[纷享销客AI智能配置开发套件原文，第 92 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:92>) [纷享销客AI智能配置开发套件原文，第 93 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:93>)
3. 使用帮助页列出的npm全局安装、macOS/Linux/WSL安装脚本或Windows PowerShell安装脚本之一；随后运行`sharedev -v`核对是否无错误并返回该页面所示`0.0.x-rc.x`格式。[纷享销客AI智能配置开发套件原文，第 102 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:102>) [纷享销客AI智能配置开发套件原文，第 130 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:130>)

## 下载并初始化工程

下载`sharedev-init.zip`并放入准备作为工程根目录的文件夹。初始化前确认：当前目录位于项目根目录或能明确根目录；项目根目录存在`settings.json`；目标平台、执行模式和安装范围已经明确。原文settings示例包含凭据样式字段；本note不复写其值，也不提供安全性或授权范围判断。[纷享销客AI智能配置开发套件原文，第 138 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:138>) [纷享销客AI智能配置开发套件原文，第 142 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:142>) [纷享销客AI智能配置开发套件原文，第 148 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:148>)

在AI智能体中安装技能包后，以`/sharedev-init 初始化当前 <工作区>`调用初始化。初始化完成后要确认工程目录中包含对象字典、APL文档、PWC文档及企业工程目录等核心资源；命令成功退出本身不足以判定完整。[纷享销客AI智能配置开发套件原文，第 178 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:178>) [纷享销客AI智能配置开发套件原文，第 1041 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1041>)

## 远端命令的执行目录

`sharedev apl push`、`sharedev pwc deploy`和`sharedev object-dev * push`等远端操作应在`enterpriseRoot`目录下运行。文档说明这些操作依赖该目录中的仓库、package和tenant-config资源；从外层工作区运行可能找不到依赖。[纷享销客AI智能配置开发套件原文，第 226 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:226>) [纷享销客AI智能配置开发套件原文，第 1065 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1065>)

## 故障与检查

Windows PowerShell运行安装脚本若遇到执行策略阻止，帮助页给出针对CurrentUser设置RemoteSigned、重新执行安装命令及之后恢复Restricted的步骤。修改执行策略会影响本机脚本运行行为，执行前需确认当前设备策略要求；本页不将它扩展成所有PowerShell安装失败的通用解决办法。[纷享销客AI智能配置开发套件原文，第 1083 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1083>) [纷享销客AI智能配置开发套件原文，第 1091 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1091>) [纷享销客AI智能配置开发套件原文，第 1099 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1099>)

## 失效边界

本方法的Node.js、包管理器、CLI版本格式、下载地址和命令来自页面标注日期为2026-10-20的帮助文档，未独立核验当前版本；安装失败时要按当前CLI文档进一步定位。初始化命令成功也不意味着核心资源已经齐全，应检查对象字典、APL文档和技能目录。[纷享销客AI智能配置开发套件原文，第 4 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:4>) [纷享销客AI智能配置开发套件原文，第 1041 行](</Users/heng/Documents/AI_Learning/raw/articles/fxiaoke-help/pages/ee88/955b/fdb3-纷享销客-AI-智能配置开发套件/article.md:1041>)

## 版本历史

| 版本 | 日期 | 改了什么 | 为什么 |
|---|---|---|---|
| v1 | 2026-11-11 | 根据2026-10-20帮助页整理环境准备、CLI与初始化检查 | 将工程准备步骤及enterpriseRoot边界整理为可复用操作方法 |
