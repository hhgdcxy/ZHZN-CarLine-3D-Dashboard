# 整车厂大屏的部署与更新

[打开厂区鸟瞰](https://carline.zhaohengime.com.cn/) · [双线总装](https://carline.zhaohengime.com.cn/#assembly) · [动力电池第 03 轴](https://carline.zhaohengime.com.cn/#shop-10/A/4/axis/03)

1Panel 中的编排名为 `carline`。浏览器访问公网宝塔站点，站点通过车厂专用的 FRP 隧道读取内网静态文件。所有生产数据在浏览器中仿真，服务端没有设备控制接口或业务数据库。

| 位置 | 服务 | 用途 |
| --- | --- | --- |
| 公网 | `carline.zhaohengime.com.cn` | 终止 HTTPS，转发到本机 `127.0.0.1:28831`，缓存按内容命名的资源 |
| 内网 | `carline-frpc` | 通过 WSS 建立 `carline-web` 转发，目标为内网主机的 `127.0.0.1:18831` |
| 内网 | `carline-frontend` | 将回环地址的 18831 映射到容器 8080，用非特权用户运行只读 Nginx |

## 日常更新

在仓库根目录使用 Node.js 24、npm 和支持 Linux 镜像的 Docker。以下命令适用于 Bash。首次上线使用 Node.js 24.15.0。请在同一版本的源码和依赖上完成构建和线上核对。

```sh
set -eu
npm ci
npm run build:web
npm test
SITE=$(node deploy/build-web.mjs)
TAG="release-${SITE##*/}-$(git rev-parse --short HEAD)"
export CARLINE_TAG="$TAG"
docker build --platform linux/amd64 -t "carline-web:$TAG" "$SITE"
docker save -o "$SITE/carline-web-$TAG.tar" "carline-web:$TAG"
(cd "$SITE" && sha256sum "carline-web-$TAG.tar" > SHA256SUMS)
```

`build:web` 同时生成可双击的根目录 `index.html` 和 `dist/carline/<页面摘要>/site/`。构建目录内的 Dockerfile 只复制网站文件和 Nginx 配置。镜像标签加上 Git 版本，确保只修改服务配置时也能区分发布批次。镜像归档不提交 Git。

1. 在内网 1Panel 保留现有编排和镜像标签，上传新归档和校验文件至独立版本目录，核对 SHA-256 后用「容器 → 镜像 → 导入镜像」导入。
2. 进入「容器 → 编排 → carline」，只将 `web.image` 改为新导入的 `carline-web:<标签>`。保留 `pull_policy: never`，使用本机镜像。保持转发配置和挂载路径不变。
3. 更新编排，等待 `carline-frontend` 健康、`carline-frpc` 运行。单实例切换可能有数秒间隔。按下方步骤验收后再清理旧版本。

## 首次部署或迁移

- 参照 [frpc.toml.example](frpc.toml.example)，把两处示例主机名改为现有 FRP 网关的证书域名，保存到内网服务目录的 `frpc.toml`。服务端需允许 28831 并将代理端口绑定在回环地址。不要对外开放 18831 或 28831。
- [compose.yaml](compose.yaml) 使用现有的兼容 FRPC 镜像（本次为 0.72.0）。客户端以 UID 1000 读取只读挂载的配置与认证文件。只引用现有认证文件的绝对路径，不复制内容，不把凭据放进镜像、代码或压缩包。
- 在仓库外的环境文件中设置以下变量。示例中的路径指向内网服务器，需替换成该服务器上的实际文件。沿用上一步导出的 `CARLINE_TAG`。

```dotenv
CARLINE_PORT=18831
CARLINE_FRPC_IMAGE=local-frpc:0.72.0
CARLINE_FRPC_CONFIG=/path/to/carline/frpc.toml
CARLINE_FRPC_TOKEN_FILE=/path/to/existing/frp/token
```

```sh
docker compose --env-file /path/to/carline.env -f deploy/compose.yaml config > "$SITE/docker-compose.yml"
```

导入网站镜像，确认 FRPC 镜像已存在，用生成的编排文件在 1Panel 创建 `carline`。隧道日志应显示 `carline-web` 注册成功。该编排独立于园区站点，无需重启其他客户端。

在公网添加域名解析，创建同名宝塔 HTML 站点并签发证书。在此站点的配置文件中加入 [edge.conf](edge.conf) 的规则，放在 `server` 结束括号之前。将 [edge-http.conf](edge-http.conf) 只加一次，放在结束括号之后的 `http` 作用域。保留面板生成的证书和 `/.well-known/` 验证规则。保存前通过 Nginx 配置检查。

首页每次回源。脚本、样式和模型按 SHA-256 摘要命名，浏览器按完整摘要校验。公网缓存目录最多 192 MiB，连续 30 天未使用的文件会被清理。模型的 `.bin` 是已压缩的 GLB 数据流，网页负责解压。不要再给这些文件加 HTTP gzip 编码。

## 验收与回退

- 在内网主机访问 `http://127.0.0.1:18831/healthz` 应返回 204。公网同一路径应返回 404。若出现 502，先检查网站容器健康状态，再检查车厂隧道日志。
- 从本地发布目录所在的仓库运行 `npm run check:web`。脚本核对公网两条首页路径、脚本、样式、全部模型的内容、压缩、缓存、HTTPS 跳转和证书验证路径。若在内网主机上有同版仓库，可用 `npm run check:web -- http://127.0.0.1:18831/` 单独验证源站。
- 在浏览器打开首页，进入「10 动力电池」并播放工艺连播。再打开上方第 03 轴链接，刷新后应仍显示该轴。点「厂区鸟瞰」返回首页。
- 若新版本异常，在原编排内将 `web.image` 恢复为上一个保留的标签，更新后用对应版本重新验收。若改过域名配置，使用宝塔站点的配置历史恢复该站点上一份可用配置。内容摘要不同，常规回退无需清空其他站点的缓存。
