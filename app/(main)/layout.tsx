import Sidebar from '@/components/nav/Sidebar';
import NowPlayingBar from '@/components/shared/NowPlayingBar';

export default function MainLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex h-full bg-cream">
      <Sidebar />
      <div className="flex-1 flex flex-col min-h-0 overflow-hidden">
        <main className="flex-1 overflow-y-auto pb-20">{children}</main>
        <NowPlayingBar />
      </div>
    </div>
  );
}
