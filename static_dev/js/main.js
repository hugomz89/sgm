// Entrada más elegante de textos
gsap.from(".frase", {
  duration: 1.3,
  opacity: 0,
  y: 30,
  ease: "power2.out",
  stagger: 0.18
});

gsap.registerPlugin(ScrollTrigger);

gsap.to(".hero-floating-icon", {
  y: 380,
  scrollTrigger: {
    trigger: "#hero",
    start: "top top",
    end: "bottom top",
    scrub: 2.8,
    onUpdate: (self) => {
      const prog = self.progress;
      const freq = prog * Math.PI * 5;

      gsap.to(".hero-floating-icon", {
        rotation: Math.sin(freq) * 14,
        x: Math.sin(freq * 0.6) * 18,
        duration: 0.25,
        ease: "power2.out"
      });
    }
  }
});
