export default function Loading() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen w-full fixed inset-0 z-[99999]" style={{ background: 'var(--ink)' }}>
      {/* 3D Cube Spinner */}
      <div className="nb-cube-scene scale-150 mb-12">
        <div className="nb-cube">
          <div className="nb-cube-face nb-cube-front" style={{ transform: 'translateZ(26px)', borderColor: 'var(--volt)', color: 'var(--volt)', boxShadow: 'inset 0 0 15px rgba(219, 255, 0, 0.3)' }}>E</div>
          <div className="nb-cube-face nb-cube-back" style={{ transform: 'rotateY(180deg) translateZ(26px)', borderColor: 'var(--plasma)', color: 'var(--plasma)', boxShadow: 'inset 0 0 15px rgba(255, 0, 122, 0.3)' }}>D</div>
          <div className="nb-cube-face nb-cube-top" style={{ transform: 'rotateX(90deg) translateZ(26px)', borderColor: 'var(--ion)', color: 'var(--ion)', boxShadow: 'inset 0 0 15px rgba(0, 245, 255, 0.3)' }}>U</div>
          <div className="nb-cube-face nb-cube-bottom" style={{ transform: 'rotateX(-90deg) translateZ(26px)', borderColor: 'var(--solar)', color: 'var(--solar)', boxShadow: 'inset 0 0 15px rgba(255, 122, 0, 0.3)' }}>F</div>
          <div className="nb-cube-face nb-cube-left" style={{ transform: 'rotateY(-90deg) translateZ(26px)', borderColor: 'var(--nova)', color: 'var(--nova)', boxShadow: 'inset 0 0 15px rgba(157, 0, 255, 0.3)' }}>U</div>
          <div className="nb-cube-face nb-cube-right" style={{ transform: 'rotateY(90deg) translateZ(26px)', borderColor: 'var(--chalk)', color: 'var(--chalk)', boxShadow: 'inset 0 0 15px rgba(255, 255, 255, 0.2)' }}>!</div>
        </div>
      </div>

      {/* Loading Text */}
      <div className="nb-mono font-bold tracking-widest text-[#888] animate-pulse uppercase" style={{ letterSpacing: '0.2em' }}>
        COMPILING DATA PORTALS...
      </div>

      {/* Ticker Progress Bar */}
      <div className="mt-6 w-64 h-2 border-2 border-white/20 relative overflow-hidden bg-black shadow-[0_0_15px_rgba(255,255,255,0.1)]">
         <div 
           className="absolute top-0 bottom-0 bg-volt w-1/3 shadow-[0_0_10px_var(--volt)]" 
           style={{ 
             animation: 'nb-ticker 1.2s cubic-bezier(0.4, 0, 0.2, 1) infinite',
           }} 
         />
      </div>
    </div>
  );
}
