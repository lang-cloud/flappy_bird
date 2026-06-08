Flappy Bird — 项目报告
======================

概述
----
这是一个基于 Python + pygame 的简易 Flappy Bird 风格小游戏，适合作为课程结课作业。项目入口为 `flappy_bird.py`，静态资源（如字体、图片、音效）放在 `assets/` 目录。项目还包含一个用于 Windows 的打包脚本 `build.ps1`（已改进以更稳健地执行 PyInstaller）。

目标（学习目标）
----------------
- 理解游戏循环（事件 -> 更新 -> 渲染）的实现。
- 掌握基本物理（重力与跳跃）与状态管理（开始/运行/结束）。
- 学会基于简单数据结构（列表 + 字典）管理游戏实体（管道）。
- 学会使用 PyInstaller 将 Python 程序打包为 Windows 可执行文件。
- 了解游戏资源在打包后如何正确访问（sys._MEIPASS 与 resource_path）。

一、系统架构与模块划分
----------------------
高层结构：
- `flappy_bird.py`：主程序，包含所有逻辑与渲染函数（小项目因此采用单文件实现，利于提交与阅读）。
- `assets/`：可选资源目录（字体、图片、音效）。
- `build.ps1`：Windows 下的 PyInstaller 打包脚本（支持包含 assets）。

程序内部按职责可划分为：
- 资源管理：`init_fonts()` 与 `resource_path()`（用于运行与打包兼容）。
- 实体管理：`pipes`（存储管道字典），小鸟状态由一组变量维护（位置、速度、半径）。
- 渲染：`draw_bird()`、`draw_pipes()`、`draw_text()`。
- 游戏逻辑：`create_pipe()`、`check_collision()`、`reset_game()`。
- 控制/循环：`main()`（事件、更新、渲染、异常处理）。

二、主要数据结构
-----------------
- pipes: 列表，每个元素为 dict，包含：
  - `x`: 管道当前横坐标
  - `top_height`: 上管道高度
  - `bottom_y`: 下管道的顶坐标（= top_height + gap）
  - `passed`: 布尔，用于计分

- 小鸟状态：全局变量 `bird_x`, `bird_y`, `bird_velocity`, `bird_radius` 等
- 游戏全局：`score`, `game_over`, `started`, `pipe_timer` 等

三、关键算法与实现细节
--------------------
1) 游戏循环
- 每帧：处理事件 -> 更新物理（重力、速度、位置）-> 管道生成/移动/移除 -> 碰撞检测 -> 渲染 -> 限制帧率。

2) 小鸟运动
- 使用 `bird_velocity` 表示当前速度，每帧加上 `gravity`，按速度更新 `bird_y`。
- 跳跃时把 `bird_velocity` 设为 `jump_strength`（负值向上）。

3) 管道生成与回收
- `create_pipe()` 生成随机上管高度并计算下管顶部 `bottom_y`。
- 管道向左移动：每帧 `pipe['x'] -= pipe_speed`。
- 离开屏幕后用列表推导式移除：`pipes = [p for p in pipes if p['x'] + pipe_width > 0]`。

4) 碰撞检测（Collision）
- 用小鸟的外接 AABB（axis-aligned bounding box）与管道矩形做重叠判断。简单且速度快，适合此项目。
- 另外判断撞到顶部或地面：若 `bird_y` 超出边界，则判为失败。

5) 字体与资源加载
- `init_fonts()`：优先加载 `assets/OpenSans-Regular.ttf`（若存在并在打包后通过 resource_path 能找到），否则尝试系统字体 `pygame.font.SysFont`，若仍失败则回退到 `pygame.font.Font(None, size)`。这一层回退避免了你之前碰到的 `SysFont` 在某些系统上读取字体表时抛出 TypeError 的问题。

