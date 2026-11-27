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
- 必须装python-multipart，否则启动就报错
- 上传函数要async def ，因为读文件是异步的（读文件主要是磁盘I/O在操作，该时刻线程是空闲的，不应该被其占用）

## Pydantic configDict(2026-11-23)
- model_config = ConfigDict(extra="forbid")->多传字段直接422
- extra="ignore"是默认：多传字段被丢掉
- 还有 str_strip_whitespace\frozen等，先记extra这一族就行

## UploadFile and File (2026-11-26)
1. 对于file: UploadFile = File(...)在python的使用
需要pip install python-multipart，因为对于HTTP来说，上传文件的请求体不能使用application/json的当成JSON对象，它会把请求体编码成multipart/form-data，这个格式通过分隔符切分请求头，然后出现的"filename"会告诉服务端这是一个文件。所以需要multipart解码并构造成文件对象。
2. file: UploadFile = File(...)并不是设置默认值。File是告诉程序要找到multipart/form-data的文件部分，...是告诉程序这是一个必填项，不填报422，其实完全可以用file: UploadFile，UploadFile已经表明是文件参数，所以File()的作用应该是能传元数据：
```
async def upload(
    file: UploadFile = File(
        ...,
        description="要上传的文档，支持 pdf/txt/md",
        alias="document",          # 表单字段名和参数名不同时用
    )
):
    ...
```
FastAPI更推荐把类型和元数据分开，用
```
file: Annotated[UploadFile, File(description="要上传的文档")]
```
3. 上传函数要async def ，因为读文件是异步的（读文件主要是磁盘I/O在操作，该时刻线程是空闲的，不应该被其占用）await 就是将 后面的I/O操作挂起，让线程去干别的事情，等到I/O完成为止在分配到一个线程继续完成该事情。