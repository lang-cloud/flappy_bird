Flappy Bird - PPT 文案（约 10 页）

1. 封面
   - 题目：Flappy Bird（Python + Pygame）
   - 作者：你的名字
   - 学期/课程：课程名称

2. 项目简介
   - 简要描述游戏玩法（控制小鸟穿过管道，计算分数）
   - 实现技术栈：Python、pygame、PyInstaller

3. 功能清单
   - 跳跃、重力、随机管道、碰撞检测、计分、重启
   - 打包为 Windows 可执行文件（PyInstaller）

4. 系统架构
   - 文件结构展示（flappy_bird.py / assets / build.ps1 / scripts / DOCS）
   - 高层模块职责划分

5. 关键数据结构
   - pipes 列表、管道 dict 字段说明
   - 小鸟状态变量说明

6. 核心算法
   - 游戏循环
   - 小鸟运动（重力、跳跃）
   - 管道生成与回收
   - 碰撞检测（AABB 原理）

7. 重要代码片段（示例）
   - init_fonts()（资源加载回退）
   - create_pipe() / check_collision()

8. 打包与部署
   - build.ps1 用法与 PyInstaller 命令示例
   - assets 资源在打包后如何访问（sys._MEIPASS）

9. 测试与结果
   - 手动测试点（启动、跳跃、碰撞、计分）
   - 打包后在 Windows 上测试结果说明

10. 扩展与改进
   - 美术与音效、难度曲线、排行榜、单元测试等

附：演示截图或录屏（如有）


备注：我可以把上述文案导出为 PPTX 文件（使用 python-pptx），如果你需要我可以生成并放入仓库。
