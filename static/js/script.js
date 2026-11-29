document.addEventListener("DOMContentLoaded", function () {
  var toggleButton = document.getElementById("menu-toggle");
  var navMenu = document.getElementById("nav-menu");

  if (toggleButton && navMenu) {
    toggleButton.addEventListener("click", function () {
      navMenu.classList.toggle("is-open");
    });
  }
});
