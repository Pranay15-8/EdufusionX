'use client';

import { useState, useEffect } from 'react';
import { createPortal } from 'react-dom';
import { motion, AnimatePresence } from 'framer-motion';

interface AvatarDisplayProps {
  src: string;
  alt?: string;
  className?: string;
  style?: React.CSSProperties;
}

export default function AvatarDisplay({ src, alt = "Avatar", className = "", style = {} }: AvatarDisplayProps) {
  const [isOpen, setIsOpen] = useState(false);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
  }, []);

  const handleClick = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsOpen(true);
  };

  const modalContent = (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-[9999] flex items-center justify-center bg-black/80 backdrop-blur-sm p-4"
          onClick={(e) => {
            e.preventDefault();
            e.stopPropagation();
            setIsOpen(false);
          }}
        >
          <motion.div
            initial={{ scale: 0.9, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            exit={{ scale: 0.9, opacity: 0 }}
            className="relative inline-block max-w-[90vw] max-h-[80vh]"
            onClick={(e) => e.stopPropagation()} 
          >
            <img
              src={src}
              alt={alt}
              className="block w-auto h-auto max-w-full max-h-[80vh] object-contain rounded-xl shadow-[0_0_40px_rgba(219,255,0,0.3)] border-4 border-volt bg-ink"
            />
            <button
              className="absolute top-3 right-3 nb-btn p-2 rounded-full border border-volt/50 bg-ink text-volt hover:bg-volt hover:text-ink transition-all flex items-center justify-center w-8 h-8 font-bold"
              style={{ zIndex: 101 }}
              onClick={(e) => {
                e.preventDefault();
                e.stopPropagation();
                setIsOpen(false);
              }}
            >
              ✕
            </button>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );

  return (
    <>
      <img
        src={src}
        alt={alt}
        className={`cursor-pointer ${className}`}
        style={style}
        onClick={handleClick}
      />
      {mounted && createPortal(modalContent, document.body)}
    </>
  );
}
