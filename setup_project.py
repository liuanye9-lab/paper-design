# -*- coding: utf-8 -*-
import os
import shutil
import zipfile

def create_project():
    print("🚀 [1/4] 开始构建您的高端 AI Native 个人作品集项目目录结构...")
    
    # 定义目录结构
    dirs = [
        "app",
        "public",
        "components",
        "lib",
        "hooks"
    ]
    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"  📁 已创建文件夹: ./{d}")

    # 1. 写入配置文件：package.json
    package_json = """{
  "name": "lay-ai-portfolio",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  },
  "dependencies": {
    "react": "^19.1.0",
    "react-dom": "^19.1.0",
    "next": "15.2.4",
    "lucide-react": "^0.454.0",
    "clsx": "^2.1.1",
    "tailwind-merge": "^2.5.4"
  },
  "devDependencies": {
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0",
    "@types/react": "^19.1.8",
    "@types/react-dom": "^19.1.6",
    "postcss": "^8.4.0",
    "tailwindcss": "^3.4.0",
    "autoprefixer": "^10.4.0"
  }
}"""
    with open("package.json", "w", encoding="utf-8") as f:
        f.write(package_json)
    print("  📄 已写入配置文件: package.json")

    # 2. 写入配置文件：tsconfig.json
    tsconfig_json = """{
  "compilerOptions": {
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "target": "ES6",
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./*"]
    }
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}"""
    with open("tsconfig.json", "w", encoding="utf-8") as f:
        f.write(tsconfig_json)
    print("  📄 已写入配置文件: tsconfig.json")

    # 3. 写入配置文件：tailwind.config.ts
    tailwind_config = """import type { Config } from "tailwindcss"

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "*.{js,ts,jsx,tsx,mdx}"
  ],
  theme: {
    extend: {
      colors: {
        background: "var(--background)",
        foreground: "var(--foreground)",
      },
    },
  },
  plugins: [],
}
export default config"""
    with open("tailwind.config.ts", "w", encoding="utf-8") as f:
        f.write(tailwind_config)
    print("  📄 已写入配置文件: tailwind.config.ts")

    # 4. 写入配置文件：postcss.config.mjs
    postcss_config = """/** @type {import('postcss-load-config').Config} */
const config = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
export default config;"""
    with open("postcss.config.mjs", "w", encoding="utf-8") as f:
        f.write(postcss_config)
    print("  📄 已写入配置文件: postcss.config.mjs")

    # 5. 写入配置文件：next.config.mjs
    next_config = """/** @type {import('next').NextConfig} */
const nextConfig = {
  eslint: {
    ignoreDuringBuilds: true,
  },
  typescript: {
    ignoreBuildErrors: true,
  },
}
export default nextConfig"""
    with open("next.config.mjs", "w", encoding="utf-8") as f:
        f.write(next_config)
    print("  📄 已写入配置文件: next.config.mjs")

    # 6. 写入：app/globals.css (Tailwind 核心指令)
    globals_css = """@tailwind base;
@tailwind components;
@tailwind utilities;

:root {
  --background: #ffffff;
  --foreground: #2d2a26;
}

body {
  color: var(--foreground);
  background: var(--background);
}"""
    with open("app/globals.css", "w", encoding="utf-8") as f:
        f.write(globals_css)
    print("  📄 已配置全局样式表: app/globals.css")

    # 7. 写入：app/layout.tsx (Next.js 骨架模板)
    layout_tsx = """import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "刘安烨 | AI Native 产品经理作品集",
  description: "设计学背景，辅修计算机科学。专注 AI Native 产品、Agent Workflow 与交互流程提效。",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-CN">
      <body className="antialiased">{children}</body>
    </html>
  );
}"""
    with open("app/layout.tsx", "w", encoding="utf-8") as f:
        f.write(layout_tsx)
    print("  📄 已生成应用骨架模板: app/layout.tsx")

    # 8. 写入核心页面代码：app/page.tsx (带 'use client' 声明，路径自适应优化)
    page_tsx = """'use client';

import React, { useEffect, useRef, useState } from 'react';
import { ArrowUpRight, Github, ExternalLink, Mail, Code2, Layers, Cpu, Download, Map, ArrowRight, MousePointerClick, Settings, Sparkles, BrainCircuit, Workflow, UserCheck, RefreshCw, MessageSquare, Compass, Terminal, Zap, Target, Search, Bot, FileText, Globe, CheckCircle2, ListChecks, X, Lightbulb, Palette, BarChart3, Phone } from 'lucide-react';

// ==========================================
// 1. 高级性能 Hooks (滚动监听与视差)
// ==========================================

const useScrollReveal = (options = { threshold: 0.15, rootMargin: '0px 0px -50px 0px' }) => {
  const ref = useRef<HTMLDivElement>(null);
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        setIsVisible(true);
        observer.unobserve(entry.target);
      }
    }, options);
    const currentRef = ref.current;
    if (currentRef) observer.observe(currentRef);
    return () => {
      if (currentRef) observer.unobserve(currentRef);
    };
  }, [options]);

  return [ref, isVisible] as const;
};

const useParallax = (speed = 0.2) => {
  const [offset, setOffset] = useState(0);

  useEffect(() => {
    let ticking = false;
    const handleScroll = () => {
      if (!ticking) {
        window.requestAnimationFrame(() => {
          setOffset(window.scrollY * speed);
          ticking = false;
        });
        ticking = true;
      }
    };
    window.addEventListener('scroll', handleScroll, { passive: true });
    return () => window.removeEventListener('scroll', handleScroll);
  }, [speed]);

  return offset;
};

// ==========================================
// 2. 高级 UI 共享组件 (Apple Style)
// ==========================================

interface RevealProps {
  children: React.ReactNode;
  delay?: number;
  direction?: 'up' | 'down' | 'left' | 'right' | 'scale';
  className?: string;
}

const Reveal: React.FC<RevealProps> = ({ children, delay = 0, direction = 'up', className = "" }) => {
  const [ref, isVisible] = useScrollReveal();
  const baseClass = "transition-all duration-1000 ease-[cubic-bezier(0.22,1,0.36,1)]";
  const hiddenClass = {
    up: "opacity-0 translate-y-16",
    down: "opacity-0 -translate-y-16",
    left: "opacity-0 -translate-x-16",
    right: "opacity-0 translate-x-16",
    scale: "opacity-0 scale-95",
  }[direction];
  const visibleClass = "opacity-100 translate-y-0 translate-x-0 scale-100";

  return (
    <div ref={ref} className={`${baseClass} ${isVisible ? visibleClass : hiddenClass} ${className}`} style={{ transitionDelay: `${delay}ms` }}>
      {children}
    </div>
  );
};

interface SpotlightCardProps {
  children: React.ReactNode;
  className?: string;
  dark?: boolean;
}

const SpotlightCard: React.FC<SpotlightCardProps> = ({ children, className = "", dark = false }) => {
  const divRef = useRef<HTMLDivElement>(null);
  const [isFocused, setIsFocused] = useState(false);
  const [position, setPosition] = useState({ x: 0, y: 0 });
  const [opacity, setOpacity] = useState(0);

  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    if (!divRef.current || isFocused) return;
    const rect = divRef.current.getBoundingClientRect();
    setPosition({ x: e.clientX - rect.left, y: e.clientY - rect.top });
  };

  const spotlightColor = dark ? 'rgba(255,255,255,0.08)' : 'rgba(72,176,100,0.08)'; 
  
  const baseStyle = dark 
    ? "bg-[#403e56] border-[#566068]/30 shadow-2xl text-white hover:border-[#48b064]/50" 
    : "bg-white/70 backdrop-blur-3xl border-gray-100 shadow-[0_8px_30px_rgb(0,0,0,0.04)] text-[#403e56] hover:border-[#48b064]/30 hover:shadow-[0_8px_40px_rgba(72,176,100,0.12)]";

  return (
    <div
      ref={divRef}
      onMouseMove={handleMouseMove}
      onFocus={() => setIsFocused(true)}
      onBlur={() => setIsFocused(false)}
      onMouseEnter={() => setOpacity(1)}
      onMouseLeave={() => setOpacity(0)}
      className={`relative overflow-hidden rounded-[2rem] border transition-all duration-500 hover:-translate-y-1 group ${baseStyle} ${className}`}
    >
      <div
        className="pointer-events-none absolute -inset-px opacity-0 transition duration-700 ease-out"
        style={{
          opacity,
          background: `radial-gradient(800px circle at ${position.x}px ${position.y}px, ${spotlightColor}, transparent 40%)`,
        }}
      />
      {children}
    </div>
  );
};

// ==========================================
// 3. 核心业务模块
// ==========================================

const Hero = () => {
  const offsetY = useParallax(0.35);

  return (
    <section className="relative min-h-[100vh] flex flex-col justify-center overflow-hidden bg-[#ffffff] pt-20 px-6 lg:px-12">
      
      {/* 肖像虚化背景图层 - 自适应 Next.js 静态文件托管路径 */}
      <div 
        className="absolute inset-0 z-0 bg-cover bg-center bg-no-repeat opacity-[0.12] filter blur-[8px] pointer-events-none scale-105"
        style={{ 
          backgroundImage: "url('/微信图片_20260512214903_17735_3.png')",
          transform: `translateY(${offsetY * 0.2}px)`
        }}
      />
      <div className="absolute inset-0 bg-gradient-to-b from-white/30 via-white/80 to-white z-0 pointer-events-none"></div>

      <div className="absolute top-0 right-0 w-[60vw] h-[60vw] rounded-full bg-[#48b064] blur-[160px] opacity-10 animate-pulse-slow mix-blend-multiply pointer-events-none"></div>
      <div className="absolute bottom-0 left-[-10%] w-[50vw] h-[50vw] rounded-full bg-[#403e56] blur-[140px] opacity-[0.06] mix-blend-multiply pointer-events-none"></div>

      <div className="container mx-auto max-w-7xl relative z-10" style={{ transform: `translateY(${-offsetY * 0.3}px)` }}>
        <Reveal>
          <div className="inline-flex items-center gap-3 px-5 py-2 rounded-full bg-white border border-[#403e56]/10 shadow-sm mb-6">
            <span className="w-2.5 h-2.5 rounded-full bg-[#48b064] animate-pulse"></span>
            <span className="text-sm text-[#566068] font-medium tracking-wide">AI Native 产品实习候选人</span>
          </div>
        </Reveal>
        
        <Reveal delay={100}>
          <h1 className="text-5xl md:text-7xl lg:text-[7.5rem] font-bold text-[#403e56] tracking-[0.05em] leading-[1.15] mb-6">
            Hey，我是<br />
            <span className="relative inline-block mt-2 tracking-[0.1em]">
              刘安烨。
              <svg className="absolute w-full h-4 -bottom-2 left-0 text-[#48b064] opacity-40" viewBox="0 0 100 10" preserveAspectRatio="none">
                <path d="M0 5 Q 50 15 100 5" stroke="currentColor" strokeWidth="4" fill="transparent" />
              </svg>
            </span>
          </h1>
        </Reveal>

        <Reveal delay={200}>
          <div className="inline-flex items-center gap-2 px-5 py-2.5 mb-8 bg-[#48b064]/10 border border-[#48b064]/20 rounded-xl text-[#48b064] font-medium tracking-wide shadow-sm">
            <span className="text-lg">⚡️</span> 可一周内到岗 <span className="mx-2 opacity-50">|</span> 可连续实习 4–6 个月
          </div>
        </Reveal>

        <Reveal delay={300}>
          <p className="text-sm md:text-base text-[#566068] max-w-2xl leading-loose font-light mb-12">
            <span className="font-medium text-[#403e56]">设计学背景，辅修计算机科学。</span><br/>
            我希望进入 AI 产品 / 大模型应用 / Agent Workflow 团队，从基础执行、Prompt 测试、用户反馈归类、AI Workflow 拆解和 Demo 原型开始，学习真实 AI 产品如何从需求走向落地。
          </p>
        </Reveal>

        <Reveal delay={450} className="flex flex-wrap items-center gap-4 md:gap-5">
          <a href="#projects" className="group relative inline-flex items-center justify-center gap-2 px-6 py-3 md:px-8 md:py-4 bg-[#403e56] text-white rounded-full font-semibold overflow-hidden transition-all hover:bg-[#48b064] hover:shadow-[0_8px_30px_rgba(72,176,100,0.3)] hover:scale-105">
            <span className="relative z-10">查看项目</span>
            <ArrowUpRight className="w-5 h-5 relative z-10 group-hover:rotate-45 transition-transform" />
          </a>
          
          <a href="#capabilities" className="group relative inline-flex items-center justify-center gap-2 px-6 py-3 md:px-8 md:py-4 bg-white text-[#403e56] border border-[#403e56]/10 shadow-sm rounded-full font-semibold transition-all hover:border-[#48b064]/50 hover:text-[#48b064] hover:shadow-[0_8px_30px_rgba(72,176,100,0.1)] hover:-translate-y-0.5">
            <Map className="w-4 h-4 md:w-5 md:h-5" />
            <span>查看能力地图</span>
          </a>

          <a href="/resume.pdf" target="_blank" className="group relative inline-flex items-center justify-center gap-2 px-6 py-3 md:px-8 md:py-4 bg-transparent text-[#566068] rounded-full font-medium transition-all hover:bg-[#403e56]/5 hover:text-[#403e56]">
            <Download className="w-4 h-4 md:w-5 md:h-5" />
            <span>下载简历</span>
          </a>

          <a href="#contact" className="px-4 py-3 text-[#566068] font-medium hover:text-[#48b064] transition-colors underline underline-offset-4 decoration-[#48b064]/40 hover:decoration-[#48b064]">
            联系我
          </a>
        </Reveal>
      </div>
    </section>
  );
};

const AiPhilosophy = () => {
  return (
    <section id="philosophy" className="py-32 bg-[#f8f9fa] relative border-y border-gray-100 overflow-hidden">
      <div className="absolute top-0 right-1/4 w-96 h-96 bg-[#48b064]/5 blur-[100px] rounded-full pointer-events-none"></div>

      <div className="container mx-auto px-6 lg:px-12 max-w-7xl">
        <Reveal>
          <h2 className="text-4xl md:text-5xl font-bold text-[#403e56] tracking-tight mb-16">
            我如何理解 AI Native 产品 <span className="text-[#48b064]">.</span>
          </h2>
        </Reveal>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-16 items-center">
          <div className="lg:col-span-6 space-y-10">
            <Reveal delay={100}>
              <p className="text-lg text-[#566068] leading-relaxed">
                过去我理解 AI，是一个可以提高效率的工具。<br/>
                但在持续使用 <span className="font-medium text-[#403e56]">ChatGPT, Claude, Gemini, Cursor, Codex, ComfyUI</span> 等工具后，我逐渐意识到：
              </p>
            </Reveal>

            <Reveal delay={200}>
              <div className="p-8 rounded-[2rem] bg-white border border-[#403e56]/5 shadow-sm relative overflow-hidden group hover:border-[#48b064]/20 transition-colors">
                <div className="absolute top-0 left-0 w-1.5 h-full bg-[#48b064]"></div>
                <p className="text-xl font-bold text-[#403e56] mb-6">
                  AI Native 产品不是把 AI 加到旧功能上，<br/>而是重新思考：
                </p>
                <ul className="space-y-4 text-[#566068] font-medium">
                  {[
                    "用户输入应该是什么？", 
                    "AI 需要怎样的 Context？", 
                    "哪些任务可以交给 Agent？", 
                    "哪些环节必须有人校验？", 
                    "输出结果如何被评估和迭代？", 
                    "产品体验为什么成立，而不是功能“勉写可用”？"
                  ].map((item, i) => (
                    <li key={i} className="flex items-start gap-3">
                      <span className="w-1.5 h-1.5 rounded-full bg-[#48b064] mt-2.5 shrink-0 opacity-80"></span>
                      <span>{item}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </Reveal>

            <Reveal delay={300}>
              <p className="text-xl font-medium text-[#403e56] leading-relaxed border-l-4 border-[#48b064] pl-6 py-3 bg-[#48b064]/5 rounded-r-2xl">
                所以我现在更关注的不是“AI 能不能回答”，而是：<br/>
                <span className="text-[#48b064] font-bold mt-2 inline-block">AI 如何进入一个真实流程，并把人、模型、工具、数据和反馈重新组织成新的工作方式。</span>
              </p>
            </Reveal>
          </div>

          <div className="lg:col-span-6 flex flex-col gap-12 lg:pl-10">
            <Reveal delay={200} direction="left">
              <div className="space-y-4">
                <h4 className="text-sm font-bold tracking-widest text-[#566068] uppercase opacity-70">传统产品思路</h4>
                <div className="flex flex-wrap items-center gap-3 p-5 rounded-[1.5rem] bg-white border border-gray-200 text-[#566068] shadow-sm grayscale opacity-70">
                  <div className="flex items-center gap-2 px-4 py-2.5 bg-gray-50 rounded-xl border border-gray-100 font-medium whitespace-nowrap"><MousePointerClick size={16}/> 用户点击功能</div>
                  <ArrowRight size={16} className="text-gray-400 shrink-0" />
                  <div className="flex items-center gap-2 px-4 py-2.5 bg-gray-50 rounded-xl border border-gray-100 font-medium whitespace-nowrap"><Settings size={16}/> 系统返回结果</div>
                </div>
              </div>
            </Reveal>

            <Reveal delay={400} direction="left">
              <div className="space-y-4">
                <h4 className="text-sm font-bold tracking-widest text-[#48b064] uppercase flex items-center gap-2">
                  <Sparkles size={16} /> AI Native 产品思路
                </h4>
                <SpotlightCard className="p-8">
                  <div className="flex flex-col gap-5 relative">
                    <div className="absolute left-[1.125rem] top-8 bottom-8 w-px bg-gradient-to-b from-[#48b064]/50 via-[#48b064]/20 to-[#48b064]/50"></div>

                    {[
                      { icon: <MessageSquare size={16}/>, text: "用户意图" },
                      { icon: <Layers size={16}/>, text: "Context 收集" },
                      { icon: <BrainCircuit size={16}/>, text: "Agent 拆解任务" },
                      { icon: <Workflow size={16}/>, text: "Tool Use / Workflow 执行" },
                      { icon: <UserCheck size={16}/>, text: "人工校验" },
                      { icon: <RefreshCw size={16}/>, text: "反馈迭代" },
                    ].map((step, idx) => (
                      <div key={idx} className="flex items-center gap-5 relative z-10 group/step">
                        <div className={`w-9 h-9 shrink-0 rounded-full flex items-center justify-center border-2 transition-all duration-300 ${idx === 0 || idx === 5 ? 'bg-[#48b064] text-white border-[#48b064] shadow-[0_0_15px_rgba(72,176,100,0.4)]' : 'bg-white text-[#48b064] border-[#48b064]/30 group-hover/step:border-[#48b064] group-hover/step:bg-[#48b064]/10'}`}>
                          {step.icon}
                        </div>
                        <div className="flex-1 px-5 py-3.5 bg-white/60 backdrop-blur-md border border-[#403e56]/5 rounded-xl shadow-sm text-[#403e56] font-medium group-hover/step:border-[#48b064]/30 group-hover/step:shadow-md transition-all duration-300 cursor-default">
                          {step.text}
                        </div>
                      </div>
                    ))}
                  </div>
                </SpotlightCard>
              </div>
            </Reveal>
          </div>
        </div>
      </div>
    </section>
  );
};

const AboutMe = () => {
  return (
    <section id="about" className="py-32 bg-[#ffffff] relative z-20">
      <div className="container mx-auto px-6 lg:px-12 max-w-7xl">
        <Reveal>
          <div className="mb-16">
            <h2 className="text-4xl md:text-5xl font-bold text-[#403e56] tracking-tight mb-4">
              从设计到 AI Native
            </h2>
            <p className="text-2xl md:text-3xl font-light text-[#566068]">
              不是跳跃，而是<span className="text-[#48b064] font-medium">迁移</span>。
            </p>
          </div>
        </Reveal>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
          <Reveal delay={100} className="h-full">
            <SpotlightCard className="p-10 h-full flex flex-col justify-start bg-[#f8f9fa] border-none shadow-none">
              <div className="w-12 h-12 rounded-2xl bg-[#48b064]/10 text-[#48b064] flex items-center justify-center mb-8 border border-[#48b064]/20">
                <Compass size={24} />
              </div>
              <p className="text-[#566068] leading-relaxed mb-6">
                我的本科训练来自设计，也辅修计算机科学。<br/><br/>
                设计让我习惯<span className="font-bold text-[#403e56]">观察真实场景</span>：
              </p>
              <div className="mt-auto p-5 rounded-2xl bg-white border border-gray-100 shadow-sm text-[#403e56] font-medium leading-relaxed">
                用户怎么走、在哪里停留、为什么困惑、什么体验会被记住。
              </div>
            </SpotlightCard>
          </Reveal>

          <Reveal delay={200} className="h-full">
            <SpotlightCard className="p-10 h-full flex flex-col justify-start bg-[#f8f9fa] border-none shadow-none">
              <div className="w-12 h-12 rounded-2xl bg-[#403e56]/5 text-[#403e56] flex items-center justify-center mb-8 border border-[#403e56]/10">
                <Terminal size={24} />
              </div>
              <p className="text-[#566068] leading-relaxed mb-6">
                计算机辅修和 AI 工具实践让我开始<span className="font-bold text-[#403e56]">理解底层</span>：<br/><br/>
                一个产品不只是界面和概念，还包括：
              </p>
              <div className="mt-auto p-5 rounded-2xl bg-white border border-gray-100 shadow-sm text-[#403e56] font-medium leading-relaxed">
                输入输出、数据结构、API 调用、部署成本、模型能力边界和工程协作。
              </div>
            </SpotlightCard>
          </Reveal>
        </div>

        <Reveal delay={300}>
          <div className="p-10 md:p-14 rounded-[2rem] bg-[#403e56] text-white relative overflow-hidden group shadow-xl">
            <div className="absolute -top-32 -right-32 w-96 h-96 bg-[#48b064]/30 blur-[100px] rounded-full mix-blend-screen pointer-events-none group-hover:scale-110 group-hover:bg-[#48b064]/40 transition-all duration-1000"></div>
            
            <div className="relative z-10 max-w-4xl">
              <div className="flex items-center gap-3 mb-8 text-[#48b064]">
                <Zap size={20} className="fill-current" />
                <span className="font-mono text-sm tracking-widest uppercase font-bold">Why AI Product</span>
              </div>
              
              <p className="text-xl md:text-2xl font-light leading-relaxed mb-8 text-gray-300">
                我转向 AI 产品，不是因为单纯追热点，而是因为我在真实项目中反复看到：<br/>
                <span className="font-bold text-white mt-2 inline-block">很多工作不是没有价值，而是流程太低效。</span>
              </p>
              
              <p className="text-gray-400 leading-relaxed mb-10 max-w-3xl">
                调研、建模、出图、改稿、写汇报、整理反馈、复盘问题... 这些环节里有大量可以被 AI 重新组织的空间。
              </p>

              <div className="h-px w-full bg-white/10 mb-10"></div>

              <p className="text-xl md:text-2xl font-medium leading-relaxed">
                我希望成为的不是传统 PM，也不是纯算法工程师，<br/>
                而是一个能把 <span className="text-[#48b064]">真实需求</span>、<span className="text-[#48b064]">AI 能力</span> 和 <span className="text-[#48b064]">产品流程</span> 连接起来的
                <span className="block mt-4 text-5xl md:text-7xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-white via-white to-[#48b064] tracking-tighter">
                  AI Native Builder.
                </span>
              </p>
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
};

const Capabilities = () => {
  const skills = [
    {
      title: "AI Product Sense",
      icon: <Target size={24} />,
      desc: "能做需求分析、竞品研究、用户反馈归因、PRD 初稿 and MVP 拆解。",
      focus: "关注产品不是“功能能用”，而是体验为什么成立、用户为什么继续使用。",
      tools: ["需求分析", "竞品研究", "用户反馈", "PRD", "MVP", "验收指标", "体验优化"],
      dark: true,
      span: "md:col-span-1 lg:col-span-2"
    },
    {
      title: "Agent Workflow",
      icon: <Workflow size={24} />,
      desc: "能把任务拆成输入、处理、输出、校验和迭代流程。",
      focus: "关注 Agent 如何进入真实业务，而不只是把 AI 当问答工具。",
      tools: ["Prompt", "Agent Workflow", "Context", "Memory", "Structured Output", "Bad Case", "Coze", "n8n"],
      dark: false,
      span: "md:col-span-1 lg:col-span-2"
    },
    {
      title: "AI Coding & Demo",
      icon: <Terminal size={24} />,
      desc: "能用 AI Coding 工具辅助理解代码、做 Web 原型、调 API、整理 README 和 Demo。",
      focus: "目标是降低原型验证成本，而不是和工程师硬拼底层开发。",
      tools: ["Codex", "Claude Code", "Cursor", "HTML/CSS/JS", "Next.js", "React", "API", "GitHub"],
      dark: true,
      span: "md:col-span-1 lg:col-span-2"
    },
    {
      title: "AIGC Workflow",
      icon: <Palette size={24} />,
      desc: "能用 AIGC 工具做视觉生成、风格探索、空间方案表达和文旅内容生成。",
      focus: "关注生成结果是否可控、可用、可复用，而不是只看图好不好看。",
      tools: ["Stable Diffusion", "SDXL", "Flux", "ComfyUI", "ControlNet", "LoRA", "Text-to-Image", "Image-to-Image"],
      dark: false,
      span: "md:col-span-1 lg:col-span-3"
    },
    {
      title: "Data & Evaluation",
      icon: <BarChart3 size={24} />,
      desc: "能做基础数据整理、用户反馈分类、Prompt A/B 测试和 AI 输出质量复盘。",
      focus: "关注 AI 产品是否真的解决问题，而不是只展示生成能力。",
      tools: ["Excel", "SQL", "Prompt A/B Test", "输出可用率", "任务完成率", "用户反馈归因"],
      dark: true,
      span: "md:col-span-2 lg:col-span-3"
    }
  ];

  return (
    <section id="capabilities" className="py-32 bg-[#f8f9fa] relative z-20 border-y border-gray-100">
      <div className="container mx-auto px-6 lg:px-12 max-w-7xl">
        <Reveal>
          <div className="mb-16">
            <h2 className="text-4xl md:text-5xl font-bold text-[#403e56] tracking-tight mb-4">
              AI Native 产品核心技能 <span className="text-[#48b064]">.</span>
            </h2>
            <p className="text-[#566068] text-lg font-light max-w-2xl">
              构建基于大模型时代的工具栈矩阵。我关注的不只是技术参数，而是<span className="font-medium text-[#403e56]">真实的业务提效与用户体验</span>。
            </p>
          </div>
        </Reveal>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-6 gap-6">
          {skills.map((skill, idx) => (
            <Reveal key={idx} delay={idx * 100} direction="up" className={skill.span}>
              <SpotlightCard dark={skill.dark} className="p-8 flex flex-col h-full group">
                <div className="mb-8">
                  <div className={`w-12 h-12 rounded-2xl flex items-center justify-center mb-6 border transition-transform duration-500 group-hover:scale-110 group-hover:-rotate-3 ${skill.dark ? 'bg-[#48b064]/10 border-[#48b064]/20 text-[#48b064]' : 'bg-[#403e56]/5 border-[#403e56]/10 text-[#403e56] group-hover:text-[#48b064] group-hover:border-[#48b064]/30'}`}>
                    {skill.icon}
                  </div>
                  
                  <h3 className={`text-2xl font-bold mb-4 ${skill.dark ? 'text-white' : 'text-[#403e56]'}`}>
                    {skill.title}
                  </h3>
                  <p className={`leading-relaxed text-sm md:text-base mb-6 ${skill.dark ? 'text-gray-300' : 'text-[#566068]'}`}>
                    {skill.desc}
                  </p>

                  <div className={`p-4 rounded-xl text-sm font-medium leading-relaxed border ${skill.dark ? 'bg-black/30 border-white/10 text-white/90' : 'bg-[#48b064]/5 border-[#48b064]/20 text-[#403e56]'}`}>
                    <div className="flex items-start gap-2">
                      <Lightbulb size={16} className={`shrink-0 mt-0.5 ${skill.dark ? 'text-[#48b064]' : 'text-[#48b064]'}`} />
                      <span>{skill.focus}</span>
                    </div>
                  </div>
                </div>

                <div className={`mt-auto pt-6 border-t ${skill.dark ? 'border-white/10' : 'border-gray-200'}`}>
                  <div className="flex flex-wrap gap-2">
                    {skill.tools.map(t => (
                      <span key={t} className={`px-2.5 py-1 text-xs md:text-sm font-medium rounded-md border backdrop-blur-sm ${skill.dark ? 'bg-white/5 border-white/10 text-white/70 hover:bg-white/10 hover:text-white transition-colors' : 'bg-white border-gray-200 text-[#566068] shadow-sm hover:border-[#48b064]/30 hover:text-[#48b064] transition-colors'}`}>
                        {t}
                      </span>
                    ))}
                  </div>
                </div>
              </SpotlightCard>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
};

const AiProductResearch = () => {
  const dimensions = [
    "用户意图怎么输入",
    "产品如何补充 Context",
    "模型输出是否稳定",
    "是否支持多轮任务推进",
    "是否能调用工具或外部数据",
    "输出结果能否被用户继续编辑、复用和沉淀",
    "产品是否形成新的工作流，而不是只停留在问答"
  ];

  const products = [
    {
      name: "ChatGPT",
      icon: <Bot size={28} />,
      dark: false,
      focus: "通用任务处理、多轮对话、工具整合",
      desc: <>
        让我理解到，通用大模型产品的核心<span className="font-bold text-[#403e56]">不是“回答问题”</span>，而是能否在用户不明确表达需求时，帮助用户<span className="font-bold text-[#48b064]">补全任务、结构化问题、推进下一步行动</span>。
      </>
    },
    {
      name: "Claude",
      icon: <FileText size={28} />,
      dark: true,
      focus: "长文本理解、文档处理、写作稳定性",
      desc: <>
        它的优势让我关注到 AI 产品中的 Context 长度和文本组织能力。对于产品文档、长材料分析、结构化写作，它更像是一个<span className="font-bold text-[#48b064]">协作型思考工具</span>。
      </>
    },
    {
      name: "Gemini",
      icon: <Globe size={28} />,
      dark: true,
      focus: "多模态、Google 生态、跨工具协作",
      desc: <>
        让我关注多模态输入与生态联动，也让我意识到 <span className="font-bold text-white">AI 产品未来不只是单点功能，而是多个工作场景之间的连接</span>。
      </>
    },
    {
      name: "AI Coding",
      icon: <Terminal size={28} />,
      dark: false,
      focus: "需求到代码、工程协作、API 逻辑",
      desc: <>
        工具让我看到，未来产品助理不一定要成为纯开发，但需要<span className="font-bold text-[#403e56]">理解代码结构、文件路径、报错和部署逻辑</span>，才能更好地和工程协作。
      </>
    }
  ];

  return (
    <section id="research" className="py-32 bg-[#ffffff] relative z-20">
      <div className="container mx-auto px-6 lg:px-12 max-w-7xl">
        <Reveal>
          <div className="mb-16 max-w-3xl">
            <h2 className="text-4xl md:text-5xl font-bold text-[#403e56] tracking-tight mb-6">
              我如何研究 AI 产品，<br/>
              而不是<span className="text-[#48b064]">只使用</span>它们。
            </h2>
          </div>
        </Reveal>

        <Reveal delay={100}>
          <div className="mb-12 p-8 md:p-12 bg-[#f8f9fa] rounded-[2.5rem] border border-gray-100 shadow-sm relative overflow-hidden group">
            <div className="absolute top-0 right-0 w-96 h-96 bg-[#48b064]/5 rounded-full blur-[100px] pointer-events-none group-hover:bg-[#48b064]/10 transition-colors duration-1000"></div>
            
            <div className="flex items-center gap-4 mb-10 relative z-10">
               <div className="w-12 h-12 rounded-2xl bg-[#48b064]/10 text-[#48b064] flex items-center justify-center border border-[#48b064]/20">
                 <ListChecks size={24} />
               </div>
               <h3 className="text-2xl font-bold text-[#403e56]">我将 AI 产品拆解为 7 个维度：</h3>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-y-6 gap-x-12 relative z-10">
              {dimensions.map((dim, idx) => (
                <div key={idx} className="flex items-start gap-3">
                  <CheckCircle2 size={20} className="text-[#48b064] shrink-0 mt-0.5 opacity-80" />
                  <span className="text-[#566068] font-medium leading-relaxed">{dim}</span>
                </div>
              ))}
            </div>
          </div>
        </Reveal>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {products.map((product, idx) => (
            <Reveal key={idx} delay={200 + idx * 100} className="h-full">
              <SpotlightCard dark={product.dark} className="p-8 md:p-10 flex flex-col justify-between h-full">
                 <div className="mb-8">
                    <div className="flex justify-between items-start mb-8">
                       <div className={`w-14 h-14 rounded-2xl flex items-center justify-center border ${product.dark ? 'bg-white/10 border-white/20 text-white' : 'bg-[#403e56]/5 border-[#403e56]/10 text-[#403e56]'}`}>
                          {product.icon}
                       </div>
                       <span className={`text-xs font-mono tracking-widest uppercase px-4 py-1.5 rounded-full border ${product.dark ? 'bg-white/10 border-white/20 text-white' : 'bg-[#403e56]/5 border-[#403e56]/10 text-[#403e56]'}`}>
                          {product.name}
                       </span>
                    </div>
                    <div className="space-y-3">
                       <h4 className={`text-xs font-bold tracking-widest uppercase ${product.dark ? 'text-white/50' : 'text-[#566068]/50'}`}>观察重点</h4>
                       <p className={`font-semibold text-lg ${product.dark ? 'text-[#48b064]' : 'text-[#48b064]'}`}>
                         {product.focus}
                       </p>
                    </div>
                 </div>
                 
                 <div className={`pt-8 border-t ${product.dark ? 'border-white/10' : 'border-gray-200'}`}>
                    <p className={`text-lg leading-relaxed font-light ${product.dark ? 'text-gray-300' : 'text-[#566068]'}`}>
                       {product.desc}
                    </p>
                 </div>
              </SpotlightCard>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
};

interface ProjectModalProps {
  project: {
    title: string;
    subtitle: string;
    renderContent: () => React.ReactNode;
  } | null;
  onClose: () => void;
}

const ProjectModal: React.FC<ProjectModalProps> = ({ project, onClose }) => {
  useEffect(() => {
    document.body.style.overflow = 'hidden';
    return () => { document.body.style.overflow = 'unset'; };
  }, []);

  if (!project) return null;

  return (
    <div className="fixed inset-0 z-[100] flex items-center justify-center p-4 md:p-8 bg-[#403e56]/60 backdrop-blur-md transition-opacity animate-in fade-in duration-300">
      <div className="absolute inset-0" onClick={onClose}></div>
      <div className="relative bg-white w-full max-w-5xl max-h-[95vh] rounded-[2rem] shadow-2xl flex flex-col animate-in slide-in-from-bottom-8 duration-500 overflow-hidden border border-white/20">
        <div className="flex justify-between items-start p-8 md:px-12 md:py-8 border-b border-gray-100 bg-white/90 backdrop-blur-xl z-10">
          <div className="pr-8">
            <h2 className="text-3xl md:text-4xl font-bold text-[#403e56] leading-tight mb-3">{project.title}</h2>
            <p className="text-[#48b064] text-lg font-medium">{project.subtitle}</p>
          </div>
          <button 
            onClick={onClose} 
            className="p-3 bg-gray-50 rounded-full hover:bg-[#48b064] hover:text-white text-[#566068] transition-all duration-300 shrink-0"
          >
            <X size={24} />
          </button>
        </div>

        <div className="p-8 md:p-12 overflow-y-auto text-[#566068] leading-relaxed space-y-12 bg-[#fcfcfc]">
          {project.renderContent()}
        </div>
      </div>
    </div>
  );
};

interface ProjectData {
  id: string;
  title: string;
  subtitle: string;
  cardSpan: string;
  dark: boolean;
  cardContent: React.ReactNode;
  renderContent: () => React.ReactNode;
}

const BentoProjects = () => {
  const [activeProject, setActiveProject] = useState<ProjectData | null>(null);

  const projectsData: ProjectData[] = [
    {
      id: "harbin",
      title: "哈尔滨冰雪大世界文旅 AIGC Agent",
      subtitle: "真实商业文旅项目经历 + AIGC 互动与文创转化工作流重构",
      cardSpan: "md:col-span-2 md:row-span-2",
      dark: true,
      cardContent: (
        <div className="absolute inset-0 p-10 flex flex-col justify-between z-10">
          <div className="flex justify-between items-start">
            <span className="px-4 py-1.5 rounded-full text-xs font-bold tracking-wider bg-[#48b064]/20 text-[#48b064] border border-[#48b064]/30 backdrop-blur-md">Project 01</span>
            <div className="w-12 h-12 rounded-full bg-white/10 backdrop-blur-md flex items-center justify-center text-white opacity-0 group-hover:opacity-100 -translate-y-4 group-hover:translate-y-0 transition-all duration-500 shadow-lg">
              <ArrowUpRight />
            </div>
          </div>
          <div>
            <h3 className="text-4xl lg:text-5xl font-bold text-white mb-6 leading-tight group-hover:text-[#48b064] transition-colors">哈尔滨冰雪大世界<br/>文旅 AIGC Agent</h3>
            <p className="text-gray-300 font-light mb-8 max-w-md line-clamp-2">基于真实商业文旅展陈项目的 AI 化重构，探索 AIGC 互动与文创转化工作流。</p>
            <div className="flex flex-wrap gap-2">
              {['AIGC', 'Agent Workflow', '商业文旅重构'].map(t => <span key={t} className="text-xs text-white/80 bg-white/10 px-3 py-1.5 rounded-md backdrop-blur-sm border border-white/5">{t}</span>)}
            </div>
          </div>
        </div>
      ),
      renderContent: () => (
        <>
          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Target size={20} className="text-[#48b064]"/> 项目定位</h4>
            <p>这是一个基于真实商业文旅展陈项目的 AI 化重构案例。<br/>2024 年参与哈尔滨冰雪大世界梦幻冰雪馆一期展陈设计，主要负责建模、渲染和方案表达；后续基于 AI 工具的发展，复盘传统文旅展陈流程，将其重构为 AIGC 内容生成、AR 展示、社交分享和文创转化的产品工作流。</p>
          </section>

          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Search size={20} className="text-[#48b064]"/> 需求洞察</h4>
            <p className="mb-4">传统文旅展陈的核心问题不是“视觉不够好看”，而是<strong>游客参与链路较短：看见展陈 → 拍照打卡 → 离开</strong>。</p>
            <div className="p-6 bg-white rounded-2xl border border-gray-100 shadow-sm">
              <p className="font-medium text-[#403e56] mb-4">在真实项目过程中，我观察到文旅展陈存在几个可以被 AI 重构的环节：</p>
              <ul className="space-y-3">
                {["游客参与感不足，互动方式较单一", "展陈内容难以根据用户偏好生成个性化体验", "文创产品和展陈体验之间连接较弱", "大视觉方案依赖人工建模、渲染和反复修改", "项目交付中反馈频繁，内容迭代成本高"].map((text, i) => (
                  <li key={i} className="flex gap-3"><CheckCircle2 size={18} className="text-[#48b064] shrink-0 mt-0.5"/> <span>{text}</span></li>
                ))}
              </ul>
            </div>
          </section>

          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Workflow size={20} className="text-[#48b064]"/> AI 产品化方案</h4>
            <p className="mb-4">我将原有文旅展陈体验重构为全新的用户链路：</p>
            <div className="flex flex-wrap items-center gap-3 mb-6 p-6 bg-gray-50 rounded-2xl border border-gray-100">
               {['触达', '参与', '生成', '展示', '分享', '转化'].map((step, i, arr) => (
                 <React.Fragment key={i}>
                    <span className="px-5 py-2.5 bg-white text-[#403e56] rounded-xl font-bold shadow-sm">{step}</span>
                    {i < arr.length - 1 && <ArrowRight size={18} className="text-gray-400" />}
                 </React.Fragment>
               ))}
            </div>
            <div className="space-y-3 pl-4 border-l-4 border-[#48b064]">
              <p><strong>产品流程：</strong>扫码进入 → 选择冰雪主题 / 城市文化元素 / 色彩风格 → AIGC 生成专属冰雪视觉 → AR 展示生成内容 → 生成可分享海报 → 延展为文创图案 / 纪念品预览</p>
            </div>
          </section>

          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><BrainCircuit size={20} className="text-[#48b064]"/> Agent / Workflow 设计</h4>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="p-6 bg-white border border-gray-100 rounded-2xl shadow-sm">
                <h5 className="font-bold text-[#403e56] mb-2">1. 用户输入</h5>
                <p className="text-sm">冰雪主题、哈尔滨城市符号、角色元素、色彩偏好、文创载体</p>
              </div>
              <div className="p-6 bg-[#48b064]/5 border border-[#48b064]/20 rounded-2xl shadow-sm">
                <h5 className="font-bold text-[#48b064] mb-2">2. Agent 处理</h5>
                <p className="text-sm text-[#403e56]">解析用户偏好 → 生成 Prompt → 调用 AIGC 工作流 → 输出视觉内容 → 根据规则校验结果</p>
              </div>
              <div className="p-6 bg-white border border-gray-100 rounded-2xl shadow-sm">
                <h5 className="font-bold text-[#403e56] mb-2">3. 人工校验</h5>
                <p className="text-sm">判断生成内容是否符合冰雪氛围、文化符号、视觉质量和文创适配性</p>
              </div>
              <div className="p-6 bg-white border border-gray-100 rounded-2xl shadow-sm">
                <h5 className="font-bold text-[#403e56] mb-2">4. 输出结果</h5>
                <p className="text-sm">游客专属视觉图、AR 展示素材、分享海报、文创产品图案</p>
              </div>
            </div>
          </section>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
            <section>
              <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Code2 size={20} className="text-[#48b064]"/> 技术与工具</h4>
              <p className="font-medium text-[#403e56] mb-2">已掌握 / 已接触：</p>
              <div className="flex flex-wrap gap-2 mb-6">
                {['Rhino', 'SketchUp', 'CAD', 'D5 Render', 'Photoshop'].map(t => <span key={t} className="px-3 py-1 bg-gray-100 rounded-md text-sm">{t}</span>)}
              </div>
              <p className="font-medium text-[#48b064] mb-2">后续 AI 化重构方向：</p>
              <div className="flex flex-wrap gap-2">
                {['Stable Diffusion', 'ComfyUI', 'ControlNet', 'LoRA', 'Prompt Template', 'AR 互动概念'].map(t => <span key={t} className="px-3 py-1 bg-[#48b064]/10 text-[#48b064] rounded-md text-sm">{t}</span>)}
              </div>
            </section>
            
            <section>
              <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Target size={20} className="text-[#48b064]"/> 可衡量指标</h4>
              <ul className="grid grid-cols-2 gap-3">
                {["互动完成率", "生成内容可用率", "分享率", "文创点击率", "文创转化率", "视觉方案生成效率", "人工修改减少比例"].map((text, i) => (
                  <li key={i} className="flex gap-2 items-center text-sm"><span className="w-1.5 h-1.5 rounded-full bg-[#48b064]"></span> {text}</li>
                ))}
              </ul>
            </section>
          </div>

          <section className="p-8 bg-[#403e56] text-white rounded-3xl mt-8 relative overflow-hidden">
             <div className="absolute top-0 right-0 w-64 h-64 bg-[#48b064]/20 blur-[80px] rounded-full"></div>
             <div className="relative z-10">
               <h4 className="text-xl font-bold mb-4">总结思考</h4>
               <p className="text-gray-300 leading-relaxed text-lg font-light">
                 2024 年项目执行阶段，我主要使用传统工具完成商业项目交付。后续随着 AIGC 工具成熟，我开始反向复盘该项目。<br/><br/>
                 <strong className="text-white">我不是只会做传统效果图，而是能从真实商业项目中看到业务问题，并尝试将传统文旅展陈流程转化为 AIGC Agent / AI Workflow / 文创转化产品链路。</strong>
               </p>
             </div>
          </section>
        </>
      )
    },
    {
      id: "hulin",
      title: "鸡西市虎林文创 AI Agent",
      subtitle: "面向地方文化 IP 的文创产品生成、风格优化与内容复用工作流",
      cardSpan: "md:col-span-2 md:row-span-1",
      dark: false,
      cardContent: (
        <div className="absolute inset-0 p-8 flex flex-col justify-between z-10">
          <div className="flex justify-between items-start">
            <span className="px-4 py-1.5 rounded-full text-xs font-bold tracking-wider bg-[#403e56]/5 text-[#403e56] border border-[#403e56]/10">Project 02</span>
            <div className="w-10 h-10 rounded-full bg-white shadow-sm flex items-center justify-center text-[#403e56] opacity-0 group-hover:opacity-100 transition-all duration-300 border border-gray-100 group-hover:border-[#48b064] group-hover:text-[#48b064]">
              <ArrowUpRight size={20} />
            </div>
          </div>
          <div>
            <h3 className="text-2xl md:text-3xl font-bold text-[#403e56] group-hover:text-[#48b064] transition-colors mb-3">鸡西市虎林文创 AI Agent</h3>
            <p className="text-[#566068] font-light text-sm max-w-sm line-clamp-2">面向地方文化 IP 的文创产品生成、风格优化与内容复用工作流，解决初创团队设计产能瓶颈。</p>
          </div>
        </div>
      ),
      renderContent: () => (
        <>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-12 mb-12">
            <section>
              <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Compass size={20} className="text-[#48b064]"/> 项目定位 & 我的角色</h4>
              <p className="mb-6">这是一个面向地方文旅 / 文创团队的 AI Agent 工作流项目，目标是把地方文化元素调研、文创创意生成、草图风格探索、视觉方案筛选和产品表达流程，整理成<strong>低成本、可复用</strong>的 AI 工作流。</p>
              <div className="flex flex-wrap gap-2">
                {['文化调研', '流程拆解', '工作流规划', 'Prompt设计', '生成流程设计', '归档规则设计'].map(t => <span key={t} className="px-3 py-1 bg-gray-100 rounded-md text-sm">{t}</span>)}
              </div>
            </section>

            <section>
              <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Search size={20} className="text-[#48b064]"/> 需求洞察</h4>
              <ul className="space-y-3 p-6 bg-white border border-gray-100 rounded-2xl shadow-sm">
                {[
                  "地方文化素材分散，难以快速转化为设计语言",
                  "调研到草图再到视觉风格，需要大量人工试错",
                  "小团队缺少稳定设计产能，内容生成和风格统一成本高",
                  "生成出来的素材缺少筛选和归档机制，难以复用",
                  "文创产品往往停留在单次方案，没有形成可持续内容生产流程"
                ].map((text, i) => (
                  <li key={i} className="flex gap-3 text-sm"><CheckCircle2 size={16} className="text-[#48b064] shrink-0 mt-0.5"/> <span>{text}</span></li>
                ))}
              </ul>
            </section>
          </div>

          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Layers size={20} className="text-[#48b064]"/> 业务流程拆解对比</h4>
            <div className="flex flex-col md:flex-row gap-6">
               <div className="flex-1 p-6 bg-gray-50 rounded-2xl border border-gray-200 opacity-80">
                  <h5 className="font-bold text-[#566068] mb-4 uppercase text-xs tracking-widest">传统流程</h5>
                  <div className="text-sm space-y-2 text-[#566068] flex flex-col">
                    {['文化素材调研', '提取地方符号', '人工头脑风暴', '草图尝试', '建模/视觉优化', '文创产品表达', '修改反馈'].map((s, i, a) => (
                      <React.Fragment key={i}>
                        <div className="py-2 px-4 bg-white border border-gray-200 rounded-lg">{s}</div>
                        {i !== a.length - 1 && <div className="mx-auto w-px h-3 bg-gray-300"></div>}
                      </React.Fragment>
                    ))}
                  </div>
               </div>
               <div className="flex-1 p-6 bg-[#48b064]/5 rounded-2xl border border-[#48b064]/20 shadow-sm relative">
                  <div className="absolute -left-4 top-1/2 -translate-y-1/2 w-8 h-8 bg-white rounded-full flex items-center justify-center border border-gray-200 z-10 hidden md:flex"><Zap size={16} className="text-[#48b064]"/></div>
                  <h5 className="font-bold text-[#48b064] mb-4 uppercase text-xs tracking-widest">AI Agent 重构流程</h5>
                  <div className="text-sm space-y-2 text-[#403e56] flex flex-col font-medium">
                    {['文化素材输入', 'AI提取关键词和文化元素', 'Prompt 生成', 'AIGC草图/视觉风格探索', '人工筛选', '产品建模/包装应用', '归档为可复用模板'].map((s, i, a) => (
                      <React.Fragment key={i}>
                        <div className="py-2 px-4 bg-white border border-[#48b064]/20 rounded-lg shadow-sm text-center">{s}</div>
                        {i !== a.length - 1 && <div className="mx-auto w-px h-3 bg-[#48b064]/40"></div>}
                      </React.Fragment>
                    ))}
                  </div>
               </div>
            </div>
          </section>

          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-6 mt-12 flex items-center gap-2"><Workflow size={20} className="text-[#48b064]"/> Agent Workflow 设计</h4>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
               {[
                 { step: "Step 1", title: "素材输入", desc: "输入地域文化、自然生态、边境故事等主题。" },
                 { step: "Step 2", title: "元素提取", desc: "大模型提取关键词、视觉元素、故事线和人群。" },
                 { step: "Step 3", title: "Prompt 生成", desc: "按照主题/符号/风格/载体/场景生成模板。" },
                 { step: "Step 4", title: "风格探索", desc: "SD/ComfyUI 生成视觉，ControlNet 控制草图。" },
                 { step: "Step 5", title: "产品表达", desc: "延展到文创载体（徽章、贴纸、纪念品等）。" },
                 { step: "Step 6", title: "结果归档", desc: "整理 Prompt、生成图、应用场景成模板库复用。" }
               ].map((item, i) => (
                 <div key={i} className="p-5 bg-white border border-gray-100 rounded-xl shadow-sm hover:border-[#48b064]/30 transition-colors">
                   <div className="text-xs font-bold text-[#48b064] mb-1">{item.step}</div>
                   <h5 className="font-bold text-[#403e56] mb-2">{item.title}</h5>
                   <p className="text-sm text-[#566068]">{item.desc}</p>
                 </div>
               ))}
            </div>
          </section>

          <section className="p-8 bg-[#f4f1ed] text-[#403e56] rounded-3xl mt-12 border border-[#d1ccc4]">
             <h4 className="text-xl font-bold mb-4">总结思考</h4>
             <p className="leading-relaxed text-lg font-light">
               我理解地方文旅与初创团队的现实限制：<strong>人少、预算少、内容需求多、修改频繁。</strong><br/><br/>
               我能将文化素材、设计流程和 AI 工具结合起来，搭建一个<span className="text-[#48b064] font-bold">先解决高频重复任务的 Agent 工作流</span>，而不是一开始就追求做大而全的平台。
             </p>
          </section>
        </>
      )
    },
    {
      id: "ielts",
      title: "IELTS Reading WebApp",
      subtitle: "从 HTML/CSS/JS 原型到 Next.js 架构升级的 AI 教育产品",
      cardSpan: "md:col-span-1 md:row-span-1",
      dark: false,
      cardContent: (
        <div className="absolute inset-0 p-8 flex flex-col justify-between z-10 group-hover:bg-[#48b064] transition-colors duration-500">
          <div className="flex justify-between items-start">
            <span className="text-[#48b064] group-hover:text-white text-sm font-bold tracking-widest uppercase transition-colors">Project 03</span>
            <div className="w-8 h-8 flex items-center justify-center text-[#403e56] group-hover:text-white transition-colors">
              <ArrowUpRight />
            </div>
          </div>
          <div>
            <h3 className="text-xl md:text-2xl font-bold text-[#403e56] group-hover:text-white mb-2 transition-colors">IELTS Reading WebApp</h3>
            <p className="text-[#566068] group-hover:text-white/80 text-sm font-light transition-colors line-clamp-2">解决雅思阅读训练的无结构痛点，规划可持续迭代的 AI 学习架构。</p>
          </div>
        </div>
      ),
      renderContent: () => (
        <>
          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Target size={20} className="text-[#48b064]"/> 项目定位</h4>
            <p>这是一个从个人真实学习痛点出发的 AI 教育产品原型。项目最初使用 HTML/CSS/JS 验证基础交互，后续计划升级为 Next.js/React 架构，支持大模型 API 接入、结构化输出和用户训练数据保存。</p>
          </section>

          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Search size={20} className="text-[#48b064]"/> 需求洞察与流程设计</h4>
            <div className="p-6 bg-white border border-gray-100 rounded-2xl shadow-sm mb-6">
              <p className="mb-4 text-[#403e56] font-medium">很多学习低效不是因为单词量不足，而是因为训练无结构：</p>
              <div className="flex flex-wrap gap-2">
                {['题干定位慢', '逻辑关系识别弱', '同义替换判断不稳定', '逐词翻译不抓结构', '错因无沉淀'].map(t => <span key={t} className="px-3 py-1.5 bg-[#ff4d4f]/5 text-[#ff4d4f] border border-[#ff4d4f]/20 rounded-md text-sm">{t}</span>)}
              </div>
            </div>
            
            <p className="font-bold text-[#403e56] mb-3">重构后的产品训练流程：</p>
            <div className="flex flex-wrap items-center gap-2 p-5 bg-[#48b064]/5 rounded-xl border border-[#48b064]/20">
               {['题干分析', '原文定位', '逻辑关系识别', '同义替换匹配', '错因分类', '复盘训练'].map((step, i, arr) => (
                 <React.Fragment key={i}>
                    <span className="font-medium text-[#48b064]">{step}</span>
                    {i < arr.length - 1 && <ArrowRight size={14} className="text-[#48b064]/50" />}
                 </React.Fragment>
               ))}
            </div>
          </section>

          <section>
            <h4 className="text-xl font-bold text-[#403e56] mb-4 flex items-center gap-2"><Layers size={20} className="text-[#48b064]"/> 两阶段架构升级</h4>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="p-6 bg-gray-50 border border-gray-200 rounded-2xl">
                <h5 className="font-bold text-[#566068] mb-3">阶段一：静态交互原型</h5>
                <p className="text-sm mb-3">使用 HTML/CSS/JS 搭建基础交互，先验证：</p>
                <ul className="space-y-2 text-sm text-[#566068]">
                  <li>• 主干句/修饰句标注需求</li>
                  <li>• 逻辑词高亮的作用</li>
                  <li>• 错因分类与交互直观性</li>
                </ul>
              </div>
              <div className="p-6 bg-white border border-[#48b064]/30 shadow-sm rounded-2xl relative overflow-hidden">
                <div className="absolute top-0 right-0 p-3 bg-[#48b064] text-white rounded-bl-2xl text-xs font-bold">Plan</div>
                <h5 className="font-bold text-[#403e56] mb-3">阶段二：Next.js 架构升级</h5>
                <p className="text-sm mb-3">拆分为可维护模块：</p>
                <div className="flex flex-wrap gap-2">
                  {['文章输入', 'AI 标注', '逻辑识别', '替换匹配', '错因复盘', '训练记录'].map(t => <span key={t} className="px-2 py-1 bg-gray-100 text-xs rounded border border-gray-200">{t}</span>)}
                </div>
              </div>
            </div>
          </section>

          <section className="p-8 bg-[#403e56] text-white rounded-3xl mt-12 relative overflow-hidden">
             <div className="absolute top-0 right-0 w-64 h-64 bg-[#48b064]/20 blur-[80px] rounded-full"></div>
             <div className="relative z-10">
               <h4 className="text-xl font-bold mb-4">总结思考</h4>
               <p className="leading-relaxed text-lg font-light">
                 我能从自己的真实学习痛点出发，把问题抽象为用户需求，再通过低成本原型验证流程是否成立。<br/><br/>
                 <strong className="text-white">同时，这也体现了我从静态页面到 Next.js 架构升级的产品化意识：先验证交互，再接入模型，再保存数据，最后形成可持续迭代的 AI WebApp。</strong>
               </p>
             </div>
          </section>
        </>
      )
    }
  ];

  return (
    <section id="projects" className="py-32 bg-[#f8f9fa] relative border-y border-gray-100">
      <div className="container mx-auto px-6 lg:px-12 max-w-7xl">
        <div className="flex justify-between items-end mb-16">
          <Reveal>
            <h2 className="text-4xl md:text-5xl font-bold text-[#403e56] tracking-tight">
              精选作品集 <span className="text-[#48b064]">.</span>
            </h2>
          </Reveal>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-4 auto-rows-[320px] gap-6">
          {projectsData.map((project, index) => (
            <Reveal 
              key={project.id} 
              delay={index * 100} 
              className={project.cardSpan}
            >
              <div 
                onClick={() => setActiveProject(project)}
                className="h-full cursor-pointer"
              >
                <SpotlightCard dark={project.dark} className="h-full group">
                  {project.cardContent}
                </SpotlightCard>
              </div>
            </Reveal>
          ))}

          <Reveal delay={300} className="md:col-span-1 md:row-span-1 h-full">
            <SpotlightCard className="h-full p-8 flex flex-col justify-between">
              <span className="text-[#48b064] text-sm font-bold tracking-widest uppercase">Coming Soon</span>
              <div>
                <h3 className="text-xl font-bold text-[#403e56] mb-2">更多 Agent 探索</h3>
                <p className="text-[#566068] text-sm font-light">持续重构工作流...</p>
              </div>
              <div className="absolute -bottom-10 -right-10 w-40 h-40 bg-[#403e56]/5 rounded-full blur-xl group-hover:scale-150 group-hover:bg-[#48b064]/10 transition-all duration-700"></div>
            </SpotlightCard>
          </Reveal>
        </div>
      </div>

      {activeProject && (
        <ProjectModal 
          project={activeProject} 
          onClose={() => setActiveProject(null)} 
        />
      )}
    </section>
  );
};

const Footer = () => {
  return (
    <footer id="contact" className="relative py-32 bg-[#403e56] overflow-hidden">
      <div className="absolute bottom-0 left-1/2 -translate-x-1/2 w-[80%] h-[300px] bg-gradient-to-t from-[#48b064]/20 via-[#48b064]/5 to-transparent blur-[80px] pointer-events-none"></div>

      <div className="container mx-auto px-6 lg:px-12 max-w-7xl relative z-10 text-center">
        <Reveal>
          <h2 className="text-5xl md:text-7xl font-bold text-white tracking-tight mb-8">
            开启下一个<br/>
            <span className="text-[#48b064]">
              创新可能
            </span>
          </h2>
          <p className="text-xl text-gray-300 font-light mb-12 max-w-2xl mx-auto">
            不论是颠覆性的新产品构想，还是追求极致体验的优化迭代，我都时刻准备好与您探讨。
          </p>
          
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-12 max-w-2xl mx-auto">
            <a 
              href="mailto:3130577758@qq.com" 
              className="w-full sm:w-auto flex items-center justify-center gap-3 px-6 py-4 rounded-2xl bg-white/5 border border-white/10 text-white font-mono hover:bg-[#48b064] hover:border-[#48b064] hover:scale-105 transition-all duration-300"
            >
              <Mail size={18} className="text-[#48b064]" />
              <span>3130577758@qq.com</span>
            </a>
            <a 
              href="tel:136-5731-0228" 
              className="w-full sm:w-auto flex items-center justify-center gap-3 px-6 py-4 rounded-2xl bg-white/5 border border-white/10 text-white font-mono hover:bg-[#48b064] hover:border-[#48b064] hover:scale-105 transition-all duration-300"
            >
              <Phone size={18} className="text-[#48b064]" />
              <span>136-5731-0228</span>
            </a>
          </div>
          
          <a 
            href="mailto:3130577758@qq.com" 
            className="inline-flex items-center gap-2 px-10 py-5 rounded-full bg-[#48b064] text-white font-medium hover:bg-white hover:text-[#403e56] transition-all duration-300 hover:scale-105 hover:shadow-xl"
          >
            <Mail className="w-5 h-5" /> 立即取得联系
          </a>
        </Reveal>

        <div className="mt-32 pt-8 border-t border-white/10 flex flex-col md:flex-row justify-between items-center gap-6">
          <p className="text-gray-400 text-sm font-light">© 2026 LIU ANYE. All rights reserved.</p>
          <div className="flex gap-6">
            <a href="#" className="w-10 h-10 rounded-full bg-white/5 flex items-center justify-center text-gray-400 hover:text-white hover:bg-[#48b064] transition-all">
              <Github className="w-5 h-5" />
            </a>
            <a href="#" className="w-10 h-10 rounded-full bg-white/5 flex items-center justify-center text-gray-400 hover:text-white hover:bg-[#48b064] transition-all">
              <ExternalLink className="w-5 h-5" />
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default function App() {
  return (
    <div className="min-h-screen bg-[#ffffff] text-[#566068] font-sans selection:bg-[#48b064] selection:text-white scroll-smooth overflow-x-hidden">
      <style dangerouslySetInnerHTML={{__html: `
        .animate-pulse-slow {
          animation: pulse 8s cubic-bezier(0.4, 0, 0.6, 1) infinite;
        }
      `}} />

      <nav className="fixed top-0 left-0 right-0 z-50 px-6 py-6 transition-all duration-300 pointer-events-none">
        <div className="container mx-auto max-w-7xl flex justify-end items-center pointer-events-auto">
          <div className="hidden md:flex gap-8 px-6 py-3 rounded-full bg-white/60 backdrop-blur-2xl border border-white shadow-sm">
            <a href="#projects" className="text-sm font-medium text-[#566068] hover:text-[#48b064] transition-colors">作品集</a>
            <a href="#contact" className="text-sm font-medium text-[#566068] hover:text-[#48b064] transition-colors">联系方式</a>
          </div>
        </div>
      </nav>

      <main>
        <Hero />
        <AiPhilosophy />
        <AboutMe />
        <Capabilities />
        <AiProductResearch />
        <BentoProjects />
      </main>

      <Footer />
    </div>
  );
}"""
    with open("app/page.tsx", "w", encoding="utf-8") as f:
        f.write(page_tsx)
    print("  📄 已生成核心主页面: app/page.tsx (已注入最新全内容及求职联系信息)")

