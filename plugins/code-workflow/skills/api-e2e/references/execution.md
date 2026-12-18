# 环境、运行与验收

## 确认项目实际入口

- 打包入口：`pom.xml`、`build.gradle`、`package.json`、`Makefile`、Dockerfile 等。
- 启动入口：可执行 jar/war、`run.sh`、`start.sh`、`docker-compose.yml`、`main.py`、`server.js`、`main.go` 等。
- 端口：查 `server.port`、`PORT`、`listen`、`addr`、`bind` 或配置文件。
- 健康检查：查 `/health`、`/ping`、`/slb/health`、`/` 等真实路由。
- 依赖：JDK/Maven/Gradle、npm、Go module、模型文件、缓存、Apollo/Redis/上游数据等。
- API-only 项目：优先确认 `/docs`、`/openapi.json`、OpenAPI/Swagger 入口和真实业务接口，不要生成浏览器页面测试来替代 API E2E。

把确认结果写入 `tests/e2e-api/README.md`：打包命令、启动命令、Base URL、健康检查路径、环境依赖、测试数据准备方式。

## 交付前检查

- 对照 [用例设计](cases.md) 核对文档、程序、参数、断言和前置数据。确认目标服务与允许访问的范围。用户只要文件时静态核对即可，不启动服务、不执行测试、不发请求。
- 按现有项目配置选择不触发业务请求的编译、语法或用例收集检查。确认命令没有未授权的外部副作用。编译成功和收集到用例均不代表测试通过。
- Java 参考 [Java 运行示例](java.md)。Python 可用 `python -m py_compile tests/e2e-api/scripts/*.py`。Node 选项目已有的 lint、类型或收集命令。Go 可用 `go test -c` 指定测试包和临时输出位置，仅编译。
- 以下检索只定位可疑引用。按实际目录缩小范围，对照代码区分说明文字、已有约定和真实依赖。

```bash
rg -n "smoke|Smoke|SpringBootTest|MockMvc|randomPort|JUnit|start_service|run_httpserver" tests/e2e-api src/test 2>/dev/null
```

```bash
rg -n "TestClient|from .*app|from .*\\.app|mock|monkeypatch|tempfile|NamedTemporaryFile" tests/e2e-api/scripts 2>/dev/null
```

## 授权运行

新增或修改会接触真实依赖的场景，执行前向用户说明目标环境、场景、固定请求参数、前置数据、执行顺序、预期和清理影响，得到确认再执行。用户要求暂不运行时止于交付，无需为本轮排除的动作索取确认。

1. 核对已有服务的版本和就绪状态。需要启动时通过外层命令单独启动，保留日志并等待健康检查。测试程序和 CI 的服务启动步骤分开。
2. 依照业务依赖顺序运行实际测试程序。核对请求、响应、数据来源、退出码及执行到的断言，分别统计通过、失败、跳过和未运行。跳过要写明原因及解除条件。
3. 仅清理本次准备且允许清理的数据。按已有 README、CI 或用户要求处理本次服务，不停止用户正在使用的进程。需要扫码、权限或环境修复时，明确受阻步骤与尚未验证的行为。

## README 记录

`tests/e2e-api/README.md` 是 E2E 问题与操作记录入口，必须记录：

- 执行入口：如何打包服务、如何外部启动服务、如何等待健康检查、如何运行单个场景、如何运行全部场景、如何停止服务。
- 场景映射：每个 Markdown 场景文档、对应测试程序、覆盖端点。
- 环境依赖：JDK/Maven/Gradle、模型、缓存、上游服务、权限、登录、测试环境地址。
- 固定测试约束：真实服务、真实 HTTP、落盘脚本、可复现测试数据、禁止临时脚本作为正式流程。
- 测试数据：固定 query、固定请求参数、后台或 HTTP 造数入口、造数步骤、删除/清理方式。
- 接口依赖流程：按业务顺序列出需要先后执行的接口、每一步产出的关键数据或状态、后续接口如何使用它们；独立 case 和依赖 case 要分开说明。
- 异步链路：如果写入、删除或索引更新是异步的，记录哪个脚本只断言受理成功，哪个脚本轮询验证最终可见或最终删除。
- 单场景排查：记录如何使用 `--case` 或等价能力只运行某个 case；准备 fixture 的 case 要单独列出。
- 操作路径：按人的操作顺序记录“页面/后台尝试 -> 环境链路处理 -> 接口验证”的过程；直接 ES/Kafka/Redis 造数必须写明页面无法完成的原因。
- 跳过原因：对应场景、`skip_reason`、解除跳过的条件。
- 问题记录：登录/权限/测试环境问题和处理方式。

遇到测试环境问题时，先把问题和处理方式写入 README，再继续。
