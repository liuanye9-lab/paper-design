"use client";

import { useRef, useEffect, useState } from "react";
import Image from "next/image";

function HeroSystemLayout({ chapter, imgError, onImgError }) {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 lg:gap-12 items-center">
      <div>
        <div className="mb-6">
          <span
            className="text-xs tracking-[0.2em] font-medium"
            style={{ color: "#AEB4BD" }}
          >
            CHAPTER {chapter.number}
          </span>
          <h3
            className="text-3xl md:text-4xl font-semibold tracking-tight mt-2 mb-2"
            style={{ color: "#111111" }}
          >
            {chapter.title}
          </h3>
          <p className="text-lg" style={{ color: "#1A1C20" }}>
            {chapter.cnTitle}
          </p>
        </div>
        <p className="text-sm leading-relaxed mb-4" style={{ color: "#8E929A" }}>
          {chapter.cnSummary}
        </p>
        <p className="text-[11px]" style={{ color: "#AEB4BD" }}>
          {chapter.pages}
        </p>
      </div>
      <div
        className="relative aspect-[4/3] rounded-lg overflow-hidden"
        style={{
          background: "linear-gradient(135deg, #F7F5EF, #E8E6E0)",
          border: "1px solid rgba(17,17,17,0.08)",
        }}
      >
        {!imgError ? (
          <Image
            src={chapter.image}
            alt={chapter.title}
            fill
            className="object-cover transition-transform duration-500 hover:scale-[1.03]"
            onError={onImgError}
          />
        ) : (
          <div className="absolute inset-0 flex flex-col items-center justify-center">
            <svg viewBox="0 0 48 48" className="w-12 h-12 mb-3 opacity-20">
              <rect x="6" y="6" width="36" height="36" rx="4" stroke="#111" strokeWidth="1.5" fill="none" />
              <circle cx="18" cy="18" r="4" stroke="#111" strokeWidth="1" fill="none" />
              <path d="M6 36 L18 24 L28 34 L34 28 L42 36" stroke="#111" strokeWidth="1.2" fill="none" />
            </svg>
            <span className="text-xs" style={{ color: "#AEB4BD" }}>
              Visual system placeholder
            </span>
          </div>
        )}
      </div>
    </div>
  );
}

