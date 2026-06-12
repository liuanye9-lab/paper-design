"use client";

import { useState, useEffect } from "react";

export default function BookHero() {
  const [visible, setVisible] = useState(false);
  useEffect(() => {
    const t = setTimeout(() => setVisible(true), 80);
    return () => clearTimeout(t);
  }, []);

  return (
    <section className="relative min-h-screen flex items-center justify-center overflow-hidden">
      {/* Background grid */}
      <div
        className="absolute inset-0 opacity-[0.04]"
        style={{
          backgroundImage:
            "linear-gradient(rgba(17,17,17,1) 1px, transparent 1px), linear-gradient(90deg, rgba(17,17,17,1) 1px, transparent 1px)",
          backgroundSize: "60px 60px",
        }}
      />
      {/* Radial gradient overlay */}
      <div
        className="absolute inset-0"
        style={{
          background:
            "radial-gradient(ellipse at 30% 40%, rgba(156,183,216,0.08) 0%, transparent 60%), radial-gradient(ellipse at 70% 60%, rgba(174,180,189,0.06) 0%, transparent 50%)",
        }}
      />

      <div
        className={`relative z-10 max-w-6xl mx-auto px-6 md:px-12 flex flex-col lg:flex-row items-center gap-12 lg:gap-20 transition-all duration-700 ease-out ${
          visible ? "opacity-100 translate-y-0" : "opacity-0 translate-y-6"
        }`}
      >
        {/* Left: Text */}
        <div className="flex-1 text-center lg:text-left">
          <p className="text-xs tracking-[0.3em] uppercase mb-6" style={{ color: "#8E929A" }}>
            Portfolio System 2026
          </p>
          <h1
            className="text-[3.5rem] md:text-7xl lg:text-[7rem] font-semibold tracking-[-0.02em] leading-[0.95] mb-2"
            style={{ color: "#111111" }}
          >
            Interface
            <br />
            on Paper
          </h1>
          <p className="text-2xl md:text-3xl lg:text-4xl font-normal mb-6" style={{ color: "#1A1C20" }}>
            纸上界面
          </p>
          <p className="text-base md:text-lg leading-relaxed max-w-lg mx-auto lg:mx-0 mb-10" style={{ color: "#8E929A" }}>
            从空间设计到 AI Agent 产品界面的跨媒介作品集
          </p>
          <div className="flex flex-wrap gap-3 justify-center lg:justify-start">
            <a
              href="#spread-preview"
              className="px-6 py-3 text-sm font-medium rounded-full transition-all duration-300 hover:scale-[1.02] hover:shadow-lg"
              style={{ background: "#111111", color: "#FFFFFF" }}
            >
              View Paper System
            </a>
            <a
              href="#project-chapters"
              className="px-6 py-3 text-sm font-medium rounded-full transition-all duration-300 hover:scale-[1.02]"
              style={{
                background: "rgba(255,255,255,0.68)",
                color: "#111111",
                backdropFilter: "blur(12px)",
                border: "1px solid rgba(17,17,17,0.12)",
              }}
            >
              View Chapters
            </a>
            <a
              href="/"
              className="px-6 py-3 text-sm font-medium rounded-full transition-all duration-300 hover:scale-[1.02]"
              style={{ color: "#8E929A", border: "1px solid rgba(17,17,17,0.12)" }}
            >
              Back to Works
            </a>
          </div>
        </div>

        {/* Right: Abstract paper/web mockup */}
        <div className="flex-1 flex justify-center">
          <div className="relative w-64 md:w-80 group/papers">
            {/* Back page */}
            <div
              className="absolute top-6 left-6 w-full h-80 md:h-96 rounded-sm transition-all duration-500 group-hover/papers:top-7 group-hover/papers:left-7"
              style={{
                background: "#E8E6E0",
                border: "1px solid rgba(17,17,17,0.08)",
                transform: "rotate(3deg)",
              }}
            />
            {/* Middle page */}
            <div
              className="absolute top-3 left-3 w-full h-80 md:h-96 rounded-sm transition-all duration-500 group-hover/papers:top-3.5 group-hover/papers:left-3.5"
              style={{
                background: "#F2F0EA",
                border: "1px solid rgba(17,17,17,0.06)",
                transform: "rotate(-1deg)",
              }}
            />
            {/* Front page */}
            <div
              className="relative w-full h-80 md:h-96 rounded-sm p-6 flex flex-col justify-between transition-all duration-500 group-hover/papers:shadow-2xl"
              style={{
                background: "#F7F5EF",
                border: "1px solid rgba(17,17,17,0.12)",
                boxShadow: "0 8px 40px rgba(0,0,0,0.06)",
              }}
            >
              {/* Glass overlay accent */}
              <div className="absolute top-4 right-4 w-20 h-20 rounded-full opacity-[0.06]"
                style={{ background: "radial-gradient(circle, rgba(156,183,216,0.8) 0%, transparent 70%)" }} />
              {/* Paper content preview */}
              <div>
                <div className="w-8 h-[2px] mb-4" style={{ background: "#111111" }} />
                <div className="space-y-2 mb-6">
                  <div className="h-2.5 w-3/4 rounded-sm" style={{ background: "rgba(17,17,17,0.12)" }} />
                  <div className="h-2.5 w-1/2 rounded-sm" style={{ background: "rgba(17,17,17,0.08)" }} />
                  <div className="h-2.5 w-2/3 rounded-sm" style={{ background: "rgba(17,17,17,0.08)" }} />
                </div>
                <div
                  className="w-full h-32 rounded-sm mb-4"
                  style={{
                    background: "linear-gradient(135deg, rgba(156,183,216,0.15), rgba(174,180,189,0.1))",
                    border: "1px solid rgba(17,17,17,0.06)",
                  }}
                />
                <div className="space-y-1.5">
                  <div className="h-1.5 w-full rounded-sm" style={{ background: "rgba(17,17,17,0.06)" }} />
                  <div className="h-1.5 w-4/5 rounded-sm" style={{ background: "rgba(17,17,17,0.06)" }} />
                  <div className="h-1.5 w-3/5 rounded-sm" style={{ background: "rgba(17,17,17,0.04)" }} />
                </div>
              </div>
              <div className="flex justify-between items-end">
                <span className="text-[10px] tracking-widest" style={{ color: "#8E929A" }}>
                  P.01
                </span>
                <span className="text-[10px] tracking-widest" style={{ color: "#8E929A" }}>
                  INTERFACE ON PAPER
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Scroll indicator */}
      <div className="absolute bottom-8 left-1/2 -translate-x-1/2 flex flex-col items-center gap-2 scroll-indicator">
        <span className="text-[10px] tracking-widest uppercase" style={{ color: "#AEB4BD" }}>
          Scroll
        </span>
        <div className="w-[1px] h-8 animate-pulse" style={{ background: "rgba(17,17,17,0.12)" }} />
      </div>
    </section>
  );
}