四、可测试点与测试用例
---------------------
功能测试（手动）：
- 启动与退出：程序能打开窗口且能正确退出
- 跳跃响应：按 SPACE 后小鸟应向上移动
- 随机管道：管道生成高度在合理范围（例如 80~350）并保持间隔
- 得分判断：通过管道后 `score` 增加
- 碰撞判定：撞到管道或地面应触发 Game Over
- 重启：按 SPACE（在 Game Over）或 R 能重置游戏

打包测试：
- 在本地使用 `build.ps1` 或 PyInstaller 进行 onefile/onedir 打包，检查生成的 exe 是否能运行
- 如果 `--windowed` 模式使得错误信息不可见，重新用无窗口参数或 `--debug=all` 查看日志

五、运行与打包步骤（复制到提交说明里）
-----------------------------------
开发运行：
```powershell
cd 'C:\Users\ASUS\PycharmProjects\PythonProject'
. .\.venv\Scripts\Activate.ps1
python flappy_bird.py
```

PyInstaller 打包（推荐先使用 onedir 测试，再到 onefile）：
```powershell
# onedir（更易调试）
python -m PyInstaller --noconfirm --onedir --windowed --name "FlappyBird" --add-data "assets;assets" flappy_bird.py

# onefile（分发用）
python -m PyInstaller --noconfirm --onefile --windowed --name "FlappyBird" --add-data "assets;assets" flappy_bird.py
```
或者运行仓库中的 `build.ps1`（会优先使用项目 `.venv`）：
```powershell
.\build.ps1 -Name "FlappyBird" -OneFile -IncludeAssets
```

六、已知风险与解决办法
---------------------
- 字体加载失败：解决办法是把 `OpenSans-Regular.ttf` 放进 `assets/`，或在 `init_fonts()` 中手动指定可用字体。
- onefile 运行时报资源找不到：改用 onedir 或确保使用 `--add-data "assets;assets"` 来包含资源；在代码里使用 resource_path 来访问打包时的资源路径。
- 目标机器缺少 VC++ 运行库：提示用户安装 Microsoft Visual C++ Redistributable。

七、扩展建议（可作为加分项）
-------------------------
- 美术替换：用 sprites（小鸟、管道、背景）替换简单的绘图，增加动画效果。
- 声音效果：碰撞音、得分音、背景音乐。
- 难度递增：随时间或分数增加 pipe_speed 或缩小 pipe_gap。
- 更准确碰撞检测：图片级遮罩（mask）碰撞或圆矩形碰撞。
- 保存高分：本地存档最高分（JSON）或者写入文本文件。
- 小规模单元测试：把碰撞检测、管道生成、得分逻辑抽离为纯函数并用 pytest 编写测试。

八、提交清单（建议）
------------------
- 源代码：`flappy_bird.py`
- 资源目录：`assets/`（至少包含字体）
- 打包脚本：`build.ps1`（已修复）
- 文档：`DOCS/PROJECT_REPORT.md`（本文件）与 `README.md`
- 演示材料（可选）：短视频或 GIF 展示游戏玩法

九、评审与评分建议（教师视角）
---------------------------
- 基本功能：游戏能玩（跳跃、碰撞、计分、重启）
- 代码质量：函数划分合理、可读性强、注释与文档齐全
- 鲁棒性：异常处理、资源回退、打包兼容性
- 扩展性：提出可行的扩展计划或实现了额外特性（音效、动画等）

十、后续我可以帮你做的事（选项）
--------------------------------
1. 把 `assets/OpenSans-Regular.ttf` 示例字体加入仓库（如果你同意我可以添加开源字体）。
2. 生成一份 PPT（10 页左右）用于作业演示，内容包含项目简介、设计、核心代码片段、运行与打包演示截图、扩展想法。
3. 帮你把生成的 exe（由你本地打包后）打包成 ZIP 并生成一份提交说明文档。
4. 根据你需要把 README 转为英文版或更精简的“项目介绍 + 运行一行命令”版。

请告诉我你想让我接下来做哪一项（例如：添加示例字体到 `assets/`、生成 PPT、或者等你本地打包后我帮你整理提交包），我会继续完成。
