# 测试程序与目录

## 选择工具链

| 技术栈 | 推荐方式 |
| --- | --- |
| Java / Spring Boot | Java `main` E2E 程序 + `HttpURLConnection` 或可用的 Java HTTP client，请求外部启动的真实服务 |
| Node.js | 项目已有 test runner 或 Node 脚本 + `fetch`/`axios` 请求真实服务 |
| Go | `go test` 或 Go `main` 程序 + `net/http` 请求真实服务 |
| Python | pytest/httpx/requests，或项目已有脚本方式 |
| 无测试栈或脚本型项目 | 生成与项目工具链一致的轻量 HTTP runner |

只有用户明确要求，或项目已有稳定约定时，才把 E2E 放入 JUnit、pytest、go test 等测试框架生命周期。否则保持“外部启动服务 + 独立 HTTP 测试程序”的流程。

Java 项目另读 [Java 实现与运行示例](java.md)。其他项目复用目标组件的依赖和运行方式，不为执行 E2E 引入无关框架。

## 组织产物

```text
tests/e2e-api/
  README.md
  cases/
    api_health_and_root.md
    {interface_or_api_group}.md
  scripts/
    ApiHealthAndRootE2e.java
    {InterfaceOrApiGroup}E2e.java
    E2eSupport.java
```

- 按接口或接口族合并场景，一份文档对应一个测试程序，例如 `search.md` 对应 `SearchE2e.java`。
- 共享支持文件仅放 HTTP 客户端、断言、参数、用例选择、异步轮询和结果输出。
- 全量执行可在 README 提供循环示例，不默认新增全量入口或服务启动脚本。

用能识别端点的名称，不用 `smoke` 或含义不清的泛称。只有用户明确要求并行时才把不同接口交给子代理。每个执行者独占一份用例文档和配套程序，公共文件由主代理维护，不重复委派。

## 执行与输出

- 有独立命令入口，可以被人工单独执行。
- 支持 `--base-url URL` 或项目等价参数。
- 推荐支持 `--case` 和 `--list-cases`；当用户要求逐个接口或逐个过滤条件测试时必须支持。
- 打印每个用例的 `[PASS]`、`[FAIL]`、`[SKIP]`、case id、请求方法、路径、HTTP 状态码、耗时、响应体或关键字段。
- 失败时退出非零状态码。
- 对真实依赖未开启、权限缺失或环境数据暂不可造的场景使用 skip，并在 README 记录原因和解除条件。
- 涉及异步写入、删除、索引更新或缓存刷新时，使用轮询等待最终状态，不用固定 sleep 代替断言。
- 不在程序运行中创建临时测试脚本、临时 curl 文件或直接写内部数据源。

测试程序不得导入应用模块、替换内部对象、启动模拟运行时或使用进程内客户端充当外部请求。不得管理服务进程或修复环境。临时脚本和临时请求只用于排查。记录必要的响应信息并脱敏。