function PipelineLayout({ chapter, imgError, onImgError }) {
  return (
    <div>
      <div className="mb-8">
        <span
          className="text-xs tracking-[0.2em] font-medium"
          style={{ color: "#AEB4BD" }}
        >
          CHAPTER {chapter.number}
        </span>
        <h3
          className="text-3xl md:text-4xl font-semibold tracking-tight mt-2 mb-2"
          style={{ color: "#111111" }}
        >
          {chapter.title}
        </h3>
        <p className="text-lg" style={{ color: "#1A1C20" }}>
          {chapter.cnTitle}
        </p>
      </div>

      {/* Pipeline flow */}
      <div className="flex flex-wrap items-center gap-2 mb-8">
        {chapter.modules.map((mod, i) => (
          <div key={mod} className="flex items-center gap-2">
            <span
              className="px-3 py-1.5 rounded-full text-xs font-medium"
              style={{
                background:
                  i === chapter.modules.length - 1
                    ? "#111111"
                    : "rgba(255,255,255,0.68)",
                color:
                  i === chapter.modules.length - 1
                    ? "#FFFFFF"
                    : "#1A1C20",
                border: "1px solid rgba(17,17,17,0.12)",
                backdropFilter: "blur(8px)",
              }}
            >
              {mod}
            </span>
            {i < chapter.modules.length - 1 && (
              <svg viewBox="0 0 16 8" className="w-3 h-1.5 flex-shrink-0">
                <line x1="0" y1="4" x2="12" y2="4" stroke="#AEB4BD" strokeWidth="1" />
                <path d="M10 1.5 L13 4 L10 6.5" stroke="#AEB4BD" strokeWidth="0.8" fill="none" />
              </svg>
            )}
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div
          className="relative aspect-video rounded-lg overflow-hidden"
          style={{
            background: "linear-gradient(135deg, #F7F5EF, #E8E6E0)",
            border: "1px solid rgba(17,17,17,0.08)",
          }}
        >
          {!imgError ? (
            <Image
              src={chapter.image}
              alt={chapter.title}
              fill
              className="object-cover transition-transform duration-500 hover:scale-[1.03]"
              onError={onImgError}
            />
          ) : (
            <div className="absolute inset-0 flex items-center justify-center">
              <span className="text-xs" style={{ color: "#AEB4BD" }}>
                Visual placeholder
              </span>
            </div>
          )}
        </div>
        <div className="flex flex-col justify-center">
          <p className="text-sm leading-relaxed mb-4" style={{ color: "#8E929A" }}>
            {chapter.cnSummary}
          </p>
          <p className="text-[11px]" style={{ color: "#AEB4BD" }}>
            {chapter.pages}
          </p>
        </div>
      </div>
    </div>
  );
}

function GalleryLayout({ chapter, imgError, onImgError }) {
  return (
    <div>
      <div className="mb-8">
        <span
          className="text-xs tracking-[0.2em] font-medium"
          style={{ color: "#AEB4BD" }}
        >
          CHAPTER {chapter.number}
        </span>
        <h3
          className="text-3xl md:text-4xl font-semibold tracking-tight mt-2 mb-2"
          style={{ color: "#111111" }}
        >
          {chapter.title}
        </h3>
        <p className="text-lg" style={{ color: "#1A1C20" }}>
          {chapter.cnTitle}
        </p>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3 mb-6">
        {chapter.modules.map((mod, i) => (
          <div
            key={mod}
            className="p-3 rounded-md text-center transition-all duration-300 hover:-translate-y-0.5"
            style={{
              background: "rgba(255,255,255,0.68)",
              border: "1px solid rgba(17,17,17,0.08)",
              backdropFilter: "blur(8px)",
            }}
          >
            <div
              className="w-full aspect-square rounded-sm mb-2 flex items-center justify-center"
              style={{
                background:
                  i === chapter.modules.length - 1
                    ? "linear-gradient(135deg, rgba(156,183,216,0.2), rgba(17,17,17,0.06))"
                    : "rgba(17,17,17,0.03)",
              }}
            >
              {i === chapter.modules.length - 1 ? (
                <svg viewBox="0 0 24 24" className="w-6 h-6 opacity-40">
                  <path d="M12 2L15 8L22 9L17 14L18 21L12 18L6 21L7 14L2 9L9 8Z" stroke="#111" strokeWidth="1" fill="none" />
                </svg>
              ) : (
                <div
                  className="w-6 h-6 rounded-sm"
                  style={{ background: `rgba(17,17,17,${0.04 + i * 0.02})` }}
                />
              )}
            </div>
            <span className="text-[11px] font-medium" style={{ color: "#1A1C20" }}>
              {mod}
            </span>
          </div>
        ))}
      </div>

      <p className="text-sm leading-relaxed mb-2" style={{ color: "#8E929A" }}>
        {chapter.cnSummary}
      </p>
      <p className="text-[11px]" style={{ color: "#AEB4BD" }}>
        {chapter.pages}
      </p>
    </div>
  );
}

function MatrixLayout({ chapter, imgError, onImgError }) {
  return (
    <div>
      <div className="mb-8">
        <span
          className="text-xs tracking-[0.2em] font-medium"
          style={{ color: "#AEB4BD" }}
        >
          CHAPTER {chapter.number}
        </span>
        <h3
          className="text-3xl md:text-4xl font-semibold tracking-tight mt-2 mb-2"
          style={{ color: "#111111" }}
        >
          {chapter.title}
        </h3>
        <p className="text-lg" style={{ color: "#1A1C20" }}>
          {chapter.cnTitle}
        </p>
      </div>

      <div className="grid grid-cols-2 gap-4 mb-6">
        {chapter.modules.map((mod, i) => (
          <div
            key={mod}
            className="group/card p-5 rounded-lg transition-all duration-300 hover:shadow-md"
            style={{
              background: "#FFFFFF",
              border: "1px solid rgba(17,17,17,0.08)",
            }}
          >
            <div
              className="w-full aspect-[3/2] rounded-sm mb-3"
              style={{
                background: `linear-gradient(${135 + i * 30}deg, rgba(156,183,216,0.1), rgba(174,180,189,0.06))`,
              }}
            />
            <h4 className="text-sm font-medium mb-1" style={{ color: "#111111" }}>
              {mod}
            </h4>
            <p className="text-xs" style={{ color: "#AEB4BD" }}>
              Experiment #{String(i + 1).padStart(2, "0")}
            </p>
          </div>
        ))}
      </div>

      <p className="text-sm leading-relaxed mb-2" style={{ color: "#8E929A" }}>
        {chapter.cnSummary}
      </p>
      <p className="text-[11px]" style={{ color: "#AEB4BD" }}>
        {chapter.pages}
      </p>
    </div>
  );
}

function ProblemSolution({ chapter }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-8">
      <div
        className="p-5 rounded-lg"
        style={{
          background: "rgba(17,17,17,0.02)",
          border: "1px solid rgba(17,17,17,0.06)",
        }}
      >
        <p className="text-[11px] font-medium tracking-widest uppercase mb-2" style={{ color: "#AEB4BD" }}>
          Problem
        </p>
        <p className="text-sm leading-relaxed" style={{ color: "#1A1C20" }}>
          {chapter.problem}
        </p>
      </div>
      <div
        className="p-5 rounded-lg"
        style={{
          background: "rgba(156,183,216,0.06)",
          border: "1px solid rgba(156,183,216,0.12)",
        }}
      >
        <p className="text-[11px] font-medium tracking-widest uppercase mb-2" style={{ color: "#9CB7D8" }}>
          Solution
        </p>
        <p className="text-sm leading-relaxed" style={{ color: "#1A1C20" }}>
          {chapter.solution}
        </p>
      </div>
    </div>
  );
}

export default function ProjectChapter({ chapter, index }) {
  const ref = useRef(null);
  const [visible, setVisible] = useState(false);
  const [imgError, setImgError] = useState(false);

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

  const renderLayout = () => {
    const props = {
      chapter,
      imgError,
      onImgError: () => setImgError(true),
    };
    switch (chapter.layoutType) {
      case "hero-system":
        return <HeroSystemLayout {...props} />;
      case "pipeline":
        return <PipelineLayout {...props} />;
      case "gallery-evaluation":
        return <GalleryLayout {...props} />;
      case "matrix":
        return <MatrixLayout {...props} />;
      default:
        return <HeroSystemLayout {...props} />;
    }
  };

  const isWhite = index % 2 === 0;

  return (
    <section
      ref={ref}
      className="py-20 md:py-28 px-6 md:px-12"
      style={{
        background: isWhite ? "#FFFFFF" : "#F7F5EF",
      }}
    >
      <div
        className={`max-w-5xl mx-auto transition-all duration-700 ease-out ${
          visible ? "opacity-100 translate-y-0" : "opacity-0 translate-y-8"
        }`}
      >
        {/* Tag */}
        <div className="mb-6">
          <span
            className="inline-block px-3 py-1 rounded-full text-[11px] font-medium"
            style={{
              background: isWhite ? "rgba(247,245,239,0.8)" : "rgba(255,255,255,0.68)",
              color: "#8E929A",
              border: "1px solid rgba(17,17,17,0.08)",
              backdropFilter: "blur(8px)",
            }}
          >
            {chapter.tag}
          </span>
        </div>

        {renderLayout()}
        <ProblemSolution chapter={chapter} />
      </div>
    </section>
  );
}
