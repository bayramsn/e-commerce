<template>
  <section class="hero">
    <div class="hero__backdrop">
      <div class="hero__gradient" />
      <div class="hero__flare hero__flare--primary" />
      <div class="hero__flare hero__flare--secondary" />
      <div class="hero__mesh" />
    </div>

    <div class="hero__content">
      <div class="hero__copy">
        <p class="hero__eyebrow">Yeni Sezon</p>
        <h1 class="hero__title">
          Aurora Koleksiyonu ile yaşam alanını yeni bir ışığa taşı
        </h1>
        <p class="hero__subtitle">
          Sürdürülebilir malzemeler, zamansız tasarımlar ve akıllı teknolojilerin uyumunu keşfet. Evini modern, sıcak ve fonksiyonel bir deneyime dönüştür.
        </p>
        <div class="hero__actions">
          <NuxtLink to="/products" class="hero__primary">
            Koleksiyonu İncele
            <Icon name="ph:arrow-up-right-duotone" class="size-4" />
          </NuxtLink>
          <NuxtLink to="/story" class="hero__secondary">
            Marka Hikayesi
            <Icon name="ph:sparkle-duotone" class="size-4" />
          </NuxtLink>
        </div>
        <dl class="hero__stats">
          <div class="hero__stat">
            <dt>48 Saatte Teslim</dt>
            <dd>Türkiye geneli hızlı ve sigortalı gönderim.</dd>
          </div>
          <div class="hero__stat">
            <dt>Doğadan İlhamlı</dt>
            <dd>Geri dönüştürülmüş ve doğal malzemeler.</dd>
          </div>
          <div class="hero__stat">
            <dt>Ücretsiz İade</dt>
            <dd>30 güne kadar koşulsuz iade garantisi.</dd>
          </div>
        </dl>
      </div>

      <div class="hero__visual">
        <div class="hero-card">
          <div class="hero-card__glow" />
          <img
            src="https://images.unsplash.com/photo-1522312346375-d1a52e2b99b3?auto=format&fit=crop&w=720&q=80"
            alt="Aurora ürün seçkisi"
            class="hero-card__image"
          >
          <div class="hero-card__meta">
            <span class="hero-card__label">Aurora Studio</span>
            <h3>Nordik Aydınlatma Seti</h3>
            <p>Özel kombinasyonla %20 avantaj</p>
          </div>
        </div>

        <div class="hero-floating hero-floating--top">
          <Icon name="ph:rocket-launch-duotone" class="size-5" />
          <div>
            <p>Yeni koleksiyon canlı</p>
            <span>45 saniye önce eklendi</span>
          </div>
        </div>

        <div class="hero-floating hero-floating--bottom">
          <Icon name="ph:shopping-cart-duotone" class="size-5" />
          <div>
            <p>Canlı alışveriş modu</p>
            <span>7 ziyaretçi ürün inceliyor</span>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.hero {
  position: relative;
  overflow: hidden;
  border-radius: 40px;
  border: 1px solid rgba(255, 255, 255, 0.08);
  background: rgba(1, 24, 14, 0.75);
  backdrop-filter: blur(28px);
  padding: clamp(2.5rem, 4vw, 3.5rem);
  color: #f8fafc;
  box-shadow: 0 60px 140px -60px rgba(8, 15, 35, 0.8);
}

.hero__backdrop {
  position: absolute;
  inset: 0;
  overflow: hidden;
  z-index: 0;
}

.hero__gradient {
  position: absolute;
  inset: -20%;
  background: radial-gradient(circle at top, rgba(34, 197, 94, 0.4), transparent 65%),
    radial-gradient(circle at 80% 20%, rgba(16, 185, 129, 0.32), transparent 65%),
    radial-gradient(circle at 20% 90%, rgba(52, 211, 153, 0.28), transparent 60%),
    rgba(2, 44, 34, 0.78);
  animation: pulse 18s ease-in-out infinite alternate;
}

.hero__flare {
  position: absolute;
  width: clamp(260px, 28vw, 360px);
  aspect-ratio: 1;
  border-radius: 50%;
  filter: blur(60px);
  opacity: 0.55;
}

.hero__flare--primary {
  top: -12%;
  right: 6%;
  background: radial-gradient(circle, rgba(134, 239, 172, 0.55), transparent 70%);
  animation: float 12s ease-in-out infinite;
}

.hero__flare--secondary {
  bottom: -18%;
  left: -10%;
  background: radial-gradient(circle, rgba(16, 185, 129, 0.5), transparent 75%);
  animation: float 16s ease-in-out infinite reverse;
}

.hero__mesh {
  position: absolute;
  inset: 0;
  background-image: radial-gradient(circle at 25px 25px, rgba(255, 255, 255, 0.08), transparent 0);
  background-size: 120px 120px;
  mask-image: radial-gradient(circle at center, rgba(255, 255, 255, 0.8), transparent 75%);
  opacity: 0.12;
  animation: drift 60s linear infinite;
}

.hero__content {
  position: relative;
  z-index: 1;
  display: grid;
  gap: clamp(2rem, 6vw, 4rem);
  align-items: center;
  grid-template-columns: repeat(1, minmax(0, 1fr));
}

@media (min-width: 1024px) {
  .hero__content {
    grid-template-columns: minmax(0, 1.1fr) minmax(320px, 0.9fr);
  }
}

.hero__copy {
  display: grid;
  gap: 1.5rem;
}

.hero__eyebrow {
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.35em;
  color: rgba(167, 243, 208, 0.9);
}

