'use client';

import { useState, useEffect } from 'react';
import { createPortal } from 'react-dom';
import { motion, AnimatePresence } from 'framer-motion';

export interface AchievementPayload {
  title: string;
  subtitle: string;
  icon: string;
}

export default function AchievementPopup() {
  const [achievement, setAchievement] = useState<AchievementPayload | null>(null);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    
    const handleAchievement = (e: Event) => {
      const customEvent = e as CustomEvent<AchievementPayload>;
      setAchievement(customEvent.detail);
      
      // Auto dismiss after 4 seconds
      setTimeout(() => {
        setAchievement(null);
      }, 4000);
    };

    window.addEventListener('show-achievement', handleAchievement);
    return () => window.removeEventListener('show-achievement', handleAchievement);
  }, []);

  if (!mounted) return null;

  const content = (
    <AnimatePresence>
      {achievement && (
        <div className="fixed inset-0 z-[99999] pointer-events-none flex items-center justify-center">
          {/* Dark backdrop overlay briefly to draw focus */}
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.5 }}
            className="absolute inset-0 bg-black/40 backdrop-blur-[2px]"
          />
          
          <motion.div
            initial={{ scale: 0.5, y: 100, opacity: 0 }}
            animate={{ 
              scale: 1, 
              y: 0, 
              opacity: 1 
            }}
            exit={{ scale: 0.8, y: -100, opacity: 0 }}
            transition={{ 
              type: "spring",
              damping: 15,
              stiffness: 100,
            }}
            className="relative flex flex-col items-center justify-center p-8 rounded-3xl border-4 border-plasma bg-ink shadow-[0_0_80px_rgba(255,0,122,0.4)] pointer-events-auto max-w-sm w-full mx-4"
          >
            {/* Glowing rays behind icon */}
            <motion.div 
              animate={{ rotate: 360 }}
              transition={{ repeat: Infinity, duration: 8, ease: "linear" }}
              className="absolute w-64 h-64 bg-[conic-gradient(from_0deg,transparent_0deg,var(--plasma)_90deg,transparent_180deg)] opacity-20 blur-xl rounded-full"
            />

            <motion.div 
              initial={{ scale: 0 }}
              animate={{ scale: 1, rotate: [0, -10, 10, -5, 5, 0] }}
              transition={{ delay: 0.2, duration: 0.8 }}
              className="text-[100px] drop-shadow-[0_0_30px_rgba(255,0,122,0.8)] relative z-10"
            >
              {achievement.icon}
            </motion.div>

            <motion.h2 
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.4 }}
              className="nb-display text-chalk mt-6 text-center leading-tight" style={{ fontSize: '32px' }}
            >
              {achievement.title}
            </motion.h2>

            <motion.p
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ delay: 0.6 }}
              className="nb-mono text-plasma tracking-widest mt-2 font-bold" style={{ fontSize: '14px' }}
            >
              {achievement.subtitle.toUpperCase()}
            </motion.p>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );

  return createPortal(content, document.body);
}
