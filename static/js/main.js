
document.addEventListener("DOMContentLoaded", function () {

    const navbar = document.getElementById("mainNavbar");

    if (!navbar) return;

    function updateNavbar() {

        if (window.scrollY > 30) {
            navbar.classList.add("navbar-scrolled");
        } else {
            navbar.classList.remove("navbar-scrolled");
        }

    }

    window.addEventListener("scroll", updateNavbar, {
        passive: true
    });

    updateNavbar();

});