.hero__title {
  font-size: clamp(2.8rem, 4.8vw, 4.2rem);
  line-height: 1.05;
  font-weight: 700;
  letter-spacing: -0.02em;
  text-shadow: 0 24px 60px rgba(15, 23, 42, 0.45);
}

.hero__subtitle {
  max-width: 46ch;
  font-size: clamp(1.05rem, 1.6vw, 1.2rem);
  color: rgba(209, 250, 229, 0.78);
  line-height: 1.7;
}

.hero__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.hero__primary,
.hero__secondary {
  display: inline-flex;
  align-items: center;
  gap: 0.6rem;
  padding: 0.85rem 1.8rem;
  border-radius: 9999px;
  font-size: 0.9rem;
  font-weight: 600;
  transition: transform 0.3s ease, background 0.3s ease, box-shadow 0.3s ease;
}

.hero__primary {
  background: linear-gradient(135deg, #22c55e, #34d399);
  box-shadow: 0 25px 60px -25px rgba(16, 185, 129, 0.75);
  color: #022c22;
}

.hero__primary:hover { transform: translateY(-6px); }

.hero__secondary {
  border: 1px solid rgba(167, 243, 208, 0.25);
  backdrop-filter: blur(16px);
  color: rgba(240, 253, 244, 0.92);
}

.hero__secondary:hover {
  background: rgba(15, 23, 42, 0.35);
  transform: translateY(-4px);
}

.hero__stats {
  display: grid;
  gap: 1.2rem;
  font-size: 0.9rem;
  color: rgba(226, 232, 240, 0.72);
  padding-top: 0.5rem;
}

@media (min-width: 640px) {
  .hero__stats {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

.hero__stat dt {
  font-size: 1rem;
  font-weight: 600;
  color: #f8fafc;
}

.hero__stat dd {
  margin-top: 0.35rem;
  line-height: 1.6;
}

.hero__visual {
  position: relative;
  display: grid;
  justify-items: center;
  gap: 1.5rem;
}

.hero-card {
  position: relative;
  width: min(100%, 360px);
  border-radius: 32px;
  overflow: hidden;
  border: 1px solid rgba(134, 239, 172, 0.28);
  background: linear-gradient(160deg, rgba(2, 44, 34, 0.95), rgba(45, 212, 191, 0.32));
  box-shadow: 0 45px 100px -40px rgba(2, 44, 34, 0.85);
  transform: rotateY(18deg) rotateX(8deg);
  transform-style: preserve-3d;
  animation: cardPulse 14s ease-in-out infinite;
}

.hero-card__glow {
  position: absolute;
  inset: -20%;
  background: radial-gradient(circle at 30% 10%, rgba(134, 239, 172, 0.18), transparent 60%),
    radial-gradient(circle at 90% 80%, rgba(16, 185, 129, 0.2), transparent 60%);
  filter: blur(40px);
  opacity: 0.8;
}

.hero-card__image {
  position: relative;
  width: 100%;
  height: 240px;
  object-fit: cover;
  opacity: 0.95;
}

.hero-card__meta {
  position: relative;
  padding: 1.6rem;
  display: grid;
  gap: 0.6rem;
  background: linear-gradient(180deg, rgba(2, 34, 24, 0.82), rgba(2, 44, 34, 0.95));
}

.hero-card__label {
  font-size: 0.7rem;
  letter-spacing: 0.28em;
  text-transform: uppercase;
  color: rgba(187, 247, 208, 0.75);
}

.hero-card__meta h3 {
  margin: 0;
  font-size: 1.4rem;
  font-weight: 600;
}

.hero-card__meta p {
  margin: 0;
  font-size: 0.85rem;
  color: rgba(209, 250, 229, 0.68);
}

.hero-floating {
  display: inline-flex;
  gap: 0.75rem;
  align-items: center;
  padding: 0.75rem 1.2rem;
  border-radius: 20px;
  border: 1px solid rgba(134, 239, 172, 0.25);
  background: rgba(2, 44, 34, 0.62);
  backdrop-filter: blur(18px);
  color: rgba(236, 253, 245, 0.92);
  box-shadow: 0 30px 60px -32px rgba(2, 44, 34, 0.78);
  animation: chipFloat 9s ease-in-out infinite;
}

.hero-floating--top {
  position: absolute;
  top: 8%;
  right: 6%;
}

.hero-floating--bottom {
  position: absolute;
  bottom: 6%;
  left: 0;
  animation-delay: -4s;
}

.hero-floating p {
  font-size: 0.9rem;
  font-weight: 600;
  margin: 0;
}

.hero-floating span {
  display: block;
  font-size: 0.75rem;
  color: rgba(187, 247, 208, 0.78);
}

@keyframes pulse {
  0% { transform: scale(1); }
  100% { transform: scale(1.08); }
}

@keyframes drift {
  0% { background-position: 0 0; }
  100% { background-position: 120px 120px; }
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-18px); }
}

@keyframes cardPulse {
  0%, 100% { transform: rotateY(18deg) rotateX(8deg) translateY(0); }
  50% { transform: rotateY(14deg) rotateX(10deg) translateY(-18px); }
}

@keyframes chipFloat {
  0%, 100% { transform: translate3d(0, 0, 0); }
  50% { transform: translate3d(0, -16px, 0); }
}

@media (max-width: 1023px) {
  .hero-floating {
    position: static;
    width: 100%;
    justify-content: center;
  }

  .hero__visual {
    gap: 1rem;
  }

  .hero-card {
    transform: rotateY(0deg) rotateX(4deg);
  }
}
</style>
