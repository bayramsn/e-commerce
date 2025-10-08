<template>
  <div class="pointer-events-none absolute inset-0 -z-10 overflow-hidden select-none">
    <div class="noise-layer" />
    <div class="glow glow-1" />
    <div class="glow glow-2" />
    <div class="glow glow-3" />
    <div class="grid-lines" />

    <div class="floating-objects">
      <div class="chip chip-primary">
        <Icon name="ph:bag-duotone" class="size-4" />
        <span>Yeni sezon indirimleri</span>
      </div>
      <div class="chip chip-secondary">
        <Icon name="ph:sparkle-duotone" class="size-4" />
        <span>Seçili ürünlerde %15</span>
      </div>

      <div class="card card-balance">
        <div class="card-inner">
          <Icon name="ph:credit-card-duotone" class="card-icon" />
          <p>Sepet toplamı</p>
          <strong>1.560₺</strong>
          <span>12 ürün + ücretsiz kargo</span>
        </div>
      </div>

      <div class="card card-cube">
        <div class="cube">
          <span class="face face-front">Aurora</span>
          <span class="face face-back">Market</span>
          <span class="face face-left">2025</span>
          <span class="face face-right">Trend</span>
          <span class="face face-top">3D</span>
          <span class="face face-bottom">Shop</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.noise-layer {
  position: absolute;
  inset: -20%;
  background: radial-gradient(circle at 20% 20%, rgba(134, 239, 172, 0.16), transparent 55%),
    radial-gradient(circle at 80% 10%, rgba(45, 212, 191, 0.14), transparent 50%),
    radial-gradient(circle at 40% 80%, rgba(52, 211, 153, 0.12), transparent 55%),
    rgba(2, 21, 17, 0.94);
  filter: blur(40px);
  transform: scale(1.1);
}

.glow {
  position: absolute;
  width: clamp(280px, 32vw, 520px);
  aspect-ratio: 1;
  border-radius: 9999px;
  filter: blur(80px);
  opacity: 0.55;
  mix-blend-mode: screen;
  animation: float 22s ease-in-out infinite;
}

.glow-1 {
  top: 10%;
  left: -5%;
  background: radial-gradient(circle, rgba(45, 212, 191, 0.55), transparent 65%);
}

.glow-2 {
  bottom: -8%;
  left: 42%;
  background: radial-gradient(circle, rgba(34, 197, 94, 0.45), transparent 70%);
  animation-delay: -7s;
}

.glow-3 {
  top: -16%;
  right: -6%;
  background: radial-gradient(circle, rgba(74, 222, 128, 0.5), transparent 75%);
  animation-delay: -13s;
}

.grid-lines {
  position: absolute;
  inset: 0;
  background-image: linear-gradient(rgba(255, 255, 255, 0.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.04) 1px, transparent 1px);
  background-size: 80px 80px;
  mask-image: radial-gradient(circle at center, rgba(255, 255, 255, 0.8), transparent 70%);
  animation: drift 60s linear infinite;
}

.floating-objects {
  position: absolute;
  inset: 0;
  perspective: 1400px;
}

.chip {
  position: absolute;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.6rem 1.4rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.02em;
  backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: rgba(255, 255, 255, 0.88);
  box-shadow: 0 18px 48px -16px rgba(15, 23, 42, 0.5);
  transform: translateZ(0);
}

.chip-primary {
  top: 18%;
  left: 16%;
  background: linear-gradient(135deg, rgba(45, 212, 191, 0.25), rgba(16, 185, 129, 0.1));
  animation: chipFloat 10s ease-in-out infinite;
}

.chip-secondary {
  bottom: 22%;
  right: 18%;
  background: linear-gradient(135deg, rgba(134, 239, 172, 0.28), rgba(74, 222, 128, 0.08));
  animation: chipFloat 14s ease-in-out infinite reverse;
}

.card {
  position: absolute;
  transform-style: preserve-3d;
}

.card-balance {
  top: 28%;
  right: 12%;
  width: clamp(220px, 24vw, 300px);
  height: clamp(140px, 16vw, 200px);
  animation: cardFloat 16s ease-in-out infinite;
}

.card-inner {
  position: relative;
  width: 100%;
  height: 100%;
  border-radius: 28px;
  padding: 1.6rem;
  background: linear-gradient(150deg, rgba(4, 46, 29, 0.92), rgba(34, 197, 94, 0.35));
  border: 1px solid rgba(52, 211, 153, 0.25);
  box-shadow: 0 40px 70px -32px rgba(1, 44, 24, 0.7);
  transform: rotateY(18deg) rotateX(10deg);
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.card-inner p {
  margin: 0;
  font-size: 0.9rem;
  font-weight: 500;
  color: rgba(240, 253, 244, 0.72);
}

.card-inner strong {
  font-size: clamp(1.6rem, 2.4vw, 2.1rem);
  font-weight: 700;
  color: #ecfdf5;
}

.card-inner span {
  font-size: 0.75rem;
  color: rgba(217, 249, 220, 0.6);
}

.card-inner::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: 28px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  mix-blend-mode: overlay;
  pointer-events: none;
}

.card-icon {
  width: clamp(36px, 4vw, 44px);
  height: clamp(36px, 4vw, 44px);
  color: rgba(134, 239, 172, 0.9);
}

.card-cube {
  bottom: 18%;
  left: 12%;
  width: clamp(140px, 18vw, 180px);
  height: clamp(140px, 18vw, 180px);
  display: flex;
  align-items: center;
  justify-content: center;
  animation: cubeFloat 18s ease-in-out infinite;
}

.cube {
  position: relative;
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
  transform: rotateX(-24deg) rotateY(36deg);
  animation: cubeSpin 20s linear infinite;
}

.face {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
  font-size: clamp(0.85rem, 1.6vw, 1.2rem);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.18em;
  background: linear-gradient(145deg, rgba(20, 83, 45, 0.4), rgba(45, 212, 191, 0.28));
  border: 1px solid rgba(167, 243, 208, 0.18);
  color: rgba(236, 253, 245, 0.82);
  backdrop-filter: blur(8px);
}

.face-front { transform: translateZ(70px); }
.face-back { transform: rotateY(180deg) translateZ(70px); }
.face-left { transform: rotateY(-90deg) translateZ(70px); }
.face-right { transform: rotateY(90deg) translateZ(70px); }
.face-top { transform: rotateX(90deg) translateZ(70px); }
.face-bottom { transform: rotateX(-90deg) translateZ(70px); }

@keyframes float {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-30px);
  }
}

@keyframes drift {
  0% {
    background-position: 0 0, 0 0;
  }
  100% {
    background-position: 80px 80px, 80px 80px;
  }
}

@keyframes chipFloat {
  0%, 100% {
    transform: translate3d(0, 0, 0);
  }
  50% {
    transform: translate3d(0, -18px, 0);
  }
}

@keyframes cardFloat {
  0%, 100% {
    transform: translate3d(0, 0, 0);
  }
  50% {
    transform: translate3d(12px, -24px, 0);
  }
}

@keyframes cubeFloat {
  0%, 100% { transform: translate3d(0, 0, 0); }
  50% { transform: translate3d(-16px, 22px, 0); }
}

@keyframes cubeSpin {
  0% {
    transform: rotateX(-24deg) rotateY(0deg);
  }
  100% {
    transform: rotateX(-24deg) rotateY(360deg);
  }
}

@media (max-width: 768px) {
  .chip-primary { top: 18%; left: 10%; }
  .chip-secondary { bottom: 18%; right: 8%; }
  .card-balance { display: none; }
  .card-cube { display: none; }
}
</style>
