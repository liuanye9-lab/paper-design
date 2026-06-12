export const bookMeta = {
  title: "Interface on Paper",
  cnTitle: "纸上界面",
  subtitle: "A cross-media portfolio system from spatial design to AI Agent interfaces.",
  cnSubtitle: "从空间设计到 AI Agent 产品界面的跨媒介作品集",
  author: "Lay Liu",
  year: "2026",
  role: "AI Agent UI Designer",
  description:
    "This portfolio transforms Lay's current website into a printable editorial book and an interactive web-based case study experience.",
};

export const processSteps = [
  {
    number: "01",
    title: "Decode",
    cnTitle: "理解真实问题",
    description:
      "Before designing interfaces, clarify the real user problem and project context.",
    progress: 20,
  },
  {
    number: "02",
    title: "Structure",
    cnTitle: "拆解流程与层级",
    description:
      "Turn vague ideas into modules, flows, information hierarchy, and task logic.",
    progress: 45,
  },
  {
    number: "03",
    title: "Visualize",
    cnTitle: "转化为界面语言",
    description:
      "Translate abstract AI workflows into readable and memorable visual systems.",
    progress: 70,
  },
  {
    number: "04",
    title: "Prototype",
    cnTitle: "完成前端原型",
    description:
      "Build interactive prototypes to test experience instead of staying in static visuals.",
    progress: 100,
  },
];

export const chapters = [
  {
    id: "stableagent-os",
    number: "01",
    title: "StableAgent OS",
    cnTitle: "AI Coding Agent 的个人操作层",
    tag: "AgentOps / AI Coding / Workflow System",
    summary:
      "A personal operating layer that helps AI coding agents remember user preferences, bad cases, evaluation standards, and execution traces.",
    cnSummary:
      "把表达习惯、失败经验、评测标准和执行轨迹沉淀成 Agent Capsule，让 AI Coding 工具更稳定地理解用户。",
    problem:
      "AI Coding tools often fail not because the model is weak, but because user context, constraints, and past failures are not organized into a reusable system.",
    solution:
      "Build an Agent Capsule with Dashboard Observer, Bad Case Bank, Skill Patch, and Token Budget modules.",
    image: "/projects/harbin/01-cover.jpg",
    pages: "P09-P16",
    modules: [
      "Agent Capsule",
      "Dashboard Observer",
      "Bad Case Bank",
      "Skill Patch",
      "Token Budget",
    ],
    layoutType: "hero-system",
  },
  {
    id: "vibe-copilot",
    number: "02",
    title: "Vibe Copilot",
    cnTitle: "AI Coding 前的产品定义工具",
    tag: "Product Framing / Prompt System / Codex Task Pack",
    summary:
      "A product framing tool that turns vague ideas into problem definitions, MVP scope, risk counterarguments, acceptance criteria, and Codex-ready task packs.",
    cnSummary:
      "在 AI 写代码前，把一句模糊想法整理成问题定义、MVP 范围、风险反证、验收标准和开发任务包。",
    problem:
      "Most AI coding failures start before coding: the original idea is too vague, the task boundary is unclear, and acceptance criteria are missing.",
    solution:
      "Create a decision pipeline from Raw Idea to DEV_SPEC and CODEX_TASK_PACK with visible progress and review gates.",
    image: "/projects/hulin-cultural-agent.jpg",
    pages: "P17-P24",
    modules: [
      "Raw Idea",
      "Clarify",
      "Scope",
      "Plan",
      "Structure",
      "Package",
    ],
    layoutType: "pipeline",
  },
  {
    id: "controlnet-workflow",
    number: "03",
    title: "ControlNet Workflow",
    cnTitle: "可控室内 AIGC 工作流",
    tag: "AIGC / Interior Design / Evaluation System",
    summary:
      "A controllable AIGC workflow for interior design using condition maps, prompt hierarchy, generation, and evaluation cards.",
    cnSummary:
      "用 ControlNet、Prompt 层级、结果筛选和评估卡片，把空间草图与设计意图转化为稳定的 AI 视觉输出。",
    problem:
      "Interior AIGC images are often visually impressive but structurally unstable, hard to evaluate, and difficult to reproduce.",
    solution:
      "Use Canny, Depth, Lineart, Mask, style prompts, and multi-dimensional evaluation to make generation controllable.",
    image: "/projects/IELTS/ScreenShot_2026-05-21_161849_672.png",
    pages: "P25-P32",
    modules: [
      "Input",
      "Canny",
      "Depth",
      "Lineart",
      "Mask",
      "Generate",
      "Evaluate",
    ],
    layoutType: "gallery-evaluation",
  },
  {
    id: "ai-interface-experiments",
    number: "04",
    title: "AI Interface Experiments",
    cnTitle: "AI 界面实验矩阵",
    tag: "Prompt Translator / IP Agent / Hackathon Website",
    summary:
      "A collection of interface experiments exploring visual taste translation, prompt structuring, IP Agent systems, and AI event websites.",
    cnSummary:
      "持续探索审美转译、前端设计 Prompt、普通用户 Prompt 翻译器、校园 IP Agent 与 AI 活动传播页面。",
    problem:
      "AI products are not only about model ability; they also need understandable interfaces, roles, rituals, and visual memory points.",
    solution:
      "Build multiple small experiments to test how AI can be explained, operated, remembered, and reused by ordinary users.",
    image: "/projects/IELTS/ScreenShot_2026-05-21_161931_013.png",
    pages: "P33-P40",
    modules: [
      "Vibe Design Translator",
      "Idea Translator",
      "AI 小豆芽",
      "Hackathon Website",
    ],
    layoutType: "matrix",
  },
];

