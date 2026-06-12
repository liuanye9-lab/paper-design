"use client";

import { useRef, useEffect, useState } from "react";
import { designSystem } from "@/data/portfolioBookData";

export default function DesignSystemPanel() {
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
      { threshold: 0.1 }
    );
    obs.observe(el);
    return () => obs.disconnect();
  }, []);

  return (
    <section
      ref={ref}
      className="py-20 md:py-28 px-6 md:px-12"
      style={{ background: "#FFFFFF" }}
    >
      <div
        className={`max-w-5xl mx-auto transition-all duration-700 ease-out ${
          visible ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        <div className="text-center mb-14">
          <p
            className="text-xs tracking-[0.25em] uppercase mb-3"
            style={{ color: "#8E929A" }}
          >
            Design Language
          </p>
          <h2
            className="text-3xl md:text-4xl font-semibold tracking-tight mb-3"
            style={{ color: "#111111" }}
          >
            Design System
          </h2>
          <p className="text-sm" style={{ color: "#AEB4BD" }}>
            色彩、字体、网格与组件的统一规范
          </p>
        </div>

        <div className="space-y-10">
          {/* Color Palette */}
          <div>
            <h3 className="text-sm font-medium mb-4" style={{ color: "#111111" }}>
              Color Palette
            </h3>
            <div className="grid grid-cols-4 sm:grid-cols-8 gap-3">
              {designSystem.colors.map((c) => (
                <div key={c.name} className="text-center">
                  <div
                    className="w-full aspect-square rounded-lg mb-2 transition-transform duration-300 hover:scale-105"
                    style={{
                      background: c.value,
                      border: c.value === "#FFFFFF" ? "1px solid rgba(17,17,17,0.1)" : "none",
                      boxShadow: "0 1px 4px rgba(0,0,0,0.06)",
                    }}
                  />
                  <p className="text-[10px] font-medium" style={{ color: "#111111" }}>
                    {c.name}
                  </p>
                  <p className="text-[9px] font-mono" style={{ color: "#AEB4BD" }}>
                    {c.value}
                  </p>
                  <p className="text-[9px]" style={{ color: "#8E929A" }}>
                    {c.desc}
                  </p>
                </div>
              ))}
            </div>
          </div>

          {/* Typography Scale */}
          <div>
            <h3 className="text-sm font-medium mb-4" style={{ color: "#111111" }}>
              Typography Scale
            </h3>
            <div className="space-y-3">
              {designSystem.typography.map((t) => (
                <div
                  key={t.level}
                  className="flex items-baseline gap-4 p-3 rounded-md"
                  style={{
                    background: "rgba(247,245,239,0.5)",
                    border: "1px solid rgba(17,17,17,0.04)",
                  }}
                >
                  <span
                    className="text-[10px] font-medium w-14 flex-shrink-0"
                    style={{ color: "#AEB4BD" }}
                  >
                    {t.level}
                  </span>
                  <span
                    className="text-[10px] w-12 flex-shrink-0 font-mono"
                    style={{ color: "#8E929A" }}
                  >
                    {t.size}
                  </span>
                  <span
                    className="text-[10px] w-8 flex-shrink-0"
                    style={{ color: "#8E929A" }}
                  >
                    {t.weight}
                  </span>
                  <span
                    style={{
                      fontSize: t.size,
                      fontWeight: t.weight,
                      color: "#111111",
                      lineHeight: 1.3,
                    }}
                  >
                    {t.sample}
                  </span>
                </div>
              ))}
            </div>
          </div>

          {/* Grid System */}
          <div>
            <h3 className="text-sm font-medium mb-4" style={{ color: "#111111" }}>
              Grid System — 12 Columns
            </h3>
            <div
              className="p-4 rounded-lg"
              style={{
                background: "#F7F5EF",
                border: "1px solid rgba(17,17,17,0.06)",
              }}
            >
              <div className="grid grid-cols-12 gap-2 mb-3">
                {[...Array(12)].map((_, i) => (
                  <div
                    key={i}
                    className="h-12 rounded-sm flex items-center justify-center"
                    style={{
                      background: "rgba(156,183,216,0.12)",
                      border: "1px solid rgba(156,183,216,0.2)",
                    }}
                  >
                    <span className="text-[9px] font-mono" style={{ color: "#8E929A" }}>
                      {i + 1}
                    </span>
                  </div>
                ))}
              </div>
              <div className="grid grid-cols-12 gap-2">
                {[
                  { span: 4, label: "4col" },
                  { span: 8, label: "8col" },
                  { span: 6, label: "6col" },
                  { span: 6, label: "6col" },
                  { span: 3, label: "3col" },
                  { span: 9, label: "9col" },
                ].map((item, i) => (
                  <div
                    key={i}
                    className="h-6 rounded-sm flex items-center justify-center"
                    style={{
                      gridColumn: `span ${item.span}`,
                      background: "rgba(17,17,17,0.04)",
                      border: "1px solid rgba(17,17,17,0.06)",
                    }}
                  >
                    <span className="text-[8px] font-mono" style={{ color: "#AEB4BD" }}>
                      {item.label}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Components */}
          <div>
            <h3 className="text-sm font-medium mb-4" style={{ color: "#111111" }}>
              Components
            </h3>
            <div className="flex flex-wrap gap-3">
              {/* Button */}
              <div
                className="px-5 py-2.5 rounded-full text-xs font-medium"
                style={{ background: "#111111", color: "#FFFFFF" }}
              >
                Button Primary
              </div>
              <div
                className="px-5 py-2.5 rounded-full text-xs font-medium"
                style={{
                  background: "rgba(255,255,255,0.68)",
                  color: "#111111",
                  border: "1px solid rgba(17,17,17,0.12)",
                  backdropFilter: "blur(8px)",
                }}
              >
                Button Ghost
              </div>
              {/* Tags */}
              <span
                className="px-3 py-1.5 rounded-full text-[11px] font-medium"
                style={{
                  background: "rgba(156,183,216,0.12)",
                  color: "#1A1C20",
                  border: "1px solid rgba(156,183,216,0.2)",
                }}
              >
                Module Tag
              </span>
              <span
                className="px-3 py-1.5 rounded-full text-[11px] font-medium"
                style={{
                  background: "rgba(174,180,189,0.12)",
                  color: "#8E929A",
                  border: "1px solid rgba(174,180,189,0.2)",
                }}
              >
                Caption Tag
              </span>
              {/* Progress */}
              <div className="flex items-center gap-2">
                <div
                  className="w-24 h-1.5 rounded-full overflow-hidden"
                  style={{ background: "rgba(17,17,17,0.06)" }}
                >
                  <div
                    className="h-full rounded-full"
                    style={{ width: "70%", background: "#9CB7D8" }}
                  />
                </div>
                <span className="text-[10px]" style={{ color: "#AEB4BD" }}>
                  70%
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
