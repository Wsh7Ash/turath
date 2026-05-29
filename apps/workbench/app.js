const views = document.querySelectorAll(".workspace");
const viewButtons = document.querySelectorAll("[data-view]");
const toggleLang = document.querySelector("#toggleLang");

function activateView(id) {
  views.forEach((view) => {
    view.classList.toggle("active", view.id === id);
  });
}

viewButtons.forEach((button) => {
  button.addEventListener("click", () => activateView(button.dataset.view));
});

toggleLang.addEventListener("click", () => {
  document.body.classList.toggle("arabic-mode");
  document.documentElement.lang = document.body.classList.contains("arabic-mode") ? "ar" : "en";
  document.documentElement.dir = document.body.classList.contains("arabic-mode") ? "rtl" : "ltr";
});
