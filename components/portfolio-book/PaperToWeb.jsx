"use client";

import { useRef, useEffect, useState } from "react";
import { mappingPairs } from "@/data/portfolioBookData";

export default function PaperToWeb() {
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
      { threshold: 0.15 }
    );
    obs.observe(el);
    return () => obs.disconnect();
  }, []);

  return (
    <section
      ref={ref}
      className="py-20 md:py-28 px-6 md:px-12"
      style={{ background: "#F7F5EF" }}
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
            Translation Logic
          </p>
          <h2
            className="text-3xl md:text-4xl font-semibold tracking-tight mb-3"
            style={{ color: "#111111" }}
          >
            Paper to Web
          </h2>
          <p className="text-sm" style={{ color: "#AEB4BD" }}>
            纸介系统到网页系统的转译逻辑
          </p>
        </div>

        {/* Mapping rows */}
        <div className="space-y-3">
          {mappingPairs.map((pair, i) => (
            <div
              key={i}
              className="grid grid-cols-1 md:grid-cols-[1fr_auto_1fr] gap-3 md:gap-0 items-center p-4 rounded-lg"
              style={{
                background: "#FFFFFF",
                border: "1px solid rgba(17,17,17,0.06)",
              }}
            >
              {/* Paper side */}
              <div className="text-center md:text-right md:pr-8">
                <p className="text-sm font-medium" style={{ color: "#1A1C20" }}>
                  {pair.paper}
                </p>
                <p className="text-xs" style={{ color: "#8E929A" }}>
                  {pair.cnPaper}
                </p>
              </div>

              {/* Arrow */}
              <div className="flex items-center justify-center">
                <div className="hidden md:flex items-center gap-2">
                  <div className="w-8 h-[1px]" style={{ background: "rgba(17,17,17,0.12)" }} />
                  <svg viewBox="0 0 20 10" className="w-5 h-2.5 flex-shrink-0">
                    <line x1="0" y1="5" x2="14" y2="5" stroke="#9CB7D8" strokeWidth="1.5" />
                    <path d="M12 1 L17 5 L12 9" stroke="#9CB7D8" strokeWidth="1.2" fill="none" />
                  </svg>
                  <div className="w-8 h-[1px]" style={{ background: "rgba(17,17,17,0.12)" }} />
                </div>
                <div className="md:hidden flex justify-center">
                  <svg viewBox="0 0 10 20" className="w-2.5 h-5">
                    <line x1="5" y1="0" x2="5" y2="14" stroke="#9CB7D8" strokeWidth="1.5" />
                    <path d="M1 12 L5 17 L9 12" stroke="#9CB7D8" strokeWidth="1.2" fill="none" />
                  </svg>
                </div>
              </div>

              {/* Web side */}
              <div className="text-center md:text-left md:pl-8">
                <p className="text-sm font-medium" style={{ color: "#111111" }}>
                  {pair.web}
                </p>
                <p className="text-xs" style={{ color: "#8E929A" }}>
                  {pair.cnWeb}
                </p>
              </div>
            </div>
          ))}
        </div>

        {/* Statement */}
        <div className="mt-12 text-center">
          <div className="max-w-2xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-8">
            <div>
              {[
                "A spread becomes a section.",
                "A page number becomes navigation.",
                "A caption becomes interaction.",
                "A static diagram becomes an explorable system.",
              ].map((t, i) => (
                <p key={i} className="text-sm leading-loose" style={{ color: "#1A1C20" }}>
                  {t}
                </p>
              ))}
            </div>
            <div>
              {[
                "跨页变成 section。",
                "页码变成导航。",
                "图注变成交互。",
                "静态图变成可探索系统。",
              ].map((t, i) => (
                <p key={i} className="text-sm leading-loose" style={{ color: "#8E929A" }}>
                  {t}
                </p>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
