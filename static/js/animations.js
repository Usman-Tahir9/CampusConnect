
document.addEventListener("DOMContentLoaded", function () {

    // =====================================
    // REDUCED MOTION PREFERENCE
    // =====================================

    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;


    // =====================================
    // SCROLL REVEAL ANIMATIONS
    // =====================================

    const animatedElements = document.querySelectorAll(
        ".reveal, .reveal-left, .reveal-right"
    );

    if (
        !("IntersectionObserver" in window) ||
        reducedMotion
    ) {
        animatedElements.forEach(element => {
            element.classList.add("active");
        });

    } else {

        const observer = new IntersectionObserver(
            (entries, observerInstance) => {

                entries.forEach(entry => {

                    if (entry.isIntersecting) {

                        entry.target.classList.add("active");

                        observerInstance.unobserve(entry.target);
                    }

                });

            },
            {
                threshold: 0.15,
                rootMargin: "0px 0px -50px 0px"
            }
        );

        animatedElements.forEach(element => {
            observer.observe(element);
        });
    }


    // =====================================
    // CINEMATIC HERO VIDEO PARALLAX
    // =====================================

    const heroVideo = document.querySelector(
        ".cinematic-video"
    );

    const heroSection = document.querySelector(
        ".cinematic-hero"
    );

    if (heroVideo && heroSection && !reducedMotion) {

        let ticking = false;

        function updateHeroVideo() {

            const rect = heroSection.getBoundingClientRect();

            if (rect.bottom > 0 && rect.top < window.innerHeight) {

                const movement = Math.max(
                    -35,
                    Math.min(35, rect.top * -0.06)
                );

                heroVideo.style.transform =
                    `translate3d(0, ${movement}px, 0) scale(1.08)`;
            }

            ticking = false;
        }

        window.addEventListener("scroll", function () {

            if (!ticking) {

                window.requestAnimationFrame(updateHeroVideo);

                ticking = true;
            }

        }, { passive: true });

        updateHeroVideo();
    }


    // =====================================
    // CINEMATIC HERO ENTRANCE
    // =====================================

    const heroContent = document.querySelector(
        ".cinematic-content"
    );

    if (heroContent) {

        if (reducedMotion) {
            heroContent.classList.add("hero-visible");
        } else {
            requestAnimationFrame(() => {
                heroContent.classList.add("hero-visible");
            });
        }
    }

});
