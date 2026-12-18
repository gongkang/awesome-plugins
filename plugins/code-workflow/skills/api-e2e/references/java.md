# Java 接口测试

Java 项目优先使用 Java。不要改用 Python 或 Shell 编写场景。默认通过轻量 `main` 程序请求外部启动的真实服务，不默认引入 JUnit、SpringBootTest、MockMvc、随机端口或绑定 Maven 测试生命周期。

Java 轻量 E2E 程序应满足：

- 每个程序有独立 `public static void main(String[] args)`。
- 支持 `--base-url URL`，并可从 `BASE_URL` 读取默认值。
- 支持 `--help` 输出用法。
- 使用 `HttpURLConnection` 或当前 JDK 可用的标准 HTTP client。

`--list-cases`、`--case` 过滤是推荐能力；只有极小的单场景脚本才可以省略。

若明确需要全量入口，优先使用 `RunAllE2e.java`。项目明确采用框架时仍要确保真实 HTTP 和外部生命周期。用户明确要求框架内集成测试时，可按实际模块用 `mvn -pl {module} -DskipTests test-compile` 核对编译。

## Java / Maven 推荐流程

对 Java Maven 服务，README 中优先记录以下流程。具体系统参数、artifact 路径和端口必须按项目实际结果填写。

1. 打包服务：

```bash
mvn clean package -DskipTests
```

2. 在单独 shell 或外层流程中启动打包产物：

```bash
java {system-properties} -jar {module}/target/{artifact}.jar
```

或：

```bash
java {system-properties} -jar {module}/target/{artifact}.war
```

3. 等待健康检查：

```bash
curl -i http://127.0.0.1:{port}/{health-path}
```

4. 编译并运行 Java E2E 程序：

```bash
mkdir -p /tmp/{project}-e2e-api-classes
javac -encoding UTF-8 -d /tmp/{project}-e2e-api-classes tests/e2e-api/scripts/*.java
java -cp /tmp/{project}-e2e-api-classes {InterfaceName}E2e --base-url http://127.0.0.1:{port}
```

可以在 README 里提供后台启动和清理的 shell 片段，但不要把它抽成默认启动脚本。
