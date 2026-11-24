## FastAPI 三个核心概念
1. 路由：通过@app("/")路径装饰器，启动时把方法，路径，请求装进路由表
2. 自动文档：/openAPI.json是框架按pyhton类型提示生成的schema，/docs是由Swagger UI渲染的
3. 校验：参数声明了类型/约束，传进来时需要校验，不合格则直接422
## 为什么FastAPI比Flask快上手
- Flask需要自己接request.args/request.json来得到query的参数并自己做转换，校验,而FastAPI自动从 query 解析并转成整数（通过类型声明就能让其知道是转换成整数），还要自己写文档
- FastAPI 用类型提示同时干三件事：转换、校验、生成文档
## 我还没搞懂的问题
- 422 和 400 的区别到底是什么？
422是请求的格式是对的，但是输入的内容不符合设定的规则.
而400则是请求的格式本身就有问题

## Handing Errors(2026-11-23)
- raise HTTPExeception 用于 【业务层面的预期错误】，会被转成JSON响应；普通异常是bug，会变500.
- HTTPException 的detail可以是dict/list
- 想完全自定义响应（非JSON）用JSONResponse或自定义exception_hander

## Request Files(2026-11-23)
- UploadFile 是流式的，适合大文件；`File(...)`读成bytes会全塞内存。
- 必须装python-multiparty，否则启动就报错
- 上传函数要async def ，因为读文件是异步的（读文件主要是磁盘I/O在操作，该时刻线程是空闲的，不应该被其占用）

## Pydantic configDict(2026-11-23)
- model_config = ConfigDict(extra="forbid")->多传字段直接422
- extra="ignore"是默认：多传字段被丢掉
- 还有 str_strip_whitespace\forzen等，先记extra这一族就行