export const paperPages = [
  { page: "P01", title: "Cover", cnTitle: "封面", type: "cover" },
  { page: "P02", title: "Inner Cover", cnTitle: "内封", type: "minimal" },
  { page: "P03", title: "Contents", cnTitle: "目录", type: "index" },
  { page: "P04", title: "Identity", cnTitle: "个人定位", type: "profile" },
  { page: "P05-P08", title: "Process", cnTitle: "方法论", type: "process" },
  {
    page: "P09-P16",
    title: "StableAgent OS",
    cnTitle: "项目一",
    type: "project",
  },
  {
    page: "P17-P24",
    title: "Vibe Copilot",
    cnTitle: "项目二",
    type: "project",
  },
  {
    page: "P25-P32",
    title: "ControlNet Workflow",
    cnTitle: "项目三",
    type: "project",
  },
  {
    page: "P33-P40",
    title: "AI Interface Experiments",
    cnTitle: "项目四",
    type: "project",
  },
  { page: "P41", title: "Design System", cnTitle: "设计系统", type: "system" },
  {
    page: "P42",
    title: "Paper to Web",
    cnTitle: "纸介转网页",
    type: "translation",
  },
  { page: "P43", title: "About Lay", cnTitle: "关于 Lay", type: "about" },
  { page: "P44", title: "Back Cover", cnTitle: "封底", type: "back-cover" },
];

export const mappingPairs = [
  {
    paper: "Paper Spread",
    cnPaper: "纸张跨页",
    web: "Web Section",
    cnWeb: "网页区块",
  },
  {
    paper: "Page Number",
    cnPaper: "页码编号",
    web: "Anchor Navigation",
    cnWeb: "锚点导航",
  },
  {
    paper: "Caption",
    cnPaper: "图注说明",
    web: "Tooltip / Popover",
    cnWeb: "提示交互",
  },
  {
    paper: "Print Layout",
    cnPaper: "印刷排版",
    web: "Responsive Layout",
    cnWeb: "响应式布局",
  },
  {
    paper: "Static Diagram",
    cnPaper: "静态图示",
    web: "Interactive Card",
    cnWeb: "可交互卡片",
  },
];

export const designSystem = {
  colors: [
    { name: "Paper", value: "#F7F5EF", desc: "纸张底色" },
    { name: "White", value: "#FFFFFF", desc: "纯白" },
    { name: "Ink", value: "#111111", desc: "墨色文字" },
    { name: "Charcoal", value: "#1A1C20", desc: "深炭灰" },
    { name: "Muted", value: "#8E929A", desc: "辅助灰" },
    { name: "Blue", value: "#9CB7D8", desc: "低饱和蓝" },
    { name: "Silver", value: "#AEB4BD", desc: "银灰" },
    { name: "Glass", value: "rgba(255,255,255,0.68)", desc: "玻璃白" },
  ],
  typography: [
    { level: "H1", size: "48px", weight: "600", sample: "Interface on Paper" },
    { level: "H2", size: "36px", weight: "600", sample: "纸上界面" },
    { level: "H3", size: "24px", weight: "500", sample: "Chapter Title" },
    { level: "Body", size: "16px", weight: "400", sample: "正文内容 Body Text" },
    { level: "Caption", size: "13px", weight: "400", sample: "图注说明 Caption" },
    { level: "Tag", size: "11px", weight: "500", sample: "TAG / LABEL" },
  ],
  components: ["Button", "Tag", "Caption", "Case Card", "Module Pill", "Progress Bar"],
};
