import type { Metadata } from "next";
import BookHero from "@/components/portfolio-book/BookHero";
import BookConcept from "@/components/portfolio-book/BookConcept";
import SpreadPreview from "@/components/portfolio-book/SpreadPreview";
import ProgressTimeline from "@/components/portfolio-book/ProgressTimeline";
import ProjectChapter from "@/components/portfolio-book/ProjectChapter";
import DesignSystemPanel from "@/components/portfolio-book/DesignSystemPanel";
import PaperToWeb from "@/components/portfolio-book/PaperToWeb";
import PrintToolbar from "@/components/portfolio-book/PrintToolbar";
import BookCTA from "@/components/portfolio-book/BookCTA";
import { chapters } from "@/data/portfolioBookData";

export const metadata: Metadata = {
  title: "Interface on Paper | 纸上界面 — Lay Liu",
  description:
    "从空间设计到 AI Agent 产品界面的跨媒介作品集。A cross-media portfolio system from spatial design to AI Agent interfaces.",
};

export default function PortfolioBookPage() {
  return (
    <>
      <main>
        <BookHero />
        <BookConcept />
        <SpreadPreview />
        <ProgressTimeline />

        <div id="project-chapters">
          {chapters.map((chapter, index) => (
            <ProjectChapter key={chapter.id} chapter={chapter} index={index} />
          ))}
        </div>

        <DesignSystemPanel />
        <PaperToWeb />
        <BookCTA />
      </main>
      <PrintToolbar />
    </>
  );
}
