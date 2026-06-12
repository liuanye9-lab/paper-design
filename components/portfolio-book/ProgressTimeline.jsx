"use client";

import { useRef, useEffect, useState } from "react";
import { processSteps } from "@/data/portfolioBookData";

function StepCard({ step, index, animate }) {
  const [width, setWidth] = useState(0);
  const target = step.progress;

  useEffect(() => {
    if (!animate) return;
    const t = setTimeout(() => setWidth(target), 200 + index * 200);
    return () => clearTimeout(t);
  }, [animate, target, index]);

  return (
    <div
      className="relative p-5 rounded-lg transition-all duration-500"
      style={{
        background: "#FFFFFF",
        border: "1px solid rgba(17,17,17,0.08)",
        transitionDelay: `${index * 100}ms`,
      }}
    >
      {/* Step number */}
      <div className="flex items-center justify-between mb-4">
        <span
          className="text-xs font-medium tracking-[0.2em]"
          style={{ color: "#AEB4BD" }}
        >
          STEP {step.number}
        </span>
        <span
          className="text-lg font-semibold tabular-nums"
          style={{ color: "#111111" }}
        >
          {step.progress}%
        </span>
      </div>

      {/* Title */}
      <h3
        className="text-xl font-semibold mb-1"
        style={{ color: "#111111" }}
      >
        {step.title}
      </h3>
      <p className="text-sm mb-1" style={{ color: "#1A1C20" }}>
        {step.cnTitle}
      </p>
      <p
        className="text-xs leading-relaxed mb-5"
        style={{ color: "#8E929A" }}
      >
        {step.description}
      </p>

      {/* Progress bar */}
      <div
        className="relative h-1.5 rounded-full overflow-hidden"
        style={{ background: "rgba(17,17,17,0.06)" }}
      >
        <div
          className="absolute inset-y-0 left-0 rounded-full transition-all duration-1000 ease-out"
          style={{
            width: `${width}%`,
            background:
              step.progress === 100
                ? "linear-gradient(90deg, #9CB7D8, #111111)"
                : "linear-gradient(90deg, #9CB7D8, #AEB4BD)",
            transitionDelay: `${index * 200 + 300}ms`,
          }}
        />
      </div>
    </div>
  );
}

export default function ProgressTimeline() {
  const ref = useRef(null);
  const [animate, setAnimate] = useState(false);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const obs = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setAnimate(true);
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
      style={{ background: "#FFFFFF" }}
    >
      <div className="max-w-5xl mx-auto">
        <div className="text-center mb-14">
          <p
            className="text-xs tracking-[0.25em] uppercase mb-3"
            style={{ color: "#8E929A" }}
          >
            Methodology
          </p>
          <h2
            className="text-3xl md:text-4xl font-semibold tracking-tight mb-3"
            style={{ color: "#111111" }}
          >
            Design Process
          </h2>
          <p className="text-sm" style={{ color: "#AEB4BD" }}>
            设计方法论：从问题到原型的四步推进
          </p>
        </div>

        <div className="relative grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {/* Connecting line - hidden on mobile */}
          <div className="hidden lg:block absolute top-8 left-[12.5%] right-[12.5%] h-[1px]" style={{ background: "rgba(17,17,17,0.08)" }} />
          {processSteps.map((step, i) => (
            <StepCard key={step.number} step={step} index={i} animate={animate} />
          ))}
        </div>

        {/* Method text */}
        <div className="mt-12 grid grid-cols-1 md:grid-cols-2 gap-8 max-w-3xl mx-auto">
          <div>
            {["Decode real problems.", "Structure complex workflows.", "Visualize abstract AI systems.", "Prototype interactive experiences."].map(
              (t, i) => (
                <p
                  key={i}
                  className="text-sm leading-loose"
                  style={{ color: "#1A1C20" }}
                >
                  {t}
                </p>
              )
            )}
          </div>
          <div>
            {["理解真实问题。", "拆解复杂流程。", "可视化抽象 AI 系统。", "完成可交互原型。"].map(
              (t, i) => (
                <p
                  key={i}
                  className="text-sm leading-loose"
                  style={{ color: "#8E929A" }}
                >
                  {t}
                </p>
              )
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