def zip_project():
    print("📦 [2/4] 正在为您将项目文件压缩打包...")
    zip_name = "lay-ai-portfolio.zip"
    
    # 忽略打包的目录和文件
    exclude_files = [zip_name, "setup_project.py"]
    exclude_dirs = [".git", "node_modules", ".next", "out", "build"]
    
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('.'):
            # 过滤目录
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                if file in exclude_files:
                    continue
                file_path = os.path.join(root, file)
                # 写入 zip，保持相对路径
                zipf.write(file_path, os.path.relpath(file_path, '.'))
                
    print(f"✨ [3/4] 压缩成功！本地已生成压缩包: ./{zip_name}")

def print_instructions():
    print("\\n========================================================")
    print("🎉 [4/4] 恭喜您！您的 AI Native 个人作品集本地部署包已准备就绪。")
    print("========================================================")
    print("\\n👉 本地一键启动指南：")
    print("  1. 请将您的肖像照重命名为 '微信图片_20260512214903_17735_3.png'")
    print("     并放入刚刚自动生成的 './public/' 文件夹中。")
    print("  2. 在当前目录下打开您的终端（Terminal / CMD / PowerShell）。")
    print("  3. 依次运行以下命令启动您的作品集：")
    print("     ------------------------------------------------")
    print("     pnpm install  # 安装 Next.js 与 Lucide 图标库")
    print("     pnpm dev      # 启动开发服务器")
    print("     ------------------------------------------------")
    print("  4. 启动完成后，在浏览器中打开: http://localhost:3000")
    print("\\n🎁 您文件夹下的 'lay-ai-portfolio.zip' 已经打包好了所有源码，可以直接用于分享或部署！")
    print("========================================================\\n")

if __name__ == "__main__":
    create_project()
    zip_project()
    print_instructions()