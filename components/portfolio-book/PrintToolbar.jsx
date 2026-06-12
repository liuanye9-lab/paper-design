"use client";

export default function PrintToolbar() {
  const handlePrint = () => {
    window.print();
  };

  const scrollToChapters = () => {
    const el = document.getElementById("project-chapters");
    if (el) el.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <div
      className="fixed bottom-6 left-1/2 -translate-x-1/2 z-50 flex flex-wrap items-center justify-center gap-2 md:gap-3 px-4 md:px-5 py-2.5 md:py-3 rounded-full transition-all duration-300 print:hidden max-w-[calc(100vw-2rem)]"
      style={{
        background: "rgba(255,255,255,0.75)",
        backdropFilter: "blur(20px)",
        border: "1px solid rgba(17,17,17,0.08)",
        boxShadow: "0 4px 24px rgba(0,0,0,0.06)",
      }}
    >
      <button
        onClick={handlePrint}
        className="flex items-center gap-2 px-4 py-2 rounded-full text-xs font-medium transition-all duration-300 hover:scale-[1.02]"
        style={{ background: "#111111", color: "#FFFFFF" }}
      >
        <svg viewBox="0 0 16 16" className="w-3.5 h-3.5" fill="none">
          <path d="M4 1V5H12V1" stroke="currentColor" strokeWidth="1.2" />
          <rect x="2" y="5" width="12" height="6" rx="1" stroke="currentColor" strokeWidth="1.2" />
          <rect x="4" y="9" width="8" height="5" rx="1" stroke="currentColor" strokeWidth="1.2" />
        </svg>
        Print Portfolio
      </button>
      <button
        onClick={() => {
          const el = document.getElementById("spread-preview");
          if (el) el.scrollIntoView({ behavior: "smooth" });
        }}
        className="flex items-center gap-2 px-4 py-2 rounded-full text-xs font-medium transition-all duration-300 hover:scale-[1.02]"
        style={{
          background: "rgba(255,255,255,0.68)",
          color: "#1A1C20",
          border: "1px solid rgba(17,17,17,0.08)",
        }}
      >
        Paper Preview
      </button>
      <button
        onClick={scrollToChapters}
        className="flex items-center gap-2 px-4 py-2 rounded-full text-xs font-medium transition-all duration-300 hover:scale-[1.02]"
        style={{
          background: "rgba(255,255,255,0.68)",
          color: "#1A1C20",
          border: "1px solid rgba(17,17,17,0.08)",
        }}
      >
        Chapters
      </button>
      <a
        href="/Interface-on-Paper-Lay-Liu-2026.pdf"
        download
        className="flex items-center gap-2 px-4 py-2 rounded-full text-xs font-medium transition-all duration-300 hover:scale-[1.02]"
        style={{
          background: "rgba(156,183,216,0.15)",
          color: "#1A1C20",
          border: "1px solid rgba(156,183,216,0.25)",
        }}
      >
        <svg viewBox="0 0 16 16" className="w-3.5 h-3.5" fill="none">
          <path d="M8 1V10M8 10L4 6M8 10L12 6" stroke="currentColor" strokeWidth="1.2" />
          <path d="M2 13H14V15H2V13Z" stroke="currentColor" strokeWidth="1.2" />
        </svg>
        PDF
      </a>
    </div>
  );
}
