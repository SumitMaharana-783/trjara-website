
  document.addEventListener("DOMContentLoaded", function () {
    const toggler = document.querySelector(".navbar-toggler");
    const openIcon = toggler.querySelector(".open-icon");
    const closeIcon = toggler.querySelector(".close-icon");
    const navbarCollapse = document.getElementById("navbarNav");
    const navLinks = document.querySelectorAll(".navbar-nav .nav-link");

    // Toggle icons based on collapse show/hide
    navbarCollapse.addEventListener("show.bs.collapse", function () {
      openIcon.classList.add("d-none");
      closeIcon.classList.remove("d-none");
    });

    navbarCollapse.addEventListener("hide.bs.collapse", function () {
      openIcon.classList.remove("d-none");
      closeIcon.classList.add("d-none");
    });

    // Auto-collapse on link click (for mobile) and reset icons
    navLinks.forEach(link => {
      link.addEventListener("click", () => {
        if (window.innerWidth < 992) {
          const bsCollapse = bootstrap.Collapse.getInstance(navbarCollapse);
          if (bsCollapse) {
            bsCollapse.hide();
          }
        }
      });
    });
  });

