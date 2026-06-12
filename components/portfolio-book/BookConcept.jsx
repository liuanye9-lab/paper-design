"use client";

import { useRef, useEffect, useState } from "react";

const concepts = [
  {
    from: "Web Section",
    to: "Paper Spread",
    cnFrom: "网页滚动区块",
    cnTo: "纸张跨页",
    icon: (
      <svg viewBox="0 0 40 40" fill="none" className="w-10 h-10">
        <rect x="4" y="4" width="14" height="32" rx="2" stroke="#8E929A" strokeWidth="1.2" />
        <rect x="22" y="4" width="14" height="32" rx="2" stroke="#8E929A" strokeWidth="1.2" />
        <line x1="18" y1="20" x2="22" y2="20" stroke="#9CB7D8" strokeWidth="1.5" />
      </svg>
    ),
  },
  {
    from: "Project Card",
    to: "Case Chapter",
    cnFrom: "项目卡片",
    cnTo: "案例章节",
    icon: (
      <svg viewBox="0 0 40 40" fill="none" className="w-10 h-10">
        <rect x="4" y="4" width="32" height="32" rx="4" stroke="#8E929A" strokeWidth="1.2" />
        <line x1="4" y1="14" x2="36" y2="14" stroke="#8E929A" strokeWidth="1" />
        <rect x="8" y="18" width="10" height="8" rx="1" fill="rgba(156,183,216,0.2)" stroke="#9CB7D8" strokeWidth="0.8" />
        <line x1="22" y1="20" x2="32" y2="20" stroke="#8E929A" strokeWidth="0.8" />
        <line x1="22" y1="24" x2="28" y2="24" stroke="#8E929A" strokeWidth="0.8" />
      </svg>
    ),
  },
  {
    from: "Interaction",
    to: "Editorial Sequence",
    cnFrom: "交互行为",
    cnTo: "编辑序列",
    icon: (
      <svg viewBox="0 0 40 40" fill="none" className="w-10 h-10">
        <circle cx="12" cy="20" r="5" stroke="#8E929A" strokeWidth="1.2" />
        <line x1="17" y1="20" x2="23" y2="20" stroke="#9CB7D8" strokeWidth="1.5" />
        <circle cx="28" cy="20" r="5" stroke="#8E929A" strokeWidth="1.2" />
        <path d="M17 18 L15 20 L17 22" stroke="#9CB7D8" strokeWidth="1" fill="none" />
        <path d="M23 18 L25 20 L23 22" stroke="#9CB7D8" strokeWidth="1" fill="none" />
      </svg>
    ),
  },
];

export default function BookConcept() {
  const ref = useRef(null);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const obs = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setVisible(true);
          obs.disconnect();
        }
      },
      { threshold: 0.2 }
    );
    obs.observe(el);
    return () => obs.disconnect();
  }, []);

  return (
    <section ref={ref} className="py-24 md:py-32 px-6 md:px-12" style={{ background: "#FFFFFF" }}>
      <div
        className={`max-w-5xl mx-auto transition-all duration-700 ease-out ${
          visible ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        {/* Concept statement */}
        <div className="text-center mb-16 md:mb-20">
          <p className="text-sm md:text-base font-medium mb-3" style={{ color: "#111111" }}>
            This is not a website screenshot collection.
          </p>
          <p className="text-lg md:text-xl font-medium mb-6" style={{ color: "#1A1C20" }}>
            It is a paper-based interface system.
          </p>
          <div className="w-12 h-[1px] mx-auto mb-6" style={{ background: "rgba(17,17,17,0.12)" }} />
          <p className="text-sm leading-relaxed max-w-2xl mx-auto" style={{ color: "#8E929A" }}>
            它不是把网页截图贴进册子，
            <br />
            而是把网页滚动体验重新翻译成纸张翻页节奏。
          </p>
        </div>

        {/* Concept cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {concepts.map((c, i) => (
            <div
              key={i}
              className="group p-6 rounded-lg transition-all duration-400 hover:shadow-md hover:-translate-y-0.5"
            style={{
              background: "#F7F5EF",
              border: "1px solid rgba(17,17,17,0.08)",
            }}
            >
              <div className="mb-5">{c.icon}</div>
              <div className="flex items-center gap-2 mb-2">
                <span className="text-xs font-medium" style={{ color: "#8E929A" }}>
                  {c.from}
                </span>
                <svg viewBox="0 0 16 8" className="w-4 h-2 flex-shrink-0">
                  <line x1="0" y1="4" x2="12" y2="4" stroke="#9CB7D8" strokeWidth="1.5" />
                  <path d="M10 1.5 L13 4 L10 6.5" stroke="#9CB7D8" strokeWidth="1.2" fill="none" />
                </svg>
                <span className="text-xs font-medium" style={{ color: "#111111" }}>
                  {c.to}
                </span>
              </div>
              <p className="text-xs" style={{ color: "#AEB4BD" }}>
                {c.cnFrom} → {c.cnTo}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
