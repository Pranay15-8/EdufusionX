'use client';

import { useAuth } from '@/context/AuthContext';
import Navbar from '@/components/layout/Navbar';
import NbCard from '@/components/ui/NbCard';
import { INTEREST_EMOJIS, INTEREST_LABELS } from '@/lib/utils';
import { getXPForNextLevel } from '@/lib/xp';
import { getAvatarPath } from '@/lib/avatarLogic';
import type { AvatarType } from '@/lib/avatarLogic';
import AvatarDisplay from '@/components/ui/AvatarDisplay';
import CalendarHeatmap from '@/components/ui/CalendarHeatmap';

export default function ProfilePage() {
  const { user, userProfile } = useAuth();

  if (!user || !userProfile) {
    return (
      <div className="flex items-center justify-center min-h-screen" style={{ background: 'var(--app-bg)' }}>
        <div className="nb-mono" style={{ color: '#666' }}>Loading...</div>
      </div>
    );
  }

  const xpNext = getXPForNextLevel(userProfile.level || 1);
  const xpCurrent = userProfile.xp || 0;
  const progressPercent = Math.min((xpCurrent / Math.max(xpNext, 1)) * 100, 100);
  const streak = userProfile.streakDays || 0;

  const milestones = [
    { label: '7 Days', days: 7, icon: '🔥' },
    { label: '2 Weeks', days: 14, icon: '🌟' },
    { label: '21 Days', days: 21, icon: '⚡' },
    { label: '1 Month', days: 30, icon: '⭐' },
    { label: '2 Months', days: 60, icon: '🚀' },
    { label: '3 Months', days: 90, icon: '🛡️' },
    { label: '6 Months', days: 180, icon: '💎' },
    { label: '1 Year', days: 365, icon: '🏆' },
  ];

  return (
    <div style={{ background: 'var(--app-bg)', minHeight: '100vh', paddingBottom: '3rem' }}>
      <Navbar />

      <div className="p-4 md:p-8 max-w-6xl mx-auto">
        
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          {/* ======================= */}
          {/* LEFT SIDEBAR (4 Columns) */}
          {/* ======================= */}
          <div className="lg:col-span-4 flex flex-col gap-6">
            
            {/* Main Profile Card */}
            <NbCard variant="default" className="flex flex-col items-center pt-8 pb-6 px-6">
              <AvatarDisplay 
                src={getAvatarPath((userProfile.avatarType as AvatarType) || 'male_v1', userProfile.xp || 0)} 
                className="w-32 h-32 rounded-2xl bg-ink border-4 border-volt object-cover shadow-[0_0_20px_rgba(219,255,0,0.15)] mb-4" 
              />
              <h1 className="nb-display text-center" style={{ fontSize: '24px', color: 'var(--chalk)', margin: 0, letterSpacing: '0.05em' }}>
                {userProfile.name?.toUpperCase() || 'STUDENT'}
              </h1>
              <p className="nb-mono text-[#888] text-[10px] mb-4">student</p>
              
              <div className={`nb-tier nb-tier-${(userProfile.tier || 'bronze').toLowerCase()} px-4 py-1 flex items-center justify-center`}>
                <span style={{ fontSize: '10px', letterSpacing: '0.1em' }}>{userProfile.tier || 'BRONZE RANK'}</span>
              </div>

              {/* Level Progress */}
              <div className="w-full mt-8">
                <div className="flex justify-between mb-2">
                  <span className="nb-mono text-[10px] text-volt">LEVEL {userProfile.level || 1}</span>
                  <span className="nb-mono text-[10px] text-chalk">{xpCurrent} / {xpNext} XP</span>
                </div>
                <div className="w-full h-1.5 bg-[#222] rounded-full overflow-hidden border border-white/5">
                  <div className="h-full bg-volt" style={{ width: `${progressPercent}%`, transition: 'width 0.5s ease-out' }} />
                </div>
              </div>
            </NbCard>

            {/* Micro Stats (Streak & Badges) */}
            <div className="grid grid-cols-2 gap-4">
              <NbCard className="flex flex-col items-center justify-center py-4">
                <span className="nb-mono text-[9px] text-[#888] tracking-widest mb-1">🔥 STREAK</span>
                <span className="nb-display text-[28px] text-plasma leading-none">{streak}</span>
              </NbCard>
              <NbCard className="flex flex-col items-center justify-center py-4">
                <span className="nb-mono text-[9px] text-[#888] tracking-widest mb-1">🏆 BADGES</span>
                <span className="nb-display text-[28px] text-chalk leading-none">{(userProfile.badges || []).length}</span>
              </NbCard>
            </div>

            {/* Interests Card */}
            <NbCard variant="default">
              <div className="flex items-center gap-2 mb-4">
                 <span>🎯</span>
                 <span className="nb-mono text-[11px] text-chalk tracking-widest uppercase">My Interests</span>
              </div>
              <div className="flex flex-wrap gap-2">
                {(userProfile.interests || []).length > 0 ? (
                  (userProfile.interests || []).map((interest: string) => (
                    <span key={interest} className="nb-mono px-3 py-1.5 rounded-md" style={{ fontSize: '10px', background: 'rgba(255,255,255,0.05)', color: 'rgba(255,255,255,0.8)', border: '1px solid rgba(255,255,255,0.1)' }}>
                      {INTEREST_EMOJIS[interest]} {INTEREST_LABELS[interest]}
                    </span>
                  ))
                ) : (
                  <span className="nb-mono text-[10px] text-[#555]">No interests selected.</span>
                )}
              </div>
            </NbCard>
          </div>

          {/* ======================= */}
          {/* RIGHT MAIN AREA (8 Cols) */}
          {/* ======================= */}
          <div className="lg:col-span-8 flex flex-col gap-6">
            
            {/* Streak Heatmap Card */}
            <NbCard variant="default">
              <div className="flex justify-between items-center mb-6 border-b border-white/5 pb-4">
                 <div className="flex items-center gap-2">
                    <span className="text-plasma">🔥</span>
                    <div>
                      <h3 className="nb-mono text-[11px] text-plasma tracking-widest uppercase m-0">STREAK HEATMAP</h3>
                      <div className="nb-display text-[20px] text-chalk leading-none mt-1">{streak} <span className="nb-mono text-[10px] text-[#666]">days</span></div>
                    </div>
                 </div>
                 <div className="nb-mono text-[10px] text-chalk bg-white/5 px-3 py-1.5 rounded border border-white/10 uppercase tracking-widest">
                    {new Date().toLocaleString('default', { month: 'short', year: 'numeric' })}
                 </div>
              </div>
              
              <CalendarHeatmap streakDays={streak} />
            </NbCard>

            {/* Week Warrior Progress */}
            <NbCard variant="default">
               <div className="flex justify-between items-end mb-3">
                 <div className="flex items-center gap-2">
                    <span className="text-plasma">🔥</span>
                    <span className="nb-display text-[16px] text-chalk">Week Warrior</span>
                 </div>
                 <div className="text-right">
                    <div className="nb-display text-[16px] text-chalk">{streak % 7} / 7</div>
                    <div className="nb-mono text-[9px] text-[#666]">days left</div>
                 </div>
               </div>
               <div className="nb-mono text-[#888] text-[9px] mb-2 uppercase tracking-widest">Next milestone: 7 Days</div>
               <div className="w-full h-1.5 bg-[#222] rounded-full overflow-hidden border border-white/5">
                 <div className="h-full bg-plasma" style={{ width: `${((streak % 7) / 7) * 100}%`, transition: 'width 0.5s ease-out' }} />
               </div>
            </NbCard>

            {/* Milestones Grid */}
            <div className="mt-2">
               <h3 className="nb-mono text-[10px] text-volt tracking-widest uppercase mb-4 flex items-center gap-2">
                 <span className="w-1.5 h-1.5 rounded-full bg-volt block"></span> STREAK MILESTONES
               </h3>
               
               <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
                 {milestones.map((m) => {
                   const isAchieved = streak >= m.days;
                   return (
                     <NbCard 
                       key={m.days} 
                       className={`flex flex-col items-center justify-center py-6 border ${isAchieved ? 'border-volt/30 bg-volt/5' : 'border-white/5 opacity-40'}`}
                     >
                        <span className={`text-[24px] mb-2 ${isAchieved ? 'drop-shadow-[0_0_8px_rgba(219,255,0,0.5)]' : 'grayscale opacity-50'}`}>
                          {m.icon}
                        </span>
                        <span className="nb-mono text-[9px] text-[#888] tracking-widest uppercase">
                          {m.label}
                        </span>
                     </NbCard>
                   );
                 })}
               </div>
            </div>

          </div>
        </div>
      </div>
    </div>
  );
}
