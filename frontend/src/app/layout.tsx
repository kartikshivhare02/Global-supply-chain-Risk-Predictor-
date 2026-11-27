import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Global Supply Chain Risk Predictor',
  description: 'AI-Powered Supply Chain Intelligence, Disruption Forecaster & Decision Support Platform',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-[#0B0F19] text-gray-100">{children}</body>
    </html>
  );
}

