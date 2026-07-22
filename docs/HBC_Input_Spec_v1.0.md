# HBC 输入规范 v1.0

## Huixiang Baozi Compiler

版本：v1.0  
状态：Draft / Initial Standard

---

# 0. 宪法（Constitution）

## 0.1 HBC 的目标

HBC（Huixiang Baozi Compiler，茴香包子转换系统）的目标：

> 建立一套稳定、可维护、可扩展、可移植的机器人动画资源标准。

HBC 不是：

- After Effects 的完整替代品
- Lottie Runtime
- AE 功能兼容层

HBC 的核心目标：

> 将设计师制作的动画，转换为适合机器人实时运行的动画语义资源。

---

# 1. 核心设计原则

## 1.1 Robot First（机器人优先）

所有功能设计必须首先考虑：

- 是否提升机器人表达能力
- 是否增强角色生命感
- 是否适合实时运行

而不是：

- 是否支持更多 AE 特效

---

## 1.2 Semantic First（语义优先）

HBC 编译的是：Animation Semantic

而不是：Animation File

例如：

AE:EYE_PUPIL Position

转换：Pupil Look Vector

而不是简单保存：
Position = [x,y]

---

## 1.3 Hardware Independent（硬件无关）

HBC 输入文件不得包含硬件相关信息。

禁止：
GC9A01
ST7789
RGB565
SPI
240x240 LCD

硬件适配由 Runtime 完成。

---

## 1.4 Simplicity First（简单优先）

任何新功能加入前必须回答：

1. 是否明显增强机器人表现能力？
2. 是否值得增加系统复杂度？

如果收益不足，则暂不支持。

---

# 2. HBC 系统架构
After Effects | Bodymovin JSON | HBC Compiler | EIR (Intermediate Representation) | Robot Runtime | ESP32 / MCU / Linux


---

# 3. Design Space

## 3.1 默认设计空间

HBC v1.0: 360 × 360

说明：

该尺寸为：Design Resolution

不是实际显示分辨率。

---

## 3.2 分辨率扩展

Runtime 应支持：
160×160

240×240

360×360

等不同显示设备。

Compiler 不关心实际屏幕尺寸。

---

# 4. AE 工程规范

## 4.1 Composition

要求：
Width: 360
Height: 360

FPS: 30

Background: Transparent

---

## 4.2 推荐 Bodymovin

推荐：Bodymovin 5.6.10


---

## 4.3 禁止资源

禁止：
Bitmap

Video

Camera

Light

3D Layer

Audio

Expression


---

# 5. 支持的动画元素

## 5.1 Shape

支持：
Ellipse

Rectangle

Bezier Path


---

## 5.2 Appearance

支持：
Fill

Stroke

Opacity

---

## 5.3 Transform

支持：
Position

Scale

Rotation

Anchor Point

Parent

---

## 5.4 Animation

支持：
Keyframe Animation


支持属性：
Position

Scale

Rotation

Opacity

---

# 6. 暂不支持功能

以下功能不进入 HBC v1.0：
Blur

Glow

Motion Blur

Expression

Gradient

Repeater

Trim Path

Merge Path

Camera

3D

---

# 7. Mask 与 Track Matte

## 7.1 原则

HBC 不支持 Runtime Mask。

Mask 和 Track Matte 仅作为：
Compiler Input Hint

存在。

---

## 7.2 处理方式

例如：

AE:
Track Matte
|
|
Eye Blink
Compiler:

转换为：
EyeOpen Parameter
Runtime:

不解析 Mask。

---

# 8. Layer 命名规范

## 8.1 Controller

控制层：
CTRL_EYE
---

## 8.2 Eye Components

标准名称：
EYE_WHITE

EYE_PUPIL

EYE_GLINT

EYE_LID_TOP

EYE_LID_BOTTOM---

## 8.3 禁止名称

禁止：


Layer 1

Shape Layer 1

Null 1

Ellipse Copy


---

# 9. Layer Hierarchy（逻辑层级）

HBC 使用 Parent 描述逻辑关系。

标准结构：


CTRL_EYE

|
|
+-- EYE_WHITE

+-- EYE_PUPIL

+-- EYE_GLINT

+-- EYE_LID_TOP

+-- EYE_LID_BOTTOM

---

## 9.1 CTRL_EYE

要求：

- 不参与渲染
- 仅作为控制节点
- 所有眼睛组件 Parent 到 CTRL_EYE


---

# 10. Semantic Render Order（语义绘制顺序）

## 10.1 原则

HBC 不依赖 AE Layer Index。

AE 图层顺序：

仅用于编辑。

最终渲染顺序由 Compiler 根据语义决定。

---

## 10.2 Eye Render Order

固定：

| Level | Layer |
|-|-|
|0|EYE_WHITE|
|1|EYE_PUPIL|
|2|EYE_GLINT|
|3|EYE_LID_BOTTOM|
|4|EYE_LID_TOP|

---

## 10.3 目的

保证：

- AE 图层调整不会破坏结果
- Runtime 渲染顺序统一
- 新组件可扩展


---

# 11. Semantic Layer Mapping

Compiler 根据 Layer Name 转换：

| Layer | Semantic |
|-|-|
|CTRL_EYE|Controller|
|EYE_WHITE|Eye White|
|EYE_PUPIL|Pupil|
|EYE_GLINT|Highlight|
|EYE_LID_TOP|Upper Lid|
|EYE_LID_BOTTOM|Lower Lid|

---

# 12. Compiler 输入原则

Compiler 只关注：


Layer

Shape

Transform

Keyframe

Parent

Semantic


其它 Bodymovin 数据：

可以忽略。

---

# 13. Compiler 输出

HBC 不直接输出：


PNG

Video

RGB565


统一输出：


EIR


(Eye Intermediate Representation)

---

# 14. Runtime 职责

Runtime 负责：


Animation Playback

Interpolation

Loop

Blend

Display Adaptation

Rendering


Compiler 不参与运行时逻辑。

---

# 15. Reference Project（官方参考工程）

HBC 应维护标准测试工程：


examples/

eye_idle

eye_blink

eye_happy

eye_angry

eye_sleep

eye_surprised

每个工程包含：


.aep

.json

.eir

reference image


用于：

Regression Test。

---

# 16. Version Policy

HBC 遵循：


Backward Compatible

Forward Compatible


原则。

v1.x 资源应保持兼容。

---

# 17. Future Extension

以下功能保留接口：


Emotion System

Behavior Graph

Servo Animation

Lip Sync

Multi Character

Shader

Unity Import

Rive Import


---

# END

HBC Input Specification v1.0

Huixiang Baozi Compiler






