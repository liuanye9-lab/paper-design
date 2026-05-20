import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "刘安烨 | AI Native 产品经理作品集",
  description: "设计学背景，辅修计算机科学。专注 AI Native 产品、Agent Workflow 与交互流程提效。",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-CN">
      <body className="antialiased">{children}</body>
    </html>
  );
}