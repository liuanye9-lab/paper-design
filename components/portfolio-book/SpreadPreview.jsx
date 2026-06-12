"use client";

import { paperPages } from "@/data/portfolioBookData";

function PageLayoutPreview({ type }) {
  switch (type) {
    case "cover":
      return (
        <div className="flex flex-col items-center justify-center h-full">
          <div className="w-10 h-[2px] mb-3" style={{ background: "#111111" }} />
          <div className="h-3 w-24 rounded-sm mb-2" style={{ background: "rgba(17,17,17,0.12)" }} />
          <div className="h-2 w-16 rounded-sm" style={{ background: "rgba(17,17,17,0.06)" }} />
        </div>
      );
    case "minimal":
      return (
        <div className="flex flex-col items-end justify-end h-full p-4">
          <div className="h-2 w-20 rounded-sm mb-1" style={{ background: "rgba(17,17,17,0.1)" }} />
          <div className="h-1.5 w-12 rounded-sm" style={{ background: "rgba(17,17,17,0.06)" }} />
        </div>
      );
    case "index":
      return (
        <div className="p-3 space-y-2">
          {[...Array(6)].map((_, i) => (
            <div key={i} className="flex items-center gap-2">
              <div className="h-1.5 w-4 rounded-sm flex-shrink-0" style={{ background: "rgba(17,17,17,0.08)" }} />
              <div className="h-1.5 flex-1 rounded-sm" style={{ background: `rgba(17,17,17,${0.04 + i * 0.01})` }} />
            </div>
          ))}
        </div>
      );
    case "profile":
      return (
        <div className="p-3 flex flex-col items-center justify-center h-full">
          <div className="w-12 h-12 rounded-full mb-3" style={{ background: "rgba(156,183,216,0.15)", border: "1px solid rgba(17,17,17,0.06)" }} />
          <div className="h-2 w-20 rounded-sm mb-1.5" style={{ background: "rgba(17,17,17,0.1)" }} />
          <div className="h-1.5 w-14 rounded-sm" style={{ background: "rgba(17,17,17,0.06)" }} />
        </div>
      );
    case "process":
      return (
        <div className="p-3 space-y-3">
          {[...Array(4)].map((_, i) => (
            <div key={i} className="flex items-center gap-2">
              <div className="h-5 w-5 rounded-sm flex-shrink-0" style={{ background: "rgba(156,183,216,0.12)", border: "1px solid rgba(17,17,17,0.06)" }} />
              <div className="flex-1 space-y-1">
                <div className="h-1.5 w-3/4 rounded-sm" style={{ background: "rgba(17,17,17,0.08)" }} />
                <div className="h-1 w-full rounded-sm" style={{ background: "rgba(17,17,17,0.2)" }} />
              </div>
            </div>
          ))}
        </div>
      );
    case "project":
      return (
        <div className="p-3 space-y-2">
          <div className="w-full h-16 rounded-sm" style={{ background: "linear-gradient(135deg, rgba(156,183,216,0.12), rgba(174,180,189,0.08))", border: "1px solid rgba(17,17,17,0.06)" }} />
          <div className="h-2 w-3/4 rounded-sm" style={{ background: "rgba(17,17,17,0.1)" }} />
          <div className="h-1.5 w-full rounded-sm" style={{ background: "rgba(17,17,17,0.05)" }} />
          <div className="h-1.5 w-4/5 rounded-sm" style={{ background: "rgba(17,17,17,0.05)" }} />
        </div>
      );
    case "system":
      return (
        <div className="p-3 grid grid-cols-4 gap-1.5">
          {[...Array(8)].map((_, i) => (
            <div key={i} className="h-5 rounded-sm" style={{ background: `rgba(17,17,17,${0.04 + i * 0.015})` }} />
          ))}
        </div>
      );
    case "translation":
      return (
        <div className="p-3 flex items-center justify-center h-full">
          <div className="flex items-center gap-2">
            <div className="h-8 w-8 rounded-sm" style={{ background: "rgba(17,17,17,0.06)" }} />
            <svg viewBox="0 0 16 8" className="w-4 h-2">
              <line x1="0" y1="4" x2="12" y2="4" stroke="#9CB7D8" strokeWidth="1.5" />
              <path d="M10 1.5 L13 4 L10 6.5" stroke="#9CB7D8" strokeWidth="1.2" fill="none" />
            </svg>
            <div className="h-8 w-8 rounded-sm" style={{ background: "rgba(156,183,216,0.12)" }} />
          </div>
        </div>
      );
    case "about":
      return (
        <div className="p-3 flex flex-col items-center justify-center h-full">
          <div className="w-10 h-10 rounded-full mb-2" style={{ background: "rgba(17,17,17,0.06)" }} />
          <div className="h-1.5 w-16 rounded-sm mb-1" style={{ background: "rgba(17,17,17,0.08)" }} />
          <div className="h-1 w-20 rounded-sm" style={{ background: "rgba(17,17,17,0.05)" }} />
        </div>
      );
    case "back-cover":
      return (
        <div className="flex flex-col items-center justify-center h-full">
          <div className="h-2 w-16 rounded-sm mb-2" style={{ background: "rgba(17,17,17,0.08)" }} />
          <div className="w-6 h-[1.5px]" style={{ background: "rgba(17,17,17,0.12)" }} />
        </div>
      );
    default:
      return null;
  }
}

