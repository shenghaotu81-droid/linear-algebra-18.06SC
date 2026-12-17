# linear-algebra-18.06SC

MIT 18.06SC 线性代数（Fall 2011，Gilbert Strang）学习笔记与 Python 练习。

## 仓库内容

本仓库记录我通过 MIT OpenCourseWare 18.06SC 自学线性代数的过程。内容包括每讲的笔记，以及用于验证习题答案和绘制几何图形的 Python 代码。代码使用 NumPy 进行矩阵运算，使用 matplotlib 绘图。

课程为 OCW Scholar 版，包含 35 个 lecture 视频和 36 个助教 problem-solving 短视频，分为三个单元：Unit I 为 Ax=b 与四个基本子空间，Unit II 为最小二乘、行列式与特征值，Unit III 为正定矩阵与应用。

## 学习材料

### 线性代数

- 课程主页：<https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/>
- Resource Index 是课程的总目录，每一行对应一讲，包含视频、讲义、习题（Problems）与答案（Solutions）。学习顺序以 Resource Index 的行序为准，习题只做每行自带的 Problems，暂不另外找题。
- 配套教材为 Gilbert Strang《Introduction to Linear Algebra》第 5 版（2016，Wellesley-Cambridge Press，ISBN 978-0-9802327-7-6）。Resource Index 每行标注了对应的教材章节，教材仅作辅助查阅，不通读；书上习题暂不做。
- 第 6 版（2023）新增优化与从数据学习两章，但章节编排与本课程的对应关系按第 4、5 版标注，因此跟课使用第 5 版。

### Python 与工具库

- Python 官方中文教程：<https://docs.python.org/zh-cn/3/tutorial/> 。语言基础以此为准，通过 CS50P 同步学习/练习。
- NumPy 官方文档：<https://numpy.org/doc/stable/> 。入门看 User Guide 的 Quickstart，函数查 API Reference。
- matplotlib 官方文档：<https://matplotlib.org/stable/> 。入门看 Tutorials，函数查 API Reference。
- NumPy 与 matplotlib 不单独开课，跟着线性代数每讲的实际需要现学现查。

### 环境安装

代码依赖 NumPy 与 matplotlib，装在仓库自己的虚拟环境里，不污染系统 Python。首次使用：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

以后每次开终端，先 `source .venv/bin/activate` 激活再运行代码。requirements.txt 只列直接依赖，间接依赖由 pip 自动处理。

## 学习方法

每讲先看 lecture 视频，再手写完成习题，最后用代码验证答案。手写推导是主体，代码仅用于核对结果和绘制图形。笔记记录关键概念与结论，不追求逐字完整。

## 仓库结构

按讲建立文件夹，一讲一个，内含该讲的笔记与练习代码。命名与格式以可读为准，不强求统一规范。

## 版权说明

本仓库包含我个人的笔记与代码，也可能收录少量 MIT OpenCourseWare 18.06SC 的课程材料（如讲义、习题）用于学习对照。课程材料版权归 MIT OpenCourseWare，遵循 CC BY-NC-SA 4.0 许可，转载时保留出处。教材《Introduction to Linear Algebra》版权归出版商所有，本仓库未收录，本地放在 textbook/ 并已 gitignore。
