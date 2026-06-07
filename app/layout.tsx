import type { Metadata } from 'next';
import './globals.css';
import { PlayerProvider } from '@/context/PlayerContext';

export const metadata: Metadata = {
  title: 'D&D Soundboard',
  description: 'Game master soundboard for Dungeons & Dragons',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="h-full">
      <body className="h-full">
        <PlayerProvider>{children}</PlayerProvider>
      </body>
    </html>
  );
}
