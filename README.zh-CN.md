# Spring Boot 智能体技能

[English](README.md)

这四份免费技能可以直接阅读，也可以安装到支持 SKILL.md 的编程助手中。

| 任务 | 建议提供的上下文 |
| --- | --- |
| [选择测试范围](skills/spring-boot-test-slice-chooser/SKILL.md) | Spring Boot 版本、待测类和希望验证的行为 |
| [排查模型调用浪费](skills/spring-boot-llm-waste-checklist/SKILL.md) | 脱敏后的请求构造、缓存和重试逻辑 |
| [发布前安全自查](skills/spring-boot-security-checklist/SKILL.md) | 脱敏配置和预期权限规则 |
| [评估后量子迁移准备情况](skills/spring-boot-pq-migration-checklist/SKILL.md) | JDK 版本、协议与证书类型清单 |

## 安装和试用

有 Node.js 的用户可在目标项目中运行以下命令，按提示选择技能和客户端。

```sh
npx skills add brianwang1226/spring-boot-agent-skills
```

也可以将所需的技能目录复制到项目的 `.agents/skills/` 中供 Codex 使用。开启新会话后试试这个问题。

> 使用 spring-boot-test-slice-chooser。项目使用 Spring Boot 3.4 和 Spring MVC。我只想验证订单接口收到无效参数时返回 400，应该加载哪些组件？请说明如何隔离订单服务。

预期建议为 `@WebMvcTest` 和 `MockMvc`，并用 `@MockitoBean` 替换订单服务。如果还要验证真实数据库的约束，需要另行设计持久层测试。

## 离线示例和自测

在本仓库根目录用 Python 3.9 或更新版本运行，无需 API 密钥。

```sh
python3 examples/slices.py controller
python3 examples/slices.py dialect
python3 -m unittest discover -s tests -v
```

示例按英文关键词查询技能原文中的决策表。测试检查技能元数据、中文目录和典型查询结果，未运行 Java 项目或评测模型。

本仓库的免费技能采用 [MIT 许可](LICENSE)。另行销售的完整版适用各自商店条款。
