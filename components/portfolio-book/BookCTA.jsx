"use client";

export default function BookCTA() {
  return (
    <section
      className="py-24 md:py-32 px-6 md:px-12"
      style={{ background: "#FFFFFF" }}
    >
      <div className="max-w-3xl mx-auto text-center">
        <h2
          className="text-3xl md:text-5xl font-semibold tracking-tight mb-4"
          style={{ color: "#111111" }}
        >
          Keep exploring,
          <br />
          keep improving.
        </h2>
        <p
          className="text-lg md:text-xl mb-10"
          style={{ color: "#8E929A" }}
        >
          保持探索，持续进步。
        </p>

        <div className="flex flex-wrap gap-3 justify-center">
          <a
            href="/#projects"
            className="px-7 py-3 text-sm font-medium rounded-full transition-all duration-300 hover:scale-[1.02]"
            style={{ background: "#111111", color: "#FFFFFF" }}
          >
            View Works
          </a>
          <a
            href="/#contact"
            className="px-7 py-3 text-sm font-medium rounded-full transition-all duration-300 hover:scale-[1.02]"
            style={{
              background: "rgba(255,255,255,0.68)",
              color: "#111111",
              backdropFilter: "blur(12px)",
              border: "1px solid rgba(17,17,17,0.12)",
            }}
          >
            Contact
          </a>
          <a
            href="/"
            className="px-7 py-3 text-sm font-medium rounded-full transition-all duration-300 hover:scale-[1.02]"
            style={{ color: "#8E929A", border: "1px solid rgba(17,17,17,0.12)" }}
          >
            Back Home
          </a>
        </div>

        {/* Footer info */}
        <div className="mt-16 pt-8" style={{ borderTop: "1px solid rgba(17,17,17,0.06)" }}>
          <p className="text-xs" style={{ color: "#AEB4BD" }}>
            Interface on Paper — Lay Liu — 2026
          </p>
        </div>
      </div>
    </section>
  );
}
