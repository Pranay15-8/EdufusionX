'use client';

import { useMemo } from 'react';

interface CalendarHeatmapProps {
  streakDays: number;
}

export default function CalendarHeatmap({ streakDays }: CalendarHeatmapProps) {
  // Generate a mock calendar for the current month.
  const today = new Date();
  const year = today.getFullYear();
  const month = today.getMonth();
  
  // Get days in month and starting day of the week
  const daysInMonth = new Date(year, month + 1, 0).getDate();
  const firstDay = new Date(year, month, 1).getDay();
  // Adjust so Monday is 0, Sunday is 6 instead of Sunday=0
  const adjustedFirstDay = firstDay === 0 ? 6 : firstDay - 1;

  // Build the grid numbers
  const days = useMemo(() => {
    const grid: (number | null)[] = Array(42).fill(null);
    for (let i = 0; i < daysInMonth; i++) {
      grid[adjustedFirstDay + i] = i + 1;
    }
    return grid;
  }, [daysInMonth, adjustedFirstDay]);

  const currentDay = today.getDate();
  
  // Calculate which days are "Active Streak" by counting backwards from today
  const activeStreakDays = new Set<number>();
  for (let i = 0; i < streakDays; i++) {
    const pastDay = currentDay - i;
    if (pastDay > 0) activeStreakDays.add(pastDay);
  }

  const weekDays = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
  const monthName = today.toLocaleString('default', { month: 'short' }).toUpperCase();

  return (
    <div className="w-full flex justify-center mt-4">
      <div className="w-full max-w-sm">
        {/* Grid Container */}
        <div className="grid grid-cols-7 gap-y-4 gap-x-2 w-full justify-items-center">
          
          {/* Header Row */}
          {weekDays.map(day => (
            <div key={day} className="nb-mono text-[#aaa] text-[10px] w-8 text-center tracking-widest mb-2 font-bold">
              {day}
            </div>
          ))}

          {/* Days */}
          {days.map((dayNum, i) => {
            if (dayNum === null) {
              return <div key={`empty-${i}`} className="w-8 h-8" />;
            }
            
            const isToday = dayNum === currentDay;
            const isActive = activeStreakDays.has(dayNum);
            const isPast = dayNum < currentDay && !isActive;
            const isFuture = dayNum > currentDay;
            
            let colorString = '#555';
            let circleClass = '';
            
            if (isActive) {
              colorString = 'var(--plasma)'; // Use plasma/orange color for streak
              if (!isToday) {
                 circleClass = 'opacity-80'; // Past active streak days
              }
            } else if (isPast) {
              colorString = '#333';
            } else if (isFuture) {
              colorString = '#222';
            }

            return (
              <div 
                key={dayNum} 
                className={`w-8 h-8 rounded-full flex items-center justify-center nb-mono text-[11px] transition-all ${
                  isToday ? 'ring-2 ring-volt bg-volt/10 text-volt' : ''
                } ${isActive && !isToday ? 'bg-plasma/20 ring-1 ring-plasma/50' : ''}`}
                style={{ color: isToday ? 'var(--volt)' : colorString }}
              >
                {dayNum}
              </div>
            );
          })}
        </div>

        {/* Legend */}
        <div className="flex items-center gap-6 mt-6 pt-4 border-t border-white/5">
          <div className="flex items-center gap-2">
            <div className="w-2 h-2 rounded-full bg-plasma"></div>
            <span className="nb-mono text-[9px] text-[#666]">Active streak</span>
          </div>
          <div className="flex items-center gap-2">
            <div className="w-2 h-2 rounded-full border border-volt bg-volt/10"></div>
            <span className="nb-mono text-[9px] text-[#666]">Today</span>
          </div>
        </div>
      </div>
    </div>
  );
}
