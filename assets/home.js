/* Home page. The letter reads without this file. The script copies the email address
   and respects prefers-reduced-motion. Nothing on the page is hidden if it does not run. */
(function () {
  const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (still) document.documentElement.classList.add("still");

  const toast = document.querySelector("[data-toast]");
  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const text = btn.getAttribute("data-copy") || "";
      try {
        await navigator.clipboard.writeText(text);
        if (toast) {
          toast.hidden = false;
          toast.textContent = "Copied";
          window.setTimeout(() => { toast.hidden = true; }, 1600);
        }
      } catch (err) {
        btn.textContent = text;
      }
    });
  });

})();