export default function SpreadPreview() {
  return (
    <section
      id="spread-preview"
      className="py-20 md:py-28 px-6 md:px-12"
      style={{ background: "#F7F5EF" }}
    >
      <div className="max-w-6xl mx-auto">
        <div className="text-center mb-12">
          <p
            className="text-xs tracking-[0.25em] uppercase mb-3"
            style={{ color: "#8E929A" }}
          >
            Paper System
          </p>
          <h2
            className="text-3xl md:text-4xl font-semibold tracking-tight mb-4"
            style={{ color: "#111111" }}
          >
            44 Pages, 13 Sections
          </h2>
          <p className="text-sm" style={{ color: "#AEB4BD" }}>
            横向滚动浏览纸介作品集的完整版式系统
          </p>
        </div>

        {/* Horizontal scroll container */}
        <div className="overflow-x-auto pb-6 -mx-6 px-6 scrollbar-hide print:overflow-visible print:mx-0 print:px-0">
          <div className="flex gap-5 print:flex-wrap print:justify-center print:gap-8" style={{ minWidth: "max-content" }}>
            {paperPages.map((p, i) => (
              <div
                key={p.page}
                className="group flex-shrink-0 print:mb-8"
                style={{ width: "180px" }}
              >
                {/* A4 ratio card */}
                <div
                  className="relative rounded-sm overflow-hidden transition-all duration-300 hover:shadow-xl hover:-translate-y-1 print:shadow-none print:translate-y-0"
                  style={{
                    aspectRatio: "210/297",
                    background: "#FFFFFF",
                    border: "1px solid rgba(17,17,17,0.1)",
                    boxShadow: "0 2px 12px rgba(0,0,0,0.04)",
                  }}
                >
                  <PageLayoutPreview type={p.type} />

                  {/* Page number */}
                  <div
                    className="absolute bottom-2 left-2 text-[9px] font-medium tracking-wider"
                    style={{ color: "#AEB4BD" }}
                  >
                    {p.page}
                  </div>
                </div>

                {/* Label */}
                <div className="mt-3">
                  <p
                    className="text-xs font-medium mb-0.5"
                    style={{ color: "#111111" }}
                  >
                    {p.title}
                  </p>
                  <p className="text-[11px]" style={{ color: "#8E929A" }}>
                    {p.cnTitle}
                  </p>
                </div>
              </div>
            ))}
          </div>
        </div>

        <p
          className="text-center text-[11px] mt-6"
          style={{ color: "#AEB4BD" }}
        >
          ← 横向滚动浏览 / Scroll horizontally →
        </p>
      </div>

      <style>{`
        .scrollbar-hide::-webkit-scrollbar { display: none; }
        .scrollbar-hide { -ms-overflow-style: none; scrollbar-width: none; }
      `}</style>
    </section>
  );
}